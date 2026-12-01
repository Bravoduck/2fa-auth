#!/usr/bin/env python3
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
html = open(os.path.join(HERE, "dist", "index.html"), encoding="utf-8").read()
jsqr = open(os.path.join(HERE, "dist", "jsqr.js"), encoding="utf-8").read()

worker = """const HTML = %s;
const JSQR = %s;
const HEADERS = {
  "content-type": "text/html; charset=utf-8",
  "content-security-policy": "default-src 'none'; script-src 'self' 'unsafe-inline'; style-src 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src data: blob:; media-src blob:; base-uri 'none'; form-action 'none'; frame-ancestors 'none'",
  "x-content-type-options": "nosniff",
  "referrer-policy": "no-referrer",
  "permissions-policy": "camera=(self), microphone=(), geolocation=(), payment=()",
  "cross-origin-opener-policy": "same-origin",
  "cache-control": "no-cache"
};
const JS_HEADERS = {
  "content-type": "application/javascript; charset=utf-8",
  "cache-control": "public, max-age=86400",
  "x-content-type-options": "nosniff"
};
export default {
  async fetch(request) {
    const url = new URL(request.url);
    if (url.pathname === "/healthz") return new Response("ok", { headers: { "content-type": "text/plain" } });
    if (url.pathname === "/jsqr.js") return new Response(JSQR, { headers: JS_HEADERS });
    return new Response(HTML, { headers: HEADERS });
  }
};
""" % (json.dumps(html), json.dumps(jsqr))

out = os.path.join(HERE, "worker.js")
open(out, "w", encoding="utf-8").write(worker)
print("worker.js:", len(worker), "bytes, html:", len(html), "bytes, jsqr:", len(jsqr), "bytes")
