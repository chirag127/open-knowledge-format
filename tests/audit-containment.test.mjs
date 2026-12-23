import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { audit } from '../skills/audit-knowledge-notes/scripts/audit.ts';

test('audit refuses imports through an escaping directory junction without reading outside content', t => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'okf-audit-boundary-'));
  t.after(() => fs.rmSync(dir, { recursive: true, force: true }));
  const root = path.join(dir, 'repo');
  const outside = path.join(dir, 'outside');
  fs.mkdirSync(path.join(root, 'okf'), { recursive: true });
  fs.mkdirSync(outside);
  fs.writeFileSync(path.join(root, 'okf/index.md'), '---\nokf_version: "0.3"\ntitle: Test\ndescription: Test bundle\n---\n');
  fs.writeFileSync(path.join(root, 'AGENTS.md'), '@linked/private.md\n');
  fs.writeFileSync(path.join(outside, 'private.md'), 'Outside marker `outside-private/missing.md`\n');
  fs.symlinkSync(outside, path.join(root, 'linked'), 'junction');
  const originalRead = fs.readFileSync;
  let outsideRead = false;
  fs.readFileSync = function (file, ...args) {
    if (typeof file === 'string' && fs.existsSync(file) && fs.realpathSync(file) === fs.realpathSync(path.join(outside, 'private.md'))) outsideRead = true;
    return originalRead.call(this, file, ...args);
  };
  let result;
  try { result = audit(root); } finally { fs.readFileSync = originalRead; }
  assert.equal(outsideRead, false);
  assert.ok(result.findings.some(f => f.rule === 'outside-import' && f.severity === 'ERROR'));
  assert.ok(!JSON.stringify(result).includes('outside-private/missing.md'));
});

test('audit accepts imports through a contained directory junction and reports missing imports', t => {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), 'okf-audit-inside-'));
  t.after(() => fs.rmSync(root, { recursive: true, force: true }));
  fs.mkdirSync(path.join(root, 'okf'));
  fs.mkdirSync(path.join(root, 'notes'));
  fs.writeFileSync(path.join(root, 'okf/index.md'), '---\nokf_version: "0.3"\ntitle: Test\ndescription: Test bundle\n---\n');
  fs.writeFileSync(path.join(root, 'AGENTS.md'), '@linked/guide.md\n@missing.md\n');
  fs.writeFileSync(path.join(root, 'notes/guide.md'), '# Guide\n');
  fs.symlinkSync(path.join(root, 'notes'), path.join(root, 'linked'), 'junction');
  const result = audit(root);
  assert.ok(!result.findings.some(f => f.rule === 'outside-import'));
  assert.equal(result.findings.filter(f => f.rule === 'missing-import').length, 1);
});
