#!/usr/bin/env python3
"""
Push the canonical :root block from brand/tokens.css into each page.

Pages stay self-contained on purpose: the live /build page is FTP'd from a
different repo that has no brand/ folder, so a <link> to tokens.css would
deploy with no colors. Generating the block keeps one source of truth
without a runtime dependency.

Any token a page defines that is NOT in tokens.css, plus any value it
overrides (e.g. --max), is preserved in a hand-editable override block.

    python3 brand/sync-tokens.py            # apply
    python3 brand/sync-tokens.py --check    # report only, exit 1 if stale
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOKENS = ROOT / "brand" / "tokens.css"
START = "/* @tokens:start : generated from brand/tokens.css. Do not edit by hand. */"
END = "/* @tokens:end */"

def brace_block(text, start_idx):
    """Return (block_text, end_index) for a {...} starting at/after start_idx."""
    open_i = text.index("{", start_idx)
    depth, i = 0, open_i
    while i < len(text):
        if text[i] == "{": depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[open_i:i+1], i + 1
        i += 1
    raise ValueError("unbalanced braces")

def canonical_decls():
    """Copy the whole @sync region verbatim: the :root block plus any
    context-scoped overrides (dark grounds flipping --accent-text)."""
    css = TOKENS.read_text()
    region = css[css.index("/* @sync:start */") + len("/* @sync:start */")
                 : css.index("/* @sync:end */")].strip("\n")
    m = re.search(r"^:root\s*\{", region, re.M)
    root_block, _ = brace_block(region, m.start())
    return region.splitlines(), dict(
        re.findall(r"(--[a-z0-9-]+)\s*:\s*([^;]+);", root_block))

def page_tokens(block):
    return dict(re.findall(r"(--[a-z0-9-]+)\s*:\s*([^;]+);", block))

def main():
    check = "--check" in sys.argv
    decls, canon = canonical_decls()
    targets = sorted(p for p in ROOT.glob("*.html"))
    stale = []

    for path in targets:
        text = path.read_text()

        if START in text and END in text:
            head = text.index(START)
            tail = text.index(END) + len(END)
            existing_block = text[head:tail]
            after = text[tail:]
            m_over = re.match(r"\s*:root\s*\{[^}]*\}", after)
            overrides = page_tokens(m_over.group(0)) if m_over else {}
            replace_from, replace_to = head, tail + (len(m_over.group(0)) if m_over else 0)
        else:
            m = re.search(r"^\s*:root\s*\{", text, re.M)
            if not m:
                continue
            block, end_i = brace_block(text, m.start())
            existing = page_tokens(block)
            overrides = {k: v.strip() for k, v in existing.items()
                         if k not in canon or v.strip() != canon[k].strip()}
            replace_from, replace_to = m.start(), end_i

        new = [START] + decls + [END]
        if overrides:
            new += ["", "/* page-specific. hand-edited, kept across syncs. */", ":root {"]
            new += [f"    {k}: {v};" for k, v in sorted(overrides.items())]
            new += ["}"]
        new_text = text[:replace_from] + "\n".join(new) + text[replace_to:]

        if new_text != text:
            stale.append(path.name)
            if not check:
                path.write_text(new_text)
                ov = f"  (+{len(overrides)} override{'s' if len(overrides)!=1 else ''})" if overrides else ""
                print(f"  synced  {path.name}{ov}")
        elif not check:
            print(f"  ok      {path.name}")

    if check:
        if stale:
            print("stale, run without --check:", ", ".join(stale)); return 1
        print("all pages match brand/tokens.css"); return 0
    print(f"\n{len(stale)} file(s) updated.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
