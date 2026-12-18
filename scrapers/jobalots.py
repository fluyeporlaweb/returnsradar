#!/usr/bin/env python3
"""
Scraper de Jobalots (API pública, sin autenticación).

Endpoints:
  POST https://live.jobalots.com/api/auction-list-v2      listado de lotes (paginado)
  GET  https://live.jobalots.com/api/auction-filter-list  categorías, condiciones, tipos, países
  GET  https://live.jobalots.com/api/all-bid-list/{sku}   historial de pujas de un lote

Limitaciones del API (verificadas el 18/12/2026):
  - La ventana de resultados está limitada a 10.000 (offset < 10000). Con per_page=100
    solo se puede llegar a la página 100. Por eso se particiona por categoría.
  - No hay filtro por tipo de lote (parcels / pallets / truck_load): se filtra en cliente.
  - Sí funciona el filtro por categoría: {"category_slug": ["health-beauty"]}.

Uso:
    python3 scrapers/jobalots.py --categories all --out data/lots.json
    python3 scrapers/jobalots.py --categories electronics,tools-diy --max-pages 15
    python3 scrapers/jobalots.py --categories all --pallets-only --out data/pallets.json

Cortesía: 1 petición por segundo, User-Agent identificado, reintentos con backoff.
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

API = "https://live.jobalots.com/api"
UA = "lotradar-scraper/0.2 (+https://github.com/fluyeporlaweb/lotradar)"
HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json",
    "Origin": "https://jobalots.com",
    "Referer": "https://jobalots.com/",
    "lang": "en",
    "currency": "GBP",
    "User-Agent": UA,
}


def _request(url, body=None, retries=3):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method="POST" if data else "GET", headers=HEADERS)
    last = None
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                payload = json.loads(r.read().decode())
            if payload.get("error"):
                raise RuntimeError(payload.get("message", "API error"))
            return payload["result"]
        except (urllib.error.URLError, TimeoutError, RuntimeError, json.JSONDecodeError) as e:
            last = e
            time.sleep(2 ** attempt * 2)
    raise RuntimeError(f"fallo en {url}: {last}")


def categories():
    """Devuelve los slugs de categoría de nivel superior."""
    res = _request(f"{API}/auction-filter-list")
    return [c["slug"] for c in res.get("category_list", []) if c.get("slug")]


def page(slug, n, per_page=100):
    body = {"page": n, "per_page": per_page}
    if slug:
        body["category_slug"] = [slug]
    return _request(f"{API}/auction-list-v2", body)


def _f(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def norm(item, now):
    man = item.get("manifest") or {}
    bid = item.get("current_bid") or {}
    end_at = item.get("end_at")
    ended = bool(end_at) and end_at < now
    return {
        "source": "jobalots",
        "source_id": item.get("id"),
        "sku": item.get("sku"),
        "url": item.get("auction_url"),
        "title": item.get("title"),
        "category": item.get("category"),
        "lot_type": man.get("type_slug"),
        "condition": man.get("condition_slugs"),
        "brands": man.get("brands"),
        "units": man.get("total_quantity") or item.get("qty"),
        "rrp_total": _f(item.get("rrp_gbp_price") or item.get("rrp")),
        "rrp_per_unit": _f(item.get("unit_rrp_gbp_price")),
        "current_bid": _f(bid.get("bid_price") or item.get("latest_bid_price")),
        "currency": (item.get("currency_detail") or {}).get("currency"),
        "bid_count": item.get("bid_count"),
        "unique_bidders": item.get("unique_bidder_count"),
        "start_at": item.get("start_at"),
        "end_at": end_at,
        "ships_from": item.get("country_iso") or item.get("ships_from"),
        "weight_kg": _f(item.get("weight")),
        "discount_pct": item.get("discount"),
        "suggested_price": _f(item.get("suggested_price")),
        "manifest_id": item.get("manifest_id"),
        "status": "ended" if ended else "live",
        "final_bid": _f(bid.get("bid_price")) if ended else None,
        "fetched_at": now,
    }


def merge(old, new):
    """Deduplica por id y conserva first_seen y el final_bid histórico."""
    by_id = {str(l["source_id"]): l for l in old}
    out, seen = [], set()
    for l in new:
        key = str(l["source_id"])
        if key in seen:
            continue
        seen.add(key)
        prev = by_id.get(key)
        if prev:
            l["first_seen"] = prev.get("first_seen", l["fetched_at"])
            if l["status"] == "ended":
                l["final_bid"] = l["final_bid"] or prev.get("final_bid") or prev.get("current_bid")
            else:
                l["final_bid"] = prev.get("final_bid")
        else:
            l["first_seen"] = l["fetched_at"]
        out.append(l)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--categories", default="all", help="'all' o lista separada por comas")
    ap.add_argument("--max-pages", type=int, default=100, help="páginas por categoría (máx. 100 por la ventana del API)")
    ap.add_argument("--sleep", type=float, default=1.0)
    ap.add_argument("--out", default="data/lots.json")
    ap.add_argument("--pallets-only", action="store_true")
    args = ap.parse_args()

    slugs = categories() if args.categories == "all" else [s.strip() for s in args.categories.split(",") if s.strip()]
    print(f"categorías: {len(slugs)} -> {', '.join(slugs)}", file=sys.stderr)

    now = datetime.now(timezone.utc).isoformat()
    lots, requests = [], 0
    for slug in slugs:
        first = page(slug, 1)
        requests += 1
        last_page = min(first.get("last_page") or 1, args.max_pages)
        lots.extend(norm(i, now) for i in first.get("data", []))
        print(f"[{slug}] 1/{last_page} (total catálogo: {first.get('last_page')})", file=sys.stderr)
        for n in range(2, last_page + 1):
            time.sleep(args.sleep)
            res = page(slug, n)
            requests += 1
            items = res.get("data", [])
            if not items:
                break
            lots.extend(norm(i, now) for i in items)
            if n % 10 == 0 or n == last_page:
                print(f"[{slug}] {n}/{last_page} (acumulado {len(lots)})", file=sys.stderr)
        time.sleep(args.sleep)

    if args.pallets_only:
        lots = [l for l in lots if l["lot_type"] in ("pallets", "truck_load")]

    old = []
    if os.path.exists(args.out):
        try:
            old = json.load(open(args.out))
        except json.JSONDecodeError:
            old = []
    merged = merge(old, lots)

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w") as f:
        json.dump(merged, f, ensure_ascii=False, separators=(",", ":"))

    live = sum(1 for l in merged if l["status"] == "live")
    pallets = sum(1 for l in merged if l["lot_type"] in ("pallets", "truck_load"))
    print(f"guardado {args.out}: {len(merged)} lotes | vivos {live} | palets {pallets} | peticiones {requests}", file=sys.stderr)


if __name__ == "__main__":
    main()
