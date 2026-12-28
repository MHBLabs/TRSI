"""Loopback-only lab. Limit file serving to public research outputs."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json, mimetypes
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from .p02 import simulate
from .p05 import chain


def experiment(args):
    if "particles" in args:
        n = int(args["particles"])
        eps = float(args["eps"])
        assert n in (2, 10, 50, 100, 500, 1000) and 0 <= eps <= 1
        d = chain(32, n, kind=2, eps=eps)
        return d
    m = int(args["model"])
    method = args["method"]
    if (
        m not in range(6)
        or method not in ("euler", "rk4", "verlet", "symplectic")
        or method in ("verlet", "symplectic")
        and m not in (0, 3, 4)
    ):
        raise ValueError()
    s, f, r, e = simulate(m, 200, eps=float(args["eps"]))
    return dict(metrics=s, F=f, R=r, energy=e)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        u = urlsplit(self.path)
        try:
            if u.path == "/compute":
                data = json.dumps(
                    experiment({k: v[0] for k, v in parse_qs(u.query).items()}),
                    default=lambda v: v.tolist(),
                    allow_nan=False,
                ).encode()
                mime = "application/json"
            else:
                p = Path(u.path.lstrip("/") or "dashboard/index.html")
                if (
                    ".." in p.parts
                    or p.parts[0]
                    not in (
                        "dashboard",
                        "data",
                        "reports",
                        "figures",
                        "research",
                        "RESEARCH_STATE.md",
                    )
                    or not p.resolve().is_relative_to(Path.cwd())
                ):
                    raise ValueError()
                data = p.read_bytes()
                mime = mimetypes.guess_type(p)[0] or "text/plain"
            self.send_response(200)
            self.send_header("Content-Type", mime + "; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except (ValueError, AssertionError, KeyError, OSError):
            self.send_error(400)


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
