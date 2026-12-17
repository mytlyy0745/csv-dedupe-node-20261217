// CSV dedupe: header once, first occurrence kept, order preserved.
// /input/<id>.in -> /output/<id>.out; rows compared as whole lines.
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';

mkdirSync('/output', { recursive: true });
for (const name of readdirSync('/input')) {
  if (!name.endsWith('.in')) continue;
  const text = readFileSync(`/input/${name}`, 'utf8');
  // LF-only (common case) splits without regex; CRLF still compares equal.
  const lines = text.split(text.includes('\r') ? /\r?\n/ : '\n');
  if (lines.at(-1) === '') lines.pop(); // drop trailing empty line
  const seen = new Set(), out = [];
  // Header seeds seen, so it prints once. Left size is read before add()
  // runs, so it grows exactly when the row is new: one hash lookup/row.
  for (const row of lines)
    if (seen.size < seen.add(row).size) out.push(row);
  writeFileSync(`/output/${name.slice(0, -3)}.out`, out.length ? out.join('\n') + '\n' : '');
}
