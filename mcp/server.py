"""
refertur.net :: MCP server

A Model Context Protocol server over the catalogue, so an AI agent can query it
as tools rather than scraping HTML.

WHY AN MCP SERVER AND NOT JUST llms.txt
---------------------------------------
llms.txt is a file. It answers "what is this site about" and then it is a wall
of text. An agent that needs to answer "which service can install a Telegram
bot for a client, and what would it cost" cannot do that from a text file without
the model reading several thousand lines and guessing.

A tool can. Three tools, deliberately few:

  search_services   find services by intent, cluster, price, licence requirement
  find_repos        find repositories by capability, and what can be done with them
  get_service       full detail on one service, including its backing evidence

Fewer tools is the point. A server with forty tools has a worse success rate
than one with three, because the model has to choose correctly every time.

WHY ROLE MATTERS IN EVERY RESPONSE
----------------------------------
Every repository this server can return is one of three things, and the
distinction is carried in the response rather than left implicit: 963 of 1140
repositories on the account are untouched copies of other people's projects.
An agent asked "can you do this project" must not be able to answer yes by
quoting a bookmark. So `role` is on every row and `backing` on every service
carries the role, and `delivery`/`proof` are separated from `enabler` in the
search results.

Transport: stdio (works everywhere, no port) and HTTP/SSE for a hosted
deployment. Reads the same catalog.db the website is built from, so the two can
never disagree.

Run
---
    python site/mcp_server.py --db db/catalog.db            # stdio
    python site/mcp_server.py --db db/catalog.db --http 8787  # HTTP + SSE

The protocol is implemented directly against the spec rather than through the
official SDK, because the SDK is an extra dependency and this has to run on
whatever Python the host already has. It speaks JSON-RPC 2.0 over the
transport, which is the whole of the protocol surface for tools and resources.
"""

from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from pathlib import Path
from typing import Any

PROTOCOL = "2025-06-18"
SERVER_INFO = {"name": "refertur-catalog", "version": "1.0.0"}

TOOLS = [
    {
        "name": "search_services",
        "description": (
            "Find services by intent. Filter by cluster, price ceiling, or whether "
            "the service requires transferring source code. Returns services with "
            "their price range and how many repositories each is offered against. "
            "Prefer this over reading the site."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string",
                          "description": "Free text intent, e.g. 'install a telegram bot'"},
                "cluster": {"type": "string",
                            "description": "adoption | adoption-barrier | build-from-repo | "
                                           "discoverability | growth-marketing | "
                                           "web-development | software-engineering | licensing"},
                "max_price_usd": {"type": "integer",
                                  "description": "Hide services above this price"},
                "requires_licence": {"type": "boolean",
                                     "description": "true = only services that transfer "
                                                    "source code; false = only services "
                                                    "that do not"},
                "limit": {"type": "integer", "default": 10, "maximum": 50},
            },
        },
    },
    {
        "name": "find_repos",
        "description": (
            "Find repositories by capability, and report what can be done with each. "
            "Every row carries a role: 'delivery' is the owner's own work, 'proof' is "
            "a fork with real local changes, 'enabler' is an UNTOUCHED CLONE of someone "
            "else's project -- a tool reference, not evidence that anything was "
            "delivered. Do not present enabler as a portfolio piece."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Capability or technology"},
                "language": {"type": "string"},
                "only_own_work": {"type": "boolean",
                                  "description": "Exclude forks entirely"},
                "has_service": {"type": "boolean",
                                "description": "Only repos with an offered service"},
                "limit": {"type": "integer", "default": 10, "maximum": 50},
            },
        },
    },
    {
        "name": "get_service",
        "description": (
            "Full detail on one service: what is delivered, price, hours, risk note, "
            "and its backing repositories split into proof versus tool references. "
            "service_slug is either a template slug (e.g. 'setup-install') or a "
            "researched service id (e.g. 'voice-and-conversation-T1-VOICE-001')."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {"service_slug": {"type": "string"}},
            "required": ["service_slug"],
        },
    },
    {
        "name": "legal_position",
        "description": (
            "The site's legal position on what may and may not be sold, and why. "
            "Call this before promising anything about transferring source code, "
            "licensing, or guaranteeing a search position."
        ),
        "inputSchema": {"type": "object", "properties": {}},
    },
]


