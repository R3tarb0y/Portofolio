"""Public smoke tests for user-provided live URLs. No secret/API key input required."""
import argparse
import json
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


def valid_url(raw: str, *, allow_local: bool = False) -> str:
    x = urlsplit(raw)
    local = x.hostname in ("localhost", "127.0.0.1")
    if not (x.scheme == "https" or (allow_local and local and x.scheme == "http")):
        raise ValueError("Provide an HTTPS URL (or http://localhost only for local testing)")
    if not x.hostname or x.username or x.password or x.query or x.fragment:
        raise ValueError("URL must be a public origin without username/password/query/fragment")
    return raw.rstrip("/")


def check(title, url, *, require_json=False) -> bool:
    try:
        req = Request(url, headers={"User-Agent": "CosmicPortfolioV5/1.0 deployment verification"})
        with urlopen(req, timeout=12) as response:
            status = response.status
            content = response.read(4096) if require_json else b''
            if require_json:
                payload = json.loads(content)
                if payload.get("ok") is not True:
                    raise ValueError("No healthy JSON status")
                extra = ' capabilities=' + ','.join(payload.get('available', []))
            else:
                extra = ''
        success = 200 <= status < 400
        print(f"{'PASS' if success else 'FAIL'} {title:20} {status} {url}{extra}")
        return success
    except (HTTPError, URLError, TimeoutError, ValueError) as exc:
        print(f"FAIL {title:20} {url} — {exc}")
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--portfolio', help='https://actual-site.vercel.app')
    ap.add_argument('--gateway', help='https://actual-gateway.up.railway.app')
    ap.add_argument('--app', action='append', default=[], help='One original Laravel website URL, repeatable')
    ap.add_argument('--local', action='store_true', help='Allow local HTTP testing')
    args = ap.parse_args()
    if not any((args.portfolio, args.gateway, args.app)):
        ap.print_help(); return 2
    results = []
    try:
        if args.portfolio:
            base = valid_url(args.portfolio, allow_local=args.local)
            for route in ('/','/live-apps/','/playground/','/apps/drone-operations/'):
                results.append(check('portfolio '+route, base+route))
        if args.gateway:
            base = valid_url(args.gateway, allow_local=args.local)
            results.append(check('gateway /ping',base+'/ping',require_json=True))
            results.append(check('gateway /health',base+'/health',require_json=True))
        for i,raw in enumerate(args.app,1):
            results.append(check('actual web app '+str(i),valid_url(raw,allow_local=args.local)+'/'))
    except ValueError as exc:
        print('Invalid input:',exc); return 2
    return 0 if all(results) else 1

if __name__ == '__main__':
    sys.exit(main())
