# CWT HengSeng Sentiment Agent — Startup Guide

**Samar Rai** · samarrai2612@gmail.com · v1.0.0 · Python 3.10+, stdlib only

Two exchanges, five assets each, two social sources per exchange:
HKEX = LIHKG + Telegram, KRX = Naver + Telegram. News via Yahoo Finance RSS
with a Google News RSS fallback; prices via Yahoo 60-minute bars. Every source
is free and public — no token, no account, no spend. The model predicts the next
bar and the next trading day, both checked out of sample.

---

## 1. Run it (no keys, no spend)

```bash
cd cwt-hengseng-sentiment
python run.py doctor          # sources, cost estimate ($0.00), readiness
python run.py demo            # deterministic synthetic run -> out/report.html
python run.py run --days 10   # live pull -> out/report.html
python run.py selftest        # unit + integration suite
python tools/secret_scan.py
```

- Demo is deterministic: same seed → same numbers → same report.
- Demo output is **synthetic** and the report says `DEMO — SYNTHETIC DATA` on a
  visible banner. It proves the pipeline, not a market edge.
- Last verified demo: 3,612 posts (lihkg 1,354 · naver 1,351 · telegram 907),
  193 news, 600 bars, 54 splits, 540 bar predictions, 40 daily predictions.
  Logistic direction accuracy 61.9% vs 51.7% majority; ridge IC +0.391.
  Next-day ridge 45.0% vs 60.0% majority — below baseline, shown as-is.

## 2. Live mode (free, no credentials)

```bash
python run.py doctor          # per-source plan, $0.00 estimate, keys: none
python run.py run --days 10
```

Last verified live run on 2026-12-15:

| Count | Value |
|---|---|
| Social posts | 459 fetched (naver 450 · telegram 9 · lihkg 0 asset mentions); 152 in bar windows |
| News / bars / feature rows | 74 / 460 / 460 |
| Bar / daily predictions | 395 / 10 |
| Cost | $0.00 |

Ridge next-bar accuracy 45.1% vs 50.6% majority (95% CI 40.3–50.4%, IC −0.123);
logistic 49.6%. Next-day ridge 50.0% vs 10.0% train-side majority on n=10: all
ten rows test the 2026-12-14 close and are labelled by the 2026-12-15 close, so
9/10 assets fell and a constant short would score 90% — not an edge. Ablation
on the same splits: price only 40.3% ridge (IC −0.215; logistic 48.6%),
sentiment only 44.1% (IC −0.043; logistic 52.2%), both 45.1% (IC −0.123;
logistic 49.6%). All three ridge arms sit below the 50.6% majority; the best
logistic arm (sentiment-only 52.2%) is +1.6pp over majority and inside its
±4.9pp interval. Sentiment-only still leads price-only directionally, but the
earlier build's larger gap was partly lookahead in the training filter (feature
time instead of label time), now fixed; the gap narrowed and is not
statistically distinguishable from zero. Arms are unpaired; per-arm interval
is about ±4.8–4.9pp.

Sentiment features are bucketed per 60-minute bar; only 152 of the 459 fetched
posts landed inside a bar window. Per-ticker in-window counts (0700 0, 9988 1,
3690 0, 1810 0, 1299 0, 005930 1, 000660 5, 035420 0, 035720 57, 373220 88) are
recorded in `manifest.json` under `post_coverage` and in the report.

`APIFY_MAX_COST_USD` still exists: the guard prices every planned event first and
refuses when the cap cannot cover it. Public endpoints price at $0.00, so it
never trips — but a paid lane could not be added without passing through it.
Responses are cached under `out/cache/` by day, so a rerun spends nothing and
makes no network calls.

The live report carries a `LIVE` badge, run date, window, and per-source counts.
LIHKG is the weak lane: its search index is stale and its category feed
rate-limits this host, so 6 finance threads were kept from 60 candidates and
none mapped to a HKEX asset alias. The zero is in the report and in
`manifest.json`.

## 3. Outputs (`out/`)

| File | What it holds |
|---|---|
| `report.html` | deliverable: LIVE/DEMO badge, per-exchange tables, per-source mentions, price+sentiment charts, predicted-vs-realised, validation |
| `tickers.csv` | ticker, name, price+UTC time, sentiment, direction, position+rule, S/R+method, mentions per source, n+1 bar and n+1 day predictions |
| `metrics.json` | bar and daily metrics, CIs, feature importance |
| `predictions.csv` | every out-of-sample bar prediction with realised outcome |
| `posts.jsonl` / `news.jsonl` / `bars.jsonl` | scored evidence |
| `manifest.json` | mode, `data_label`, counts, endpoints, sources, window |

## 4. Where things are

```
run.py                  zero-install entrypoint
src/hengagent/          ingest → normalize → sentiment → features → model → report
src/hengagent/ingest/free.py  LIHKG, Naver, Telegram, RSS, Yahoo chart lanes
src/hengagent/daily.py  next-trading-day close prediction and walk-forward
config/assets.json      10 assets, aliases, CJK and Korean names
config/sources.json     endpoints, lane budgets, validation settings
docs/research.md        source research, leakage controls, cost model
docs/REQUIREMENTS_CHECKLIST.md  brief → status → evidence
docs/SUBMISSION.md      publish and review steps
tools/package.py        deterministic release zip
tools/secret_scan.py    credential scan, fails on a hit
```

## 5. Honest limits

- Ten days × 60-minute bars is a demonstration window; CIs are wide by design.
- Social sentiment is noisy; engagement counts are snapshots.
- No fees, slippage, borrow or liquidity beyond the 10 bp position band.
- Public endpoints have no SLA. LIHKG throttles hard and its keyword index is
  years stale; Telegram previews only expose what a channel posts publicly.
  A dead lane contributes zero and says so instead of failing the run.
- Signals are research output, not investment advice.