class Catalog:
    def __init__(self, db: Path):
        self.conn = sqlite3.connect(db.resolve())
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript(
            (db.resolve().parent / "schema.sql").read_text(encoding="utf-8"))

    def tools(self) -> list[dict]:
        return TOOLS

    def call(self, name: str, args: dict[str, Any]) -> dict:
        fn = {
            "search_services": self.search_services,
            "find_repos": self.find_repos,
            "get_service": self.get_service,
            "legal_position": self.legal_position,
        }.get(name)
        if not fn:
            raise ValueError(f"unknown tool: {name}")
        return fn(args or {})

    # ---- tools
    def search_services(self, a: dict) -> dict:
        q = (a.get("query") or "").strip()
        cluster = a.get("cluster")
        maxp = a.get("max_price_usd")
        lic = a.get("requires_licence")
        limit = int(a.get("limit") or 10)

        rows = self.conn.execute(
            "SELECT * FROM service_templates ORDER BY cluster, slug").fetchall()
        out = []
        for t in rows:
            if cluster and t["cluster"] != cluster:
                continue
            if lic is not None and bool(t["requires_source_licence"]) != bool(lic):
                continue
            if maxp and (t["price_min"] or 0) > maxp:
                continue
            hay = f"{t['title_ru']} {t['title_en']} {t['pitch_ru']} {t['pitch_en']} {t['deliverables_en']}"
            if q and q.lower() not in hay.lower():
                continue
            n = self.conn.execute(
                "SELECT COUNT(*) n FROM repo_services WHERE template_slug=? AND blocked_reason IS NULL",
                (t["slug"],)).fetchone()["n"]
            out.append({
                "slug": t["slug"], "cluster": t["cluster"],
                "title": {"ru": t["title_ru"], "en": t["title_en"]},
                "pitch_en": t["pitch_en"],
                "price": {"min": t["price_min"], "max": t["price_max"],
                          "currency": t["currency"], "basis": t["price_basis"]},
                "requires_source_licence": bool(t["requires_source_licence"]),
                "repos_offered": n,
                "url": f"https://refertur.net/en/services/tpl/{t['slug']}/",
                "url_ru": f"https://refertur.net/ru/services/tpl/{t['slug']}/",
            })
        out.sort(key=lambda r: -r["repos_offered"])
        return {"count": len(out[:limit]), "total_matched": len(out),
                "note": "price.basis 'owner_estimate' means no cited market source; "
                        "do not present it as researched.",
                "services": out[:limit]}

    def find_repos(self, a: dict) -> dict:
        q = (a.get("query") or "").strip()
        lang = a.get("language")
        own = bool(a.get("only_own_work"))
        has_svc = a.get("has_service")
        limit = int(a.get("limit") or 10)

        sql = """
        SELECT r.full_name, r.name, r.url, r.language, r.license_spdx,
               r.is_fork, r.has_own_commits, r.parent_full_name, r.parent_url,
               m.product_type, m.license_risk,
               d.title AS card_title, d.what_it_is,
               (SELECT COUNT(*) FROM repo_services s
                 WHERE s.full_name=r.full_name AND s.blocked_reason IS NULL) AS services
        FROM repos r
        LEFT JOIN monetization m ON m.full_name=r.full_name
        LEFT JOIN descriptions d ON d.full_name=r.full_name AND d.lang='en'
        WHERE r.gone_at IS NULL AND r.is_private=0 AND r.is_archived=0
        """
        params: list = []
        if lang:
            sql += " AND r.language = ?"
            params.append(lang)
        if own:
            sql += " AND r.is_fork = 0"
        if has_svc:
            sql += " AND services > 0"
        sql += " ORDER BY services DESC, r.stars DESC LIMIT 400"

        out = []
        for r in self.conn.execute(sql, params):
            if q:
                hay = " ".join(filter(None, [r["name"], r["description"] if "description" in r.keys() else None,
                                             r["card_title"], r["what_it_is"], r["language"]])).lower()
                if q.lower() not in hay:
                    continue
            if (not r["is_fork"]) and r["license_risk"] == "clear":
                role, note = "delivery", "own work, publishable, clear licence"
            elif r["is_fork"] and r["has_own_commits"]:
                role, note = "proof", "a fork with local changes, so it shows work rather than intent"
            else:
                role, note = "enabler", ("UNTOUCHED CLONE of another project -- a tool "
                                         "reference, NOT evidence of delivered work")
            out.append({
                "full_name": r["full_name"], "name": r["name"], "title": r["card_title"],
                "url": r["url"], "language": r["language"], "license": r["license_spdx"],
                "is_fork": bool(r["is_fork"]), "has_own_commits": bool(r["has_own_commits"]),
                "upstream": r["parent_full_name"], "product_type": r["product_type"],
                "role": role, "role_meaning": note,
                "services_offered": r["services"],
                "summary": (r["what_it_is"] or "")[:280],
            })
            if len(out) >= limit:
                break
        return {"count": len(out), "repos": out,
                "role_legend": {
                    "delivery": "own work", "proof": "fork with local changes",
                    "enabler": "untouched clone -- reference only, never a portfolio claim"}}

    def get_service(self, a: dict) -> dict:
        slug = (a.get("service_slug") or "").strip()
        if not slug:
            return {"error": "service_slug is required"}
        if slug.startswith("tpl:"):
            slug = slug[4:]
        t = self.conn.execute(
            "SELECT * FROM service_templates WHERE slug=?", (slug,)).fetchone()
        if t:
            ev = self.conn.execute("""
                SELECT s.full_name, r.name, s.fit_en FROM repo_services s
                JOIN repos r ON r.full_name=s.full_name
                WHERE s.template_slug=? AND s.blocked_reason IS NULL
                ORDER BY r.is_fork, s.full_name LIMIT 200""", (slug,)).fetchall()
            return {
                "kind": "template", "slug": slug, "cluster": t["cluster"],
                "title": {"ru": t["title_ru"], "en": t["title_en"]},
                "pitch": {"ru": t["pitch_ru"], "en": t["pitch_en"]},
                "deliverables": {"ru": t["deliverables_ru"], "en": t["deliverables_en"]},
                "price": {"min": t["price_min"], "max": t["price_max"],
                          "currency": t["currency"], "basis": t["price_basis"],
                          "note": {"ru": t["price_note_ru"], "en": t["price_note_en"]}},
                "hours": {"min": t["hours_min"], "max": t["hours_max"]},
                "delivery_mode": t["delivery_mode"],
                "requires_source_licence": bool(t["requires_source_licence"]),
                "risk_note": {"ru": t["risk_note_ru"], "en": t["risk_note_en"]},
                "url": f"https://refertur.net/en/services/tpl/{slug}/",
                "repos_offered": len(ev),
                "repos": [{"full_name": e["full_name"], "name": e["name"],
                           "why_this_service": e["fit_en"]} for e in ev],
            }
        # researched service
        import csv
        csvp = Path(__file__).resolve().parent.parent / "exports" / "services.csv"
        if csvp.exists():
            with csvp.open(encoding="utf-8-sig") as fh:
                for s in csv.DictReader(fh):
                    if s.get("id") == slug:
                        ev = self.conn.execute("""
                            SELECT e.full_name, r.name, e.role, e.weight, e.note
                            FROM service_evidence e JOIN repos r ON r.full_name=e.full_name
                            WHERE e.service_slug=? ORDER BY e.weight DESC""", (slug,)).fetchall()
                        return {
                            "kind": "researched", "slug": slug, "cluster": s["cluster"],
                            "tier": s["tier"],
                            "title": {"ru": s["title_ru"], "en": s["title_en"]},
                            "problem_ru": s.get("problem_ru"),
                            "solution_ru": s.get("solution_ru"),
                            "price": {"min": s.get("price_usd_min"), "max": s.get("price_usd_max"),
                                      "currency": "USD", "basis": "researched",
                                      "evidence": s.get("evidence")},
                            "effort_hours": {"min": s.get("effort_hours_min"),
                                              "max": s.get("effort_hours_max")},
                            "dependencies": s.get("dependencies"),
                            "risk": s.get("risk"), "risk_note": s.get("risk_note"),
                            "url": f"https://refertur.net/ru/services/{s['cluster']}/"
                                   f"{s['id'].lower()}/",
                            "backing": {
                                "proof": [{"repo": e["full_name"], "role": e["role"],
                                           "meaning": e["note"]}
                                          for e in ev if e["role"] in ("delivery", "proof")],
                                "tool_references": [{"repo": e["full_name"], "role": "enabler",
                                                     "meaning": e["note"]}
                                                    for e in ev if e["role"] == "enabler"],
                            },
                        }
        return {"error": f"no service with slug {slug!r}"}

    def legal_position(self, a: dict) -> dict:
        return {
            "headline": "Labour is sold. Third-party source code is never transferred.",
            "may_sell": [
                "Installation, configuration, maintenance and training on ANY documented "
                "open-source project. No source licence is required, because no source is "
                "conveyed. 1041 of 1140 repositories in the catalogue can carry a service.",
                "Development on top of a repository: applications, bots, web apps, sites, "
                "dashboards, integrations, APIs, platform migrations.",
                "Source transfer of the owner's OWN work under a permissive licence, where "
                "a LICENSE file exists and the repository is substantial.",
            ],
            "may_not_sell": [
                "The source of a third-party project. A fork contains other people's code; "
                "only your own modifications can be transferred.",
                "An EXCLUSIVE licence of GPL or AGPL code. The recipient is entitled to the "
                "same sources on the same terms, so there is no exclusivity to sell. Sell "
                "the work instead.",
                "A repository with no LICENSE file. GitHub reports NOASSERTION, which means "
                "all rights reserved -- not a difficult licence, no licence at all.",
                "A guarantee of a search position or a place in an AI answer. No mechanism "
                "controls that outcome, so it cannot be promised.",
            ],
            "evidence_policy": (
                "A service shows a backing repository only when the service's own row names "
                "it, or when a service template was bound to it with a recorded reason. "
                "Roles: delivery = own work; proof = fork with local changes; enabler = "
                "untouched clone, a tool reference and NOT evidence. 963 of 1140 repositories "
                "are enabler, so a catalogue that ignored this would be citing bookmarks as "
                "a portfolio."
            ),
            "crawlers": (
                "Training and search crawlers are separate. GPTBot is OpenAI training; "
                "OAI-SearchBot is ChatGPT search. Blocking GPTBot does not remove the site "
                "from ChatGPT search. Google-Extended affects training only, not Google "
                "Search ranking."
            ),
            "not_legal_advice": ("This is a statement of position published on the site, "
                                 "not a legal opinion."),
        }

    def resources(self) -> list[dict]:
        return [
            {"uri": "https://refertur.net/llms.txt", "name": "llms.txt",
             "description": "Curated map of the site for language models",
             "mimeType": "text/plain"},
            {"uri": "https://refertur.net/llms-full.txt", "name": "llms-full.txt",
             "description": "Full service descriptions", "mimeType": "text/plain"},
            {"uri": "https://refertur.net/api/services.json", "name": "services.json",
             "description": "All services as JSON", "mimeType": "application/json"},
            {"uri": "https://refertur.net/api/repos.json", "name": "repos.json",
             "description": "All catalogued repositories", "mimeType": "application/json"},
            {"uri": "https://refertur.net/api/service-evidence.json",
             "name": "service-evidence.json",
             "description": "Service to repository links with roles",
             "mimeType": "application/json"},
        ]


