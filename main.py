"""Write the judged entry text: one short Node program (main.mjs) that
deduplicates CSV rows, to /output/entry.txt (fallback ./entry.txt)."""
import os

ENTRY = "// CSV dedupe: header once, first occurrence kept, order preserved.\n// /input/<id>.in -> /output/<id>.out; rows compared as whole lines.\nimport { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';\n\nmkdirSync('/output', { recursive: true });\nfor (const name of readdirSync('/input')) {\n  if (!name.endsWith('.in')) continue;\n  const text = readFileSync(`/input/${name}`, 'utf8');\n  // LF-only (common case) splits without regex; CRLF still compares equal.\n  const lines = text.split(text.includes('\\r') ? /\\r?\\n/ : '\\n');\n  if (lines.at(-1) === '') lines.pop(); // drop trailing empty line\n  const seen = new Set(), out = [];\n  // Header seeds seen, so it prints once. Left size is read before add()\n  // runs, so it grows exactly when the row is new: one hash lookup/row.\n  for (const row of lines)\n    if (seen.size < seen.add(row).size) out.push(row);\n  writeFileSync(`/output/${name.slice(0, -3)}.out`, out.length ? out.join('\\n') + '\\n' : '');\n}"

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
