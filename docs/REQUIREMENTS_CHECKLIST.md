# Requirements checklist — CWT HengSeng sentiment brief

Status values: DONE = implemented and executed in this checkout; PARTIAL = built
but a stated piece is unverified; MISSING = not delivered; PENDING = user action.

Last updated: 2026-12-15.

| # | Requirement | Status | Evidence |
|---|---|---|---|
| 1 | Python sentiment pipeline | DONE | `python run.py run` exit 0; live 460 feature rows, 395 out-of-sample bar predictions |
| 2 | Predict asset price at n+1 | DONE | `model.py` next-bar return; `daily.py` next-trading-day close; both in report |
| 3 | At least 2 sentiment sources | DONE | LIHKG, Naver, Telegram, Yahoo/Google news, prices; per-source features `sent_<source>` |
| 4 | Scrape social posts | DONE | `ingest/free.py`: LIHKG `api_v2`, Naver `front-api`, Telegram `t.me/s`. Free public endpoints, no key, no actor |
| 5 | Ingest news | DONE | Yahoo Finance RSS + Google News RSS fallback; 74 live items inside the 10-day cutoff (older headlines dropped, not relabelled) |
| 6 | 2 different social sources per exchange | DONE (code) / PARTIAL (live) | HKEX LIHKG+Telegram, KRX Naver+Telegram wired and tested. In the live window LIHKG returned 0 asset mentions and only 9988.HK had any HKEX mentions (1 Telegram post); 4 of 5 HKEX names are social-silent. Shown in `manifest.posts_by_source`, `tickers.csv` and the per-source bars; disclosed in the email |
| 7 | 5 assets per exchange | DONE | `config/assets.json`: 10 assets, 2 exchanges; `doctor` prints 10 across HKEX, KRX |
| 8 | Posts for last 10 days | DONE | Window filter `days=10` applied per source, including LIHKG bump time and news publish time; live spans: posts 2026-12-07 → 2026-12-15, news 2026-12-07 → 2026-12-15, bars 2026-12-07 → 2026-12-15 (all in `manifest.spans`); `--days` also sets the Yahoo range |
| 9 | Search by ticker, cashtag, keyword | DONE | `AliasIndex` aliases + cashtags; digit aliases cashtag-only; `telegram_queries`; alias tests |
| 10 | UTC timestamp, text, engagement, follower counts | DONE | `normalize.py` per-source mappings; Naver `views/likes/dislikes`, LIHKG `like_count/dislike_count/reply_count`, Telegram views/forwards |
| 11 | Align posts to price bars | DONE | `features.py` bucket-end alignment; future-post injection test |
| 12 | Per ticker: ticker, name, price, sentiment, direction, position, S/R | DONE | `out/tickers.csv`; report snapshot tables; S/R method column |
| 13 | Visual report sorted by mentions / sentiment, per exchange | DONE | `report.py`: two per-exchange tables; `out/report.html` |
| 14 | Self-contained HTML, inline SVG | DONE | No external assets; price+sentiment, mentions-per-source, predicted-vs-realised |
| 15 | Predict n+1 and check out of sample | DONE | Chronological walk-forward; the train filter is on the label timestamp, not the feature timestamp, so an overnight label cannot land after the test bar. Live 79 splits, `metrics.json` methods and CIs |
| 16 | Next-trading-day check, per exchange/asset | DONE | `daily.py`; live 10 daily predictions (n is small because labels must close before the test date across both calendars); per-exchange table guarded for n/a |
| 17 | Budget guard / cost cap | DONE | `APIFY_MAX_COST_USD` read from env (default 3.00); guard prices each event and raises when the plan clears the cap; negative cap raises; live estimate $0.00; refusal tests |
| 18 | LIVE vs DEMO labeling | DONE | Report badge + banner; `manifest.data_label`; badge test both modes |
| 19 | Remove watermark system | DONE | `watermark.py`, checker, verify command, sidecar and guard removed; plain footer + `<meta name="author">` |
| 20 | Keep tests green, add new tests | DONE | 61 tests pass (`python run.py selftest`); free-source, alias, finance-gate, budget refusal, price isolation, Naver mixed timestamps, window cutoffs, post coverage, label-leak guards, daily MAE, S/R, badge, packaging and secret-scan edges covered |
| 21 | Repo hygiene / secret scan | DONE | `.gitignore` covers `.env*` secrets (blank `.env.example` tracked by design), `out/`, `out-live/`, `*.zip`; `tools/secret_scan.py` exits 0 and scans chunked HTML/`.env*`; package excludes `.env*`, key suffixes and fails on a finding |
| 22 | Submission docs and email draft | DONE | `docs/SUBMISSION.md`, `SUBMISSION_EMAIL.txt`; no token values |
| 23 | Live scrape + live metrics | DONE | `python run.py run --days 10` exit 0 on 2026-12-15: 459 posts (152 inside bar windows), 74 news, 460 bars, 395 bar predictions, 10 daily, $0.00; ridge ablation price 40.3% / sentiment 44.1% / both 45.1%, all below the 50.6% majority (logistic 48.6% / 52.2% / 49.6%; sentiment-only +1.6pp over majority, inside its ±4.9pp interval, arms unpaired); next-day n=10 is one test date (2026-12-14 close, labelled 2026-12-15) with 9/10 assets down, stated as not an edge |
| 24 | Push repo and send link | DONE | https://github.com/sam5260/cwt-hengseng-sentiment (public, `main`); sample report committed |
| 25 | Tokens sent separately | N/A | Pipeline needs no credentials: every lane is public. If the brief requires a token, the env names are `APIFY_TOKEN` and `EXA_API_KEY`; both are unused and no value is stored |
