#!/usr/bin/env python3
"""Deploy worker.js to Cloudflare Workers through the API.

Requires two environment variables:
  CLOUDFLARE_ACCOUNT_ID  the account that owns the Worker
  CLOUDFLARE_API_TOKEN   an API token with the Workers Scripts edit permission

Run build_worker.py first so worker.js is up to date.
"""
import json, os, sys, urllib.request, urllib.error, uuid

NAME = os.environ.get("WORKER_NAME", "bravoduck-2fa")
HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    account = os.environ.get("CLOUDFLARE_ACCOUNT_ID")
    token = os.environ.get("CLOUDFLARE_API_TOKEN")
    if not account or not token:
        sys.exit("Set CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN first.")
    code = open(os.path.join(HERE, "worker.js"), "rb").read()
    boundary = "----deploy" + uuid.uuid4().hex
    metadata = json.dumps({"main_module": "worker.js", "compatibility_date": "2025-01-15", "bindings": []})
    parts = []
    def field(name, value, filename=None, ctype="text/plain"):
        head = f"--{boundary}\r\nContent-Disposition: form-data; name=\"{name}\""
        if filename: head += f"; filename=\"{filename}\""
        head += f"\r\nContent-Type: {ctype}\r\n\r\n"
        parts.append(head.encode() + (value if isinstance(value, bytes) else value.encode()) + b"\r\n")
    field("metadata", metadata, ctype="application/json")
    field("worker.js", code, filename="worker.js", ctype="application/javascript+module")
    body = b"".join(parts) + f"--{boundary}--\r\n".encode()
    url = f"https://api.cloudflare.com/client/v4/accounts/{account}/workers/scripts/{NAME}"
    req = urllib.request.Request(url, data=body, method="PUT")
    req.add_header("Content-Type", f"multipart/form-data; boundary={boundary}")
    req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            resp = json.loads(r.read()); st = r.status
    except urllib.error.HTTPError as e:
        st, resp = e.code, json.loads(e.read())
    res = resp.get("result") or {}
    print("deploy:", st, resp.get("success"), "| id:", res.get("id"), "| etag:", res.get("etag"), "| errors:", resp.get("errors"))
    assert st == 200 and resp.get("success"), resp

if __name__ == "__main__":
    main()
