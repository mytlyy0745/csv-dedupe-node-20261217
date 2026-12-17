// CSV dedupe: header once, first occurrence kept, order preserved.
// /input/<id>.in -> /output/<id>.out; rows compared as whole lines.
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';

mkdirSync('/output', { recursive: true });
for (const name of readdirSync('/input')) {
  if (!name.endsWith('.in')) continue;
  const lines = readFileSync(`/input/${name}`, 'utf8').split(/\r?\n/); // CRLF == LF
  if (lines.at(-1) === '') lines.pop(); // drop trailing empty line
  const seen = new Set(), out = [];
  for (const row of lines) { // header seeds seen, so it prints once
    const before = seen.size;
    if (seen.add(row).size > before) out.push(row); // one lookup; grows only if new
  }
  writeFileSync(`/output/${name.slice(0, -3)}.out`, out.length ? out.join('\n') + '\n' : '');
}
