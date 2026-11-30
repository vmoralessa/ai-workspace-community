"""Synthetic local-only tests for Community portability; no external remote or model."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from admitir_encargo import admit
from reconciliar_publicacion import git, reconcile
from publicar_candidato import publish, resume
from ejecutar_revision import load_policy, load_request, scope_check


class GitFixture(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.origin = self.root / 'origin.git'
        self.repo = self.root / 'work'
        for path, opts in [(self.origin, ['--bare']), (self.repo, [])]:
            subprocess.run(['git', 'init', '-q', '--initial-branch=main', *opts, str(path)], check=True, timeout=10)
        for key, value in [('user.name', 'AIWS fixture'), ('user.email', 'fixture@example.invalid'), ('commit.gpgsign', 'false')]:
            self.g('config', '--local', key, value)
        self.g('remote', 'add', 'origin', str(self.origin))
        self.g('commit', '--allow-empty', '-qm', 'Base')
        self.base = self.g('rev-parse', 'HEAD')
        self.g('push', 'origin', self.base + ':refs/heads/main', self.base + ':refs/heads/fixture')
        self.claim = self.g('commit-tree', self.g('rev-parse', 'HEAD^{tree}'), '-p', self.base, '-m', json.dumps({'job':'fixture','base':self.base,'status':'CLAIMED','nonce':'synthetic','owner':'fixture'}))

    def g(self,*args):
        return git(str(self.repo), *args).decode().strip()

    def admit(self, **kw):
        args=dict(repo=str(self.repo),expected_origin=str(self.origin),job='fixture',base_ref='refs/heads/main',base=self.base,candidate=self.claim)
        args.update(kw)
        return admit(**args)

    def test_create_and_replay(self):
        self.assertEqual(self.admit()['status'],'ADMITTED')
        self.assertEqual(self.admit(), {'status':'HOLD','reason':'CLAIM_EXISTS'})
        self.assertEqual(git(str(self.origin),'rev-parse','refs/heads/main').decode().strip(), self.base)

    def test_origin_guard(self):
        self.assertEqual(self.admit(expected_origin=str(self.root/'not-approved.git'))['reason'],'ORIGIN_MISMATCH')
        self.assertFalse(git(str(self.origin),'for-each-ref','refs/heads/aiws-claims/').strip())

    def test_base_moved(self):
        self.g('push','origin',self.claim+':refs/heads/main')
        self.assertEqual(self.admit()['reason'],'BASE_MOVED')

    def test_uncertain_transport(self):
        def uncertain(repo,*args):
            output=git(repo,*args)
            if 'push' in args and '--porcelain' in args:
                raise subprocess.TimeoutExpired('fixture',20)
            return output
        with patch('admitir_encargo.git',side_effect=uncertain):
            self.assertEqual(self.admit()['reason'],'UNCONFIRMED')
        self.assertEqual(self.admit()['reason'],'CLAIM_EXISTS')

    def test_publication_and_recovery(self):
        (self.repo/'artifact.txt').write_text('Synthetic artifact',encoding='utf-8')
        self.g('add','artifact.txt');self.g('commit','-qm','Candidate')
        candidate=self.g('rev-parse','HEAD')
        args=argparse.Namespace(repo=str(self.repo),job='publication',ref='refs/heads/fixture',base=self.base,candidate=candidate,artifact='artifact.txt',receipt=self.root/'receipt.json')
        result=publish(args)
        self.assertEqual(result['status'],'PUBLISHED')
        other=self.root/'successor'
        subprocess.run(['git','clone','-q',str(self.origin),str(other)],check=True,timeout=10)
        recovered=resume(argparse.Namespace(repo=str(other),job='publication',receipt=self.root/'recovered.json'))
        self.assertEqual(recovered['receipt_commit'], result['receipt_commit'])
        self.assertEqual(recovered['observed'],candidate)
        self.assertEqual(git(str(self.origin),'rev-parse','refs/heads/main').decode().strip(),self.base)

    def test_default_branch_protected(self):
        with self.assertRaises(ValueError):
            publish(argparse.Namespace(repo=str(self.repo),job='test',ref='refs/heads/main',base=self.base,candidate=self.claim,artifact='missing.txt',receipt=self.root/'receipt.json'))
        self.assertFalse((self.root/'receipt.json').exists())


class PortablePolicyFixture(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup); self.root=Path(t.name)
        for x in ('repo','receipts','profile','excluded'):(self.root/x).mkdir()
        (self.root/'runtime.exe').write_text('fixture')
        self.policy=self.root/'policy.json';self.request=self.root/'request.json'
        self.p={'schema':'AIWS-LOCAL-POLICY/1','host':'fixture-host','os':'Windows','repo':str(self.root/'repo'),'origin':'https://github.com/example-owner/example-project.git','ref':'refs/heads/main','receipts':str(self.root/'receipts'),'codex':str(self.root/'runtime.exe'),'profile':str(self.root/'profile'),'cli_version':'codex-cli 0.1.0','sources':['README.md'],'protected_roots':[str(self.root/'excluded')]}
        self.r={'job':'fixture','origin':self.p['origin'],'ref':self.p['ref'],'base':'a'*40,'owner':'fixture-host','objective':'Synthetic review','sources':['README.md'],'timeout_seconds':30}
        self.args=argparse.Namespace(repo=self.root/'repo',receipts=self.root/'receipts',policy=self.policy,request=self.request,codex=self.root/'runtime.exe',codex_home=self.root/'profile',mode='run')

    def read(self):
        self.policy.write_text(json.dumps(self.p));self.request.write_text(json.dumps(self.r))
        # Mock only identity for policy unit testing; no Windows or model claim.
        with patch('ejecutar_revision.platform.system',return_value='Windows'),patch('ejecutar_revision.platform.node',return_value='fixture-host'):
            p=load_policy(self.policy);r,_=load_request(self.request);scope_check(self.args,r,p)

    def test_explicit_config(self): self.read()
    def test_wrong_host(self):
        self.p['host']='other-host'
        with self.assertRaisesRegex(ValueError,'HOST'):self.read()
    def test_request_origin_mismatch(self):
        self.r['origin']='https://github.com/example-owner/another-project.git'
        with self.assertRaisesRegex(ValueError,'POLICY_ORIGIN_REF'):self.read()
    def test_profile_mismatch(self):
        self.args.codex_home=self.root/'excluded'
        with self.assertRaisesRegex(ValueError,'PROFILE_SCOPE'):self.read()
    def test_protected_destination(self):
        self.p['protected_roots']=[str(self.root/'repo')]
        with self.assertRaisesRegex(ValueError,'PROTECTED_SCOPE'):self.read()
    def test_source_scope(self):
        self.r['sources']=['OTHER.md']
        with self.assertRaisesRegex(ValueError,'POLICY_SOURCE_SCOPE'):self.read()
    def test_missing_policy_field(self):
        del self.p['host']
        with self.assertRaisesRegex(ValueError,'POLICY_FIELDS'):self.read()
    def test_oversized_request(self):
        self.request.write_bytes(b'x'*16385)
        with self.assertRaisesRegex(ValueError,'INPUT_SIZE'):load_request(self.request)

if __name__=='__main__':unittest.main()
