# TODO / status — CWT HengSeng Sentiment Agent

Last updated: 2026-12-15. Author: Samar Rai · samarrai2612@gmail.com

Line count: ~5.8k Python. Tests: 61, all green. Live run: done, $0.00.

## Done

- [x] Two exchanges, five assets each; alias tables for en / zh-Hant / zh-Hans / ko
- [x] Three free social lanes: LIHKG `api_v2`, Naver `front-api`, Telegram `t.me/s`
      preview search; per-source features
- [x] Free news (Yahoo RSS, Google News fallback) and Yahoo 60-minute bars
- [x] Sentiment: multilingual lexicon with negation; optional OpenAI-compatible scorer
- [x] Features: 19 columns incl. `sent_<source>` and `log_mentions_<source>`
- [x] Walk-forward next-bar validation with 1-bar embargo
- [x] Next-trading-day close prediction, walk-forward by calendar date
- [x] Ridge, logistic, majority/momentum/always-long baselines, seeded bootstrap CI
- [x] Ablation: price-only vs sentiment-only vs both on identical splits, in the
      report and in `metrics.json`
- [x] Budget guard: `APIFY_MAX_COST_USD`, per-event estimate, refuse over cap
- [x] Report: LIVE/DEMO badge, per-exchange mention and sentiment tables, inline
      SVG price+sentiment, mentions per source, predicted-vs-realised scatter
- [x] `tickers.csv` with price+UTC, sentiment, direction, position+rule, S/R+method,
      mentions per source, next-bar and next-day predictions
- [x] Watermark system removed; plain footer and `<meta name="author">` only
- [x] `doctor` with source list, cost plan, readiness; console-encoding hardened
      so a cp1252 terminal cannot kill a successful run
- [x] 61 tests green, including no-lookahead, adapters, budget, daily, S/R, badges,
      post coverage, Naver mixed timestamps, and a cp1252 subprocess regression
- [x] Secret scan; `.gitignore` covers `.env*`, `out/`, `out-live/`, `*.zip`
- [x] `docs/REQUIREMENTS_CHECKLIST.md`, `docs/SUBMISSION.md`, `SUBMISSION_EMAIL.txt`
- [x] Deterministic release packaging (`tools/package.py`)
- [x] Live run recorded: 459 posts, 74 news, 460 bars, 395 bar predictions,
      10 daily predictions, cost $0.00
- [x] Live sample report committed as `docs/sample_report.html`
- [x] Git repository initialised, first commit made
- [x] Independent audit fixes: budget cap read from env and enforced, per-symbol
      price isolation, LIHKG/news window cutoffs, honest lane spans in manifest,
      daily logistic no longer borrows ridge MAE, ablation intervals in report
- [x] Lookahead removed from both walk-forwards: train rows are filtered by the
      label timestamp (bar model) and the label date (daily model), which closes
      overnight and cross-exchange leaks; numbers re-run and documentation
      rewritten around the lower, honest results
- [x] `--days` drives the Yahoo range; mentions total is the sum of per-source
      counts; release package and secret scan skip `out-live/`
- [x] Audit follow-ups: `post_coverage` in manifest/report (152/459 live posts in
      bar windows, per-ticker split); daily n=10 disclosed as one test date
      (2026-12-14 close, labelled 2026-12-15) with 9/10 down; Naver dd/mm/yyyy timestamps parsed and unparseable pages walked;
      prices and util hardened against `N/A`/bad epochs; empty payloads not
      cached; secret scan reads chunked HTML and `.env*`, package excludes `.env*`
      and key suffixes; deterministic zip (`create_system = 3`)

## Open

- [x] Push to a remote and send the link — https://github.com/sam5260/cwt-hengseng-sentiment
- [ ] Send the email draft to the reviewer, including the HKEX coverage caveat
      and the token position (both are in `SUBMISSION_EMAIL.txt`)
- [ ] Decide whether the LIHKG lane is worth keeping: it is throttled, its
      keyword index is stale, and it contributed 0 asset mentions in the live
      window. Options: keep as best-effort, swap for a second Telegram/Naver
      lane, or drop it and say HKEX is Telegram-only
- [ ] Tune keyword sets against real hit rates; log assets with too little data
- [ ] Add a per-asset minimum-coverage guard so a thinly covered ticker is
      flagged rather than silently modelled

## Known weaknesses

- Ten days is a demonstration window; the next-day table is ten rows on one test
  date (9/10 assets fell), so its majority baseline is train-side and not an
  edge. Reported as such.
- Only 152 of 459 fetched live posts landed inside a bar window; five of ten
  tickers had 0–1 usable posts. The manifest and report carry the split.
- LIHKG contributes no asset mentions in the recorded live window: 6 kept
  threads mapped to no HKEX alias. HKEX social read is Telegram alone there.
- Public endpoints have no SLA; a lane can return zero on any given day.
- No fees, slippage, borrow or liquidity beyond the 10 bp position band.
- Lexicon misses sarcasm, slang and code-switching; LLM scorer is optional.
