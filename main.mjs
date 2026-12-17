// main.mjs - CSV dedupe: header once, first occurrence kept, order preserved.
// Every /input/<id>.in -> /output/<id>.out; rows compared as whole lines.
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';

mkdirSync('/output', { recursive: true });
for (const name of readdirSync('/input')) {
  if (!name.endsWith('.in')) continue;
  const lines = readFileSync(`/input/${name}`, 'utf8').split(/\r?\n/); // CRLF == LF, so mixed endings still dedupe
  if (lines.at(-1) === '') lines.pop(); // ignore single trailing empty line
  const seen = new Set(), out = [];
  for (const row of lines) { // first row is the header: kept unchanged, seeded in seen
    const before = seen.size;
    seen.add(row); // one hash lookup; size grows only if the row is new
    if (seen.size > before) out.push(row);
  }
  writeFileSync(`/output/${name.slice(0, -3)}.out`, out.length ? out.join('\n') + '\n' : '');
}
