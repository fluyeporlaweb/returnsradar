# lotradar

Open-source scraper and dataset schema for European liquidation and returns-pallet auctions. First source: Jobalots (public API, no auth).

Part of the **lotradar** project: a sourcing radar for pallet resellers (live lots, closing-price comps, max-bid estimates). The web app and the valuation engine live in a private repo.

## What works today

`scrapers/jobalots.py` pulls live and recently closed lots from the Jobalots API, normalises them and merges them with the previous snapshot (keeping `first_seen` and historical `final_bid`).

```
python3 scrapers/jobalots.py --categories all --out data/lots.json
python3 scrapers/jobalots.py --categories electronics,tools-diy --max-pages 12
python3 scrapers/jobalots.py --categories all --pallets-only --out data/pallets.json
```

Verified run (18 Dec 2026): 3 categories, 36 requests, **3,446 lots** (95 pallets), median current bid **5.0 % of RRP**.

## The Jobalots API (public, no auth)

| Endpoint | Use |
|---|---|
| `POST /api/auction-list-v2` | Lot listing, paginated, 100 per page |
| `GET /api/auction-filter-list` | Categories, conditions, lot types, countries, vendors, price ranges |
| `GET /api/all-bid-list/{sku}` | Full bid history of one lot |

Base: `https://live.jobalots.com` · rate limit header: `x-ratelimit-limit: 10000` · `robots.txt` on the API host is empty; the main site allows `/products`.

**Constraints found by testing (they shape the scraper):**
- The result window is capped at **10,000 items** (offset < 10000). With 100 per page you can only reach page 100, so the catalogue (~41,000 lots) must be **partitioned by category**.
- `category_slug` works as a filter: `{"category_slug": ["health-beauty"]}`. `category`, `categories`, `condition`, `type`, `type_slug`, `lot_type` and friends are silently ignored.
- There is **no server-side filter for lot type** (parcels / pallets / truck_load). Filter client-side on `manifest.type_slug`.
- Roughly **98 % of lots are single-item "parcels"**; pallets are ~1.7 %.

**Fields per lot:** id, sku, url, title, category, lot type, condition, brands, units, total RRP, RRP per unit, current bid, currency, bid count, unique bidders, start/end time, origin country, weight, discount %, suggested price, manifest id.

**Not available:** the item-level manifest (EAN per reference). That is only on the lot page or after purchase, so valuation has to rely on RRP + condition + category + historical closing comps.

## Data schema

`source, source_id, sku, url, title, category, lot_type, condition, brands, units, rrp_total, rrp_per_unit, current_bid, currency, bid_count, unique_bidders, start_at, end_at, ships_from, weight_kg, discount_pct, suggested_price, manifest_id, status, final_bid, first_seen, fetched_at`

`final_bid` is what feeds the comps: it is frozen once the lot has closed.

## Cadence and cost

Two runs a day (06:00 and 18:00 UTC) are enough for SEO, the digest and capturing closing prices. A full pass is ~450 requests (one partition per category) at 1 request/second: about 17 minutes, well inside GitHub Actions' free tier.

## Related

- [awesome-design-stack](https://github.com/fluyeporlaweb/awesome-design-stack) · [gh500index](https://github.com/fluyeporlaweb/gh500index) · [apify-marketing-actors](https://github.com/fluyeporlaweb/apify-marketing-actors)
- Made by [fluyeporlaweb](https://fluyeporlaweb.com/?src=lotradar)

## License

MIT for the code. The scraped data is not redistributed here beyond a small sample; check each source's terms before republishing.
