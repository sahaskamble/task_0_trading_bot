# Trading Bot – Binance Futures Testnet

CLI trading bot for Binance Futures Testnet (USDT-M). Supports Market, Limit, and Stop-Limit orders.

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py           # Binance API wrapper (HMAC signing)
│   ├── orders.py           # Order construction + display
│   ├── validators.py       # Input validation
│   └── logging_config.py  # File + console logging
├── cli.py                  # Click CLI entry point
├── logs/                   # Auto-created on first run
├── .env.example
├── requirements.txt
└── README.md
```

## Setup

### 1. Testnet credentials
1. Visit https://testnet.binancefuture.com and log in via GitHub
2. Generate API Key + Secret from the account dashboard

### 2. Install
```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure
```bash
cp .env.example .env
# Add your testnet API key and secret to .env
```

## Usage

```bash
# Market BUY
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001

# Limit SELL
python cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 70000

# Stop-Limit BUY (bonus)
python cli.py --symbol BTCUSDT --side BUY --order-type STOP --quantity 0.001 --price 68000 --stop-price 67500
```

### Help
```bash
python cli.py --help
```

## Logs
Each run writes a log to `logs/trading_bot_<YYYYMMDD_HHMMSS>.log`.
Full DEBUG detail in file; only WARNING+ printed to console.

## Assumptions
- Targets Binance Futures Testnet only. To use mainnet, change `BASE_URL` in `bot/client.py`.
- Minimum order quantity is symbol-dependent (Binance enforces this server-side).
- All prices in USDT.
- STOP orders use `type=STOP` (Stop-Limit); `stopPrice` is the trigger, `price` is the limit fill price.
