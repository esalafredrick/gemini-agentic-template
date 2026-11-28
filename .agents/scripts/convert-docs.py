import sys
from pathlib import Path

SUPPORTED = {".docx", ".xlsx", ".pptx", ".pdf", ".html", ".htm", ".csv", ".md", ".txt"}

def main() -> int:
    raw_dir = Path("docs/raw")
    out_dir = Path("docs/ingested")
    out_dir.mkdir(parents=True, exist_ok=True)

    files = [p for p in sorted(raw_dir.rglob("*")) if p.is_file() and p.name != ".gitkeep"]
    if not files:
        print("No files found in docs/raw/. Drop client docs there and re-run.")
        return 0

    try:
        from markitdown import MarkItDown
    except ImportError:
        print('ERROR: markitdown is not installed. Run: pip install "markitdown[all]"')
        return 1

    converter = MarkItDown(enable_plugins=False)
    converted = 0

    for src in files:
        ext = src.suffix.lower()
        if ext not in SUPPORTED:
            print(f"SKIP (unsupported): {src}")
            continue

        rel = src.relative_to(raw_dir)
        dest = (out_dir / rel).with_suffix(".md")
        dest.parent.mkdir(parents=True, exist_ok=True)

        if ext in {".md", ".txt"}:
            text = src.read_text(encoding="utf-8", errors="replace")
        else:
            result = converter.convert_local(src)
            text = getattr(result, "markdown", None) or getattr(result, "text_content", "")

        dest.write_text(text.strip() + "\n", encoding="utf-8")
        converted += 1
        warning = " [WARNING: very little text — may be a scanned PDF needing OCR]" if len(text.strip()) < 40 else ""
        print(f"OK: {src} -> {dest}{warning}")

    print(f"\nConverted {converted} file(s) into docs/ingested/.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
