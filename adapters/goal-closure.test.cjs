'use strict';
const {test}=require('node:test'), assert=require('node:assert/strict'),fs=require('node:fs'),os=require('node:os'),path=require('node:path');
const {reconcileGoal,hash}=require('./goal-closure.cjs');
const tid='11111111-1111-4111-8111-111111111111', a='22222222-2222-4222-8222-222222222222', b='33333333-3333-4333-8333-333333333333';
function fixture(t) {
 const directory=fs.mkdtempSync(path.join(os.tmpdir(),'aiws-gate-'));t.after(()=>fs.rmSync(directory,{recursive:true,force:true}));
 const expected={job:'fixture',base:'a'.repeat(40),owner:'fixture-owner',thread:tid,allowGoalClosure:true,objectiveSha256:hash('fixture objective'),turns:[{id:a,outputSha256:hash('42')},{id:b,outputSha256:hash('84')}]};
 const state={thread:{id:tid,status:{type:'idle'},turns:[{id:a,status:'completed',items:[{type:'agentMessage',text:'42'}]},{id:b,status:'completed',items:[{type:'agentMessage',text:'84'}]}]},goal:{threadId:tid,objective:'fixture objective',status:'budgetLimited'}};
 const owner={exclusive:true,certain:true,job:expected.job,base:expected.base,owner:expected.owner,thread:tid};
 let writes=0,reads=0; const f={expected,directory,state,owner,get writes(){return writes},get reads(){return reads},failAfter:false,changeBefore:false,failSet:false};
 f.rpc=async(method,params)=>{assert.equal(params.threadId,tid);switch(method){case 'thread/read':reads++;if(f.failAfter&&writes)throw Error('READBACK_FAILED');if(f.changeBefore&&reads===2)state.thread.status={type:'active'};return {thread:structuredClone(state.thread)};case 'thread/goal/get':return {goal:structuredClone(state.goal)};case 'thread/goal/set':assert.deepEqual(params,{threadId:tid,status:'complete'});writes++;if(f.failSet)throw Error('SET_UNKNOWN');state.goal.status='complete';return {goal:structuredClone(state.goal)};default:throw Error('UNEXPECTED_RPC');}};
 f.verifyOwnership=async()=>({...owner});f.run=()=>reconcileGoal(f);return f;
}
test('positive: reconcile without dispatch and preserve receipt',async t=>{const f=fixture(t),r=await f.run();assert.equal(r.status,'PASS_RECONCILED');assert.equal(r.newTurns,0);assert.equal(f.writes,1);assert.equal(f.state.goal.status,'complete');assert.equal(JSON.parse(fs.readFileSync(path.join(f.directory,'goal-closure.result.json'))).fingerprint,r.fingerprint);assert.equal((await f.run()).status,'NO_WORK');assert.equal(f.writes,1);});
for(const [name,mutate] of [
 ['incomplete',f=>f.state.thread.turns.pop()],
 ['altered evidence',f=>f.state.thread.turns[1].items[0].text='85'],
 ['wrong thread',f=>f.state.thread.id=b],
 ['wrong base',f=>f.owner.base='b'.repeat(40)],
 ['active turn',f=>f.state.thread.status={type:'active'}],
 ['missing permission',f=>f.expected.allowGoalClosure=false],
 ['uncertain claim',f=>f.owner.certain=false],
 ['wrong owner',f=>f.owner.owner='other'],
 ['wrong objective',f=>f.state.goal.objective='different'],
 ['unverified terminal',f=>{f.state.goal.status='complete';f.state.thread.turns.pop()}],
 ['concurrent change',f=>f.changeBefore=true],
 ['existing intent',f=>fs.writeFileSync(path.join(f.directory,'goal-closure.intent.json'),'prior uncertain mutation')],
 ])test(name,async t=>{const f=fixture(t);mutate(f);assert.equal((await f.run()).status,'HOLD');assert.equal(f.writes,0);});
test('verified terminal NO_WORK',async t=>{const f=fixture(t);f.state.goal.status='complete';assert.equal((await f.run()).status,'NO_WORK');assert.equal(f.writes,0)});
test('failed readback HOLD, no blind replay',async t=>{const f=fixture(t);f.failAfter=true;assert.equal((await f.run()).status,'HOLD');assert.equal(f.writes,1);f.failAfter=false;assert.equal((await f.run()).status,'NO_WORK');assert.equal(f.writes,1)});
test('uncertain mutation cannot be repeated',async t=>{const f=fixture(t);f.failSet=true;assert.equal((await f.run()).status,'HOLD');assert.equal((await f.run()).status,'HOLD');assert.equal(f.writes,1)});
test('parallel attempts at most one mutation',async t=>{const f=fixture(t);const r=await Promise.all([f.run(),f.run()]);assert.equal(f.writes,1);assert.equal(r.filter(x=>x.status==='PASS_RECONCILED').length,1);assert.ok(r.every(x=>['PASS_RECONCILED','HOLD','NO_WORK'].includes(x.status)))});
