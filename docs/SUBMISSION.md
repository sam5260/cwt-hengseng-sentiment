# Submission — CWT HengSeng Sentiment Agent

Author: Samar Rai · samarrai2612@gmail.com · 2026-12-15

## What is verified in this checkout

Executed here, stdlib-only Python, free public endpoints only:

```bash
python run.py doctor          # sources, cost plan ($0.00), readiness — exit 0
python run.py run --days 10   # live pull + full report — exit 0
python run.py demo            # deterministic synthetic run — exit 0
python run.py selftest        # 61 tests — OK
python tools/secret_scan.py   # no secrets — exit 0
python tools/package.py       # release zip, refuses on a secret finding
```

### Live run (LIVE badge, real endpoints, zero cost)

Window 2026-12-07 → 2026-12-15 UTC for bars, posts and news. 10 assets, 60-minute bars.

| Count | Value |
|---|---|
| Social posts | 459 fetched (Naver 450 · Telegram 9 · LIHKG 0 asset mentions); 152 inside bar windows |
| News items | 74 |
| Price bars | 460 |
| Bar predictions | 395 out-of-sample |
| Next-day predictions | 10 |
| Cost | $0.00 |

Next-bar direction: ridge 45.1% vs 50.6% majority, 95% CI 40.3–50.4%,
Spearman IC −0.123; logistic 49.6%. Next-day direction: ridge 50.0% vs 10.0%
train-side majority on n=10 (HKEX 60.0%, KRX 40.0%). All ten rows test the
2026-12-14 close and are labelled by the 2026-12-15 close; 9 of 10 assets fell,
so a constant short would score 90%; ten rows on one date is not an edge. The
headline ridge (45.1%) and logistic (49.6%) models sit below the 50.6%
majority baseline on the bar task; the report states both caveats on the page.

**Coverage.** Sentiment features are bucketed per 60-minute bar; posts outside
a bar window are stored and counted but never reach the model. In this window
152 of 459 fetched posts were in-window. Per ticker: 0700 0, 9988 1, 3690 0,
1810 0, 1299 0, 005930 1, 000660 5, 035420 0, 035720 57, 373220 88. The split
is in `manifest.json` under `post_coverage` and in the report.

**Ablation**, identical splits: price columns only 40.3% ridge (IC −0.215,
4 cols; logistic 48.6%), sentiment columns only 44.1% (IC −0.043, 15 cols;
logistic 52.2%), both 45.1% (IC −0.123, 19 cols; logistic 49.6%). All three
ridge arms sit below the 50.6% majority; the best logistic arm is sentiment-only
at 52.2%, +1.6pp over majority and inside its ±4.9pp interval. Sentiment-only
still leads price-only directionally (ridge +3.8pp, logistic +3.5pp), but the
earlier build's larger gap was partly lookahead: the training filter selected
rows by feature time, and an overnight label could land after the test bar. The
filter now uses the label timestamp (and the label date for the daily model,
across both exchange calendars). The gap narrowed; it is not statistically
distinguishable from zero, and arms are unpaired. Each 95% interval is about
±4.8–4.9pp.

A live sample is committed at `docs/sample_report.html`.

LIHKG is the weak lane and it is visible as such: the site's keyword index
answers with 2017–2018 mega-threads, the category feed is rate-limited from
this host, and the 6 finance threads that survived the gate from 60 candidates
did not map to a HKEX asset alias. HKEX asset mentions therefore came from
Telegram alone in this window. The per-source breakdown in `report.html` and
`manifest.json` shows the zero.

### Demo run (DEMO badge, synthetic, deterministic)

3,612 posts (LIHKG 1,354 · Naver 1,351 · Telegram 907), 193 news, 600 bars,
54 splits, 540 bar predictions, 40 daily predictions. Logistic direction
accuracy 61.9% vs 51.7% majority; ridge IC +0.391; next-day 45.0% vs 60.0%
majority — below baseline and reported as-is. The fixture plants a weak
sentiment-to-next-bar signal. It proves the pipeline, alignment and
validation, not a market edge.

## What is not verified

- **LIHKG asset mentions in a live window.** The lane runs and returns
  threads; whether those threads mention the five HKEX names is a property of
  the day, not of the code. In the recorded window they did not.
- **Telegram HK coverage.** Channel search returns dated mentions, but only
  for channels that post tickers in English. The recorded window yielded 9.
- **HKEX social breadth.** Two lanes are wired per exchange, but HKEX is thin
  in practice: LIHKG produced 0 asset mentions and only 9988.HK appears at all
  (1 Telegram post); the other four HKEX names are social-silent. Treat the
  HKEX sentiment read as Telegram-only for this window; the zero is visible in
  `manifest.posts_by_source`, `tickers.csv` and the per-source bars.
- **Credentials.** The brief asks for API tokens. This build uses none: every
  lane is a public endpoint and the pipeline runs with an empty environment.
  The env names `APIFY_TOKEN` and `EXA_API_KEY` are declared in `.env.example`
  for compatibility and are unused by the code. No token value is stored in
  the repository or in the package; the secret scan reads `.env*` files and
  the packager excludes every `.env*` path, including the blank template,
  from the release zip.
- **Sustained uptime.** Both remaining social lanes are public endpoints with
  no SLA. They are paced and time-budgeted, and they degrade to zero for a
  source rather than failing the run.
- **Repo hosting.** Public repository: https://github.com/sam5260/cwt-hengseng-sentiment
  (branch `main`; `git log` shows the current head).

## Reviewer reproduction

```bash
git clone https://github.com/sam5260/cwt-hengseng-sentiment && cd cwt-hengseng-sentiment
python run.py demo        # no keys, deterministic, writes out/report.html
python run.py selftest    # 61 tests
python run.py run --days 10   # live, still no keys
```

## Endpoints and budget

| Role | Endpoint |
|---|---|
| HKEX social 1 | `https://lihkg.com/api_v2/thread/category` + `/thread/{id}` |
| KRX social 1 | `https://m.stock.naver.com/front-api/discussion/list` |
| HKEX + KRX social 2 | `https://t.me/s/{channel}?q={term}` |
| News | Yahoo Finance RSS, Google News RSS fallback |
| Prices | `https://query2.finance.yahoo.com/v8/finance/chart`, 60m, 10d |

Worst-case estimate at current config: $0.00. `APIFY_MAX_COST_USD` still gates
the run — the guard prices every event first and refuses when the cap cannot
cover the estimate, so a future paid actor cannot slip past it.

## Repo

Published and public: https://github.com/sam5260/cwt-hengseng-sentiment (branch `main`).

`out/`, `out-live/`, `.env`/`.env.*` secrets and `*.zip` were never tracked;
`.env.example` is tracked by design and contains blank values only. The only
generated artifact in history is `docs/sample_report.html`, labelled LIVE in
its badge.

Re-check before any future push:

```bash
python tools/secret_scan.py --history   # scans tracked content and history
git status --short                      # no .env, no out/, no *.zip
```

The demo and live outputs are gitignored. To ship a sample, commit exactly one
report as `docs/sample_report.html`, state whether it is LIVE or DEMO in the
README, and note the run date.

## Credential policy

- The pipeline needs no credentials. `.env` stays gitignored anyway so an
  optional OpenAI-compatible scorer can be added without a code change.
- `SUBMISSION_EMAIL.txt` contains no token values.
- If a token ever lands in a file, rotate it before committing.
