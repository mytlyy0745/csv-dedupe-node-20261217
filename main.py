"""Write the judged entry text: one short Node program (main.mjs) that
deduplicates CSV rows, to /output/entry.txt (fallback ./entry.txt)."""
import os

ENTRY = "// main.mjs - CSV dedupe: header once, first occurrence kept, order preserved.\n// Every /input/<id>.in -> /output/<id>.out; rows compared as whole lines.\nimport { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';\n\nmkdirSync('/output', { recursive: true });\nfor (const name of readdirSync('/input')) {\n  if (!name.endsWith('.in')) continue;\n  const lines = readFileSync(`/input/${name}`, 'utf8').split(/\\r?\\n/); // CRLF == LF, so mixed endings still dedupe\n  if (lines.at(-1) === '') lines.pop(); // ignore single trailing empty line\n  const seen = new Set(), out = [];\n  for (const row of lines) { // first row is the header: kept unchanged, seeded in seen\n    const before = seen.size;\n    seen.add(row); // one hash lookup; size grows only if the row is new\n    if (seen.size > before) out.push(row);\n  }\n  writeFileSync(`/output/${name.slice(0, -3)}.out`, out.length ? out.join('\\n') + '\\n' : '');\n}"

def main():
    text = ENTRY + "\n"
    assert len(text) <= 1000, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {path}")

if __name__ == "__main__":
    main()
