import subprocess, sys, shutil
from pathlib import Path
from playwright.sync_api import sync_playwright


def render(file):
    p = Path(file).resolve()
    body = subprocess.check_output(["pandoc", str(p), "-t", "html5"]).decode()
    import re, base64

    body = re.sub(
        r'src="([^"]+)"',
        lambda m: (
            'src="data:image/png;base64,'
            + base64.b64encode((p.parent / m[1]).read_bytes()).decode()
            + '"'
        ),
        body,
    )
    html = p.with_suffix(".html")
    html.write_text(
        """<!doctype html><html dir=rtl lang=fa><meta charset=utf-8><title>FSR · TRSI</title><style>
 body{font:15px/1.95 'DejaVu Sans';color:#142a40;margin:4% auto;width:90%;max-width:890px}
 h1,h2{color:#00665f;break-after:avoid}h2{border-top:1px solid #ccd;font-size:19px}
 img,table{width:100%;break-inside:avoid}table{font-size:12px;border-collapse:collapse}td,th{border-bottom:1px solid #abc;padding:4px}code,pre{direction:ltr;unicode-bidi:isolate;white-space:pre-wrap;overflow-wrap:anywhere}pre{background:#edf4fa;padding:10px}
 @page{size:A4;margin:16mm}</style>"""
        + body
    )
    with sync_playwright() as pw:
        b = pw.chromium.launch(
            executable_path=shutil.which("chromium") or shutil.which("google-chrome")
        )
        page = b.new_page()
        page.set_content(html.read_text())
        assert page.evaluate(
            "document.dir==='rtl' && [...document.images].every(i=>i.naturalWidth>0) && document.body.scrollWidth<=innerWidth"
        )
        pdf = p.with_suffix(".pdf")
        page.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True)
        assert len(subprocess.check_output(["pdftotext", pdf, "-"])) > 500


if __name__ == "__main__":
    render(sys.argv[1])
