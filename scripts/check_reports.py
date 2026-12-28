from pathlib import Path
import subprocess

for md in sorted(Path("reports").glob("**/*REPORT.md")):
    html = md.with_suffix(".html").read_text()
    assert "dir=rtl" in html and "<table" in html
    assert (
        len(subprocess.check_output(["pdftotext", md.with_suffix(".pdf"), "-"])) > 500
    )
    if md.name.startswith("PHASE"):
        assert md.read_text().count("## ") >= 34
    print(md)