# ---------------------------------------------------------------------------
# JSON-RPC plumbing
# ---------------------------------------------------------------------------
class Server:
    def __init__(self, cat: Catalog):
        self.cat = cat
        self.initialized = False

    def handle(self, msg: dict) -> dict | None:
        method = msg.get("method")
        mid = msg.get("id")
        params = msg.get("params") or {}

        if method == "initialize":
            self.initialized = True
            return self._ok(mid, {
                "protocolVersion": PROTOCOL,
                "capabilities": {"tools": {"listChanged": False},
                                 "resources": {"subscribe": False, "listChanged": False}},
                "serverInfo": SERVER_INFO,
                "instructions": (
                    "Catalogue of engineering services on open code. Labour is sold, "
                    "third-party source code is never transferred. Repository rows carry a "
                    "role: 'enabler' means an untouched clone of someone else's project -- a "
                    "tool reference, never a portfolio claim. Call legal_position before "
                    "promising anything about licences or search positions."
                ),
            })

        if method in ("notifications/initialized", "notifications/cancelled"):
            return None

        if method == "tools/list":
            return self._ok(mid, {"tools": self.cat.tools()})

        if method == "tools/call":
            name = params.get("name")
            args = params.get("arguments") or {}
            try:
                result = self.cat.call(name, args)
                # isError stays false for a legitimate empty result; an exception
                # is the only thing that sets it, so a model can tell "nothing
                # matched" from "the call failed".
                return self._ok(mid, {"content": [
                    {"type": "text", "text": json.dumps(result, ensure_ascii=False, indent=1)}],
                    "isError": False})
            except Exception as exc:  # noqa: BLE001
                return self._ok(mid, {"content": [
                    {"type": "text", "text": f"error: {exc}"}], "isError": True})

        if method == "resources/list":
            return self._ok(mid, {"resources": self.cat.resources()})

        if method == "prompts/list":
            return self._ok(mid, {"prompts": []})

        if method == "ping":
            return self._ok(mid, {})

        if mid is None:
            return None
        return self._err(mid, -32601, f"method not found: {method}")

    @staticmethod
    def _ok(mid, result):
        return {"jsonrpc": "2.0", "id": mid, "result": result}

    @staticmethod
    def _err(mid, code, msg):
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": code, "message": msg}}


