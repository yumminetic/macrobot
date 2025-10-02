# macrobot — Telegram Macro Data Bot

## Setup
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env && open -e .env  # edit with your tokens
python -m app.main

## Cloud Deploy (Railway/Fly/Render)
- Push to GitHub
- Add environment variables once (TELEGRAM_BOT_TOKEN, FRED_API_KEY, TZ, ALLOWED_USER_IDS)
- Deploy; no need to retype secrets later.

## Commands
/funding /cpi /ustcurve /srfprob /subscribe /unsubscribe
