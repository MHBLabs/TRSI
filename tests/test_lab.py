from fsr_trsi.lab import Handler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import shutil


def test_pages():
    with (
        ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server,
        sync_playwright() as pw,
    ):
        Thread(target=server.serve_forever, daemon=True).start()
        b = pw.chromium.launch(
            executable_path=shutil.which("chromium") or shutil.which("google-chrome")
        )
        p = b.new_page()
        errors = []
        p.on("pageerror", lambda e: errors.append(str(e)))
        p.goto(f"http://127.0.0.1:{server.server_port}/")
        p.locator("details:has(#summary) summary").click()
        p.wait_for_selector("#summary:not(:empty)")
        for n in range(1, 9):
            p.select_option("#nav", str(n))
            p.wait_for_selector(f'a[href="../data/raw/0{n}.json"]', timeout=4000)
            p.select_option("#case", index=1)
            p.locator("details:has(#detail) summary").click()
            assert "EXP-" in p.inner_text("#detail")
            if n == 1:
                for key in ["play", "pause", "step", "rev", "reset"]:
                    p.click("#" + key)
                for k in ["Speed", "Amplitude", "Frequency", "Turn"]:
                    p.fill("#" + k, "3")
            if n in [2, 5]:
                p.wait_for_selector("#output:not(:empty)")
                if n == 2:
                    p.select_option("#method", index=1)
                else:
                    p.select_option("#particles", index=1)
                p.fill("#eps", ".001")
                with p.expect_response("**/compute?*"):
                    p.click("#run")
                p.click("#animate")
                p.fill("#frame", "2")
            if n == 3:
                for k in ["save", "next", "c0", "load", "all"]:
                    p.click("#" + k)
                assert '"physicalEqual":true' in p.inner_text("#branch")
        assert not errors
        b.close()
        server.shutdown()


def test_observer_controls():
    with (
        ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server,
        sync_playwright() as pw,
    ):
        Thread(target=server.serve_forever, daemon=True).start()
        b = pw.chromium.launch(
            executable_path=shutil.which("chromium") or shutil.which("google-chrome")
        )
        p = b.new_page()
        p.goto(f"http://127.0.0.1:{server.server_port}/")
        p.select_option("#nav", "4")
        p.wait_for_selector("#knowledge", timeout=5000)
        assert "Internal 32/32" in p.inner_text("#knowledge")
        for k in "west":
            p.click("#" + k)
        assert "Internal 16/32" in p.inner_text("#knowledge")
        b.close()
        server.shutdown()
