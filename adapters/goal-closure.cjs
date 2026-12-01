'use strict';
// Portable acceptance gate. The host supplies the already-authorized native RPC,
// exclusive ownership proof, and a pre-dispatch independently verified contract.
// No process creation, dispatch, budget change, or permission escalation.
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const hash = s => crypto.createHash('sha256').update(s, 'utf8').digest('hex');
const hex = s => typeof s === 'string' && /^[a-f0-9]{64}$/.test(s);
const uuid = s => typeof s === 'string' && /^[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}$/i.test(s);
function need(ok, reason) { if (!ok) throw new Error(reason); }
function contract(c) {
  need(c && typeof c.job === 'string' && /^[A-Za-z0-9_-]{1,80}$/.test(c.job), 'JOB');
  need(typeof c.base === 'string' && /^[a-f0-9]{40}$/.test(c.base), 'BASE');
  need(typeof c.owner === 'string' && c.owner.length > 0 && uuid(c.thread), 'IDENTITY');
  need(c.allowGoalClosure === true && hex(c.objectiveSha256), 'AUTHORIZATION');
  need(Array.isArray(c.turns) && c.turns.length > 0 && c.turns.length <= 8, 'CRITERIA');
  need(c.turns.every(t => uuid(t.id) && hex(t.outputSha256)), 'CRITERIA');
  need(new Set(c.turns.map(t => t.id)).size === c.turns.length, 'LINEAGE');
}
function verifySnapshot(c, s) {
  need(s && s.thread && s.goal && s.thread.id === c.thread && s.goal.threadId === c.thread, 'THREAD');
  need(typeof s.goal.objective === 'string' && hash(s.goal.objective) === c.objectiveSha256, 'OBJECTIVE');
  need(s.thread.status?.type === 'idle', 'ACTIVE_OR_UNKNOWN');
  need(Array.isArray(s.thread.turns) && s.thread.turns.length === c.turns.length, 'TURN_COUNT');
  const actual = s.thread.turns.map((t, i) => {
    need(t.id === c.turns[i].id && t.status === 'completed', 'TURN_LINEAGE');
    need(Array.isArray(t.items), 'ITEMS');
    const messages = t.items.filter(x => x.type === 'agentMessage');
    need(messages.length === 1 && typeof messages[0].text === 'string', 'OUTPUT_MISSING');
    need(hash(messages[0].text) === c.turns[i].outputSha256, 'OUTPUT_CHANGED');
    return [t.id, t.status, hash(messages[0].text)];
  });
  return hash(JSON.stringify(actual));
}
async function reconcileGoal({ expected, rpc, verifyOwnership, directory }) {
  // expected must be from trusted host policy, not from model output or self-signed receipt.
  // verifyOwnership must prove a current exclusive claim held across this entire call.
  let intent = false, before, mutationAttempted = false;
  const result = (status, reason, extra = {}) => ({status, reason, job: expected?.job, thread: expected?.thread, mutationAttempted, ...extra});
  try {
    contract(expected);
    need(typeof rpc === 'function' && typeof verifyOwnership === 'function', 'HOST_ADAPTER');
    need(path.isAbsolute(directory) && fs.lstatSync(directory).isDirectory() && !fs.lstatSync(directory).isSymbolicLink(), 'DIRECTORY');
    const claim = async () => {
      const o = await verifyOwnership();
      need(o?.exclusive === true && o?.certain === true && o.job === expected.job && o.base === expected.base && o.owner === expected.owner && o.thread === expected.thread, 'CLAIM');
    };
    const read = async () => ({
      thread: (await rpc('thread/read', {threadId: expected.thread, includeTurns: true})).thread,
      goal: (await rpc('thread/goal/get', {threadId: expected.thread})).goal
    });
    await claim();
    before = await read();
    const fingerprint = verifySnapshot(expected, before);
    if (before.goal.status === 'complete') return result('NO_WORK', 'VERIFIED_TERMINAL', {fingerprint});
    need(['budgetLimited','paused'].includes(before.goal.status), 'GOAL_STATUS');
    // Durable, exclusive intent. Never remove this marker on an uncertain outcome.
    const marker = path.join(directory, 'goal-closure.intent.json');
    const fd = fs.openSync(marker, 'wx', 0o600);
    intent = true;
    try {
      fs.writeFileSync(fd, JSON.stringify({job:expected.job, base:expected.base, owner:expected.owner, thread:expected.thread, fingerprint, before:before.goal.status}));
      fs.fsyncSync(fd);
    } finally { fs.closeSync(fd); }
    await claim();
    const current = await read();
    need(verifySnapshot(expected, current) === fingerprint && current.goal.status === before.goal.status, 'CONCURRENT_CHANGE');
    mutationAttempted = true;
    await rpc('thread/goal/set', {threadId: expected.thread, status:'complete'});
    const after = await read();
    need(verifySnapshot(expected, after) === fingerprint && after.goal.status === 'complete', 'FINAL_GATE');
    await claim();
    const receipt = result('PASS_RECONCILED', 'VERIFIED_NATIVE_TERMINAL', {before:before.goal.status, after:after.goal.status, fingerprint, newTurns:0});
    const out = fs.openSync(path.join(directory, 'goal-closure.result.json'), 'wx', 0o600);
    try { fs.writeFileSync(out, JSON.stringify(receipt)); fs.fsyncSync(out); } finally { fs.closeSync(out); }
    return receipt;
  } catch (e) {
    return result('HOLD', e.code === 'EEXIST' ? 'EXISTING_INTENT_OR_RECEIPT' : String(e.message || e).slice(0,160), {intent});
  }
}
module.exports = {reconcileGoal, verifySnapshot, hash};
