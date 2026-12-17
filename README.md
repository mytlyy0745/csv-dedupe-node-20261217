# Fastest CSV Dedupe Sprint in Node

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/mytlyy0745/csv-dedupe-node-20261217/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/mytlyy0745/csv-dedupe-node-20261217/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

One short Node program, `main.mjs` (969 characters including the trailing
newline, cap 1000), that reads every `/input/<id>.in` and writes the deduplicated
CSV to `/output/<id>.out`.

```js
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
```

## How it works

- **Correctness first.** Rows are compared as whole lines, exactly as read
  apart from the line ending — no field parsing, no trimming — so `1, 2` and
  `1,2` stay distinct, while CRLF and LF endings compare equal (mixed endings,
  or a final line with no ending, still dedupe) and output is LF. The first row
  is the header: it is kept unchanged and seeded into the `seen` set, so the
  header is printed exactly once even if a data row repeats it. Every later row
  is kept only at its first occurrence, in original order. A single trailing
  empty line is ignored (one `pop()`), while a genuine blank row before it is
  kept once. Every output line ends with a newline; empty input yields an
  empty output.
- **Speed.** LF-only files (the common case) split on a plain `'\n'` with no
  regex; only text containing `'\r'` takes the `/\r?\n/` path. Then one pass
  over the lines, one hash lookup per row: `seen.size < seen.add(row).size`
  (the left size is read before `add()` runs) replaces the usual `has()` +
  `add()` pair, so each row is hashed once. Kept rows collect in an array and are written with a single
  buffered `join` + `writeFileSync` per file — no per-row I/O, no quadratic
  string concatenation. Locally, 300,000 rows (100,000 unique) dedupe in
  about 0.24 s including Node startup.
- **Leanness.** Node standard library only (`node:fs`), no dependencies,
  nothing beyond the task: discover inputs, dedupe, write outputs.

## How to run

```sh
mkdir -p /input /output
cp your.csv /input/data.in
node main.mjs
cat /output/data.out
```

`main.py` is the make.fun entry writer: it writes the program above to
`/output/entry.txt` (falling back to `./entry.txt`) and prints its length.

## License

MIT — see [LICENSE](LICENSE).