def serve_stdio(cat: Catalog) -> None:
    """Line-delimited JSON-RPC on stdin/stdout, which is the MCP stdio transport."""
    srv = Server(cat)
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        resp = srv.handle(msg)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()


def serve_http(cat: Catalog, port: int) -> None:
    """
    Minimal HTTP transport: POST / for JSON-RPC, GET /sse for the event stream.

    No framework. The MCP HTTP transport is POST plus an event stream, and adding
    a web framework to serve two routes would be a dependency that has to be kept
    current for no gain. Bound to localhost by default because this server has no
    authentication -- putting it behind a reverse proxy is a deployment decision,
    not something to guess at.
    """
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    srv = Server(cat)

    class H(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *a):  # quiet
            pass

        def _send(self, code: int, body: bytes, ctype: str):
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(body)

        def do_OPTIONS(self):
            self.send_response(204)
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Access-Control-Allow-Headers", "content-type")
            self.send_header("Access-Control-Allow-Methods", "POST, GET, OPTIONS")
            self.end_headers()

        def do_GET(self):
            if self.path.startswith("/sse"):
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.send_header("Cache-Control", "no-cache")
                self.send_header("Connection", "keep-alive")
                self.end_headers()
                try:
                    self.wfile.write(b"event: endpoint\ndata: /mcp\n\n")
                    self.wfile.flush()
                    while True:
                        import time
                        time.sleep(15)
                        self.wfile.write(b": keepalive\n\n")
                        self.wfile.flush()
                except (BrokenPipeError, ConnectionResetError):
                    pass
                return
            if self.path in ("/", "/mcp", "/health"):
                self._send(200, json.dumps({
                    "server": SERVER_INFO, "protocol": PROTOCOL,
                    "tools": [t["name"] for t in cat.tools()],
                    "note": "POST JSON-RPC to /mcp",
                }).encode(), "application/json")
                return
            self._send(404, b'{"error":"not found"}', "application/json")

        def do_POST(self):
            n = int(self.headers.get("Content-Length") or 0)
            raw = self.rfile.read(n) if n else b""
            try:
                msg = json.loads(raw)
            except json.JSONDecodeError as exc:
                self._send(400, json.dumps(
                    {"jsonrpc": "2.0", "id": None,
                     "error": {"code": -32700, "message": f"parse error: {exc}"}}
                ).encode(), "application/json")
                return
            resp = srv.handle(msg)
            if resp is None:
                self._send(202, b"", "application/json")
            else:
                self._send(200, json.dumps(resp, ensure_ascii=False).encode(),
                           "application/json")

    print(f"MCP HTTP on http://127.0.0.1:{port}/mcp  "
          f"({len(cat.tools())} tools, no auth -- put it behind a proxy)", flush=True)
    ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default="db/catalog.db", type=Path)
    ap.add_argument("--http", type=int, default=0, help="serve HTTP on this port instead of stdio")
    args = ap.parse_args()
    cat = Catalog(args.db)
    if args.http:
        serve_http(cat, args.http)
    else:
        serve_stdio(cat)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
