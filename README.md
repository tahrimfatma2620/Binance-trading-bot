# Binance Futures Trading Bot

A Python CLI trading bot for placing orders on Binance Futures Demo environment (USDT-M).
Built with clean architecture, structured logging, and robust error handling.

## Features
- Place MARKET and LIMIT orders
- Support for BUY and SELL sides
- Input validation with helpful error messages
- Structured logging to file
- Clean colored CLI output using Rich

## Project Structure

```
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance REST API wrapper + HMAC signing
│   ├── orders.py          # Order placement logic
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Logging setup
├── logs/
│   └── trading_bot.log    # API request/response logs
├── cli.py                 # CLI entry point
├── .env.example           # Environment variable template
├── requirements.txt
└── README.md
```

## Setup

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/binance-trading-bot.git
cd binance-trading-bot
```

### 2. Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
Create a `.env` file in the root directory:
```
BINANCE_API_KEY=your_api_key_here
BINANCE_SECRET_KEY=your_secret_key_here
BINANCE_BASE_URL=https://demo-fapi.binance.com
```

> Get your API credentials from: https://demo.binance.com/en/my/settings/api-management

## Usage

### Market Order
```bash
python -m cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Limit Order
```bash
python -m cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 80000
```

### Help
```bash
python -m cli --help
```

## Example Output

```
┌──────────────────────────────┐
│    📋 Order Request Summary   │
│  Symbol: BTCUSDT             │
│  Side: BUY                   │
│  Type: MARKET                │
│  Quantity: 0.01              │
└──────────────────────────────┘

         Order Response
┌─────────────┬─────────────┐
│ Field       │ Value       │
├─────────────┼─────────────┤
│ orderId     │ 13096255338 │
│ symbol      │ BTCUSDT     │
│ status      │ NEW         │
│ side        │ BUY         │
│ type        │ MARKET      │
│ origQty     │ 0.0100      │
│ executedQty │ 0.0000      │
│ avgPrice    │ 0.00        │
└─────────────┴─────────────┘

✅ Order placed successfully!
```

## Assumptions
- Uses Binance Demo Trading environment — no real funds involved
- LIMIT sell price must be above current market price
- LIMIT buy price must be below current market price
- GTC (Good Till Cancelled) used for all LIMIT orders
- All logs saved to logs/trading_bot.log

## Requirements
- Python 3.x
- Binance Demo Trading account
- See requirements.txt for all dependencies
