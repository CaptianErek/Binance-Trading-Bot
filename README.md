# Binance Futures Testnet Trading Bot

A command-line trading bot that places **MARKET** and **LIMIT** orders on the **Binance Futures Testnet** using the `python-binance` library. All orders and errors are logged to a structured log file.

---

## Project Structure

```
binance_trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py           # BinanceFuturesClient — wraps python-binance
│   ├── orders.py           # place_future_order — builds and sends order params
│   ├── validators.py       # Input validation for symbol, side, price, etc.
│   └── logging_config.py   # Sets up file + console logging via root logger
│
├── cli.py                  # Entry point — parses args, validates, places order
├── requirements.txt
└── README.md
```

> A `logs/bot.log` file is created automatically on the first run.

---

## Setup

### 1. Prerequisites

- Python 3.10+
- A [Binance Futures Testnet](https://testnet.binancefuture.com) account
  - Sign in → **API Management** → Generate an API Key & Secret

### 2. Clone the Repository

```bash
git clone https://github.com/your-username/binance_trading_bot.git
cd binance_trading_bot
```

### 3. Create and Activate a Virtual Environment (recommended)

```bash
python -m venv venv
source venv/bin/activate       # Linux / macOS
venv\Scripts\activate          # Windows
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Create the `.env` File

Create a file named `.env` in the project root with your **Testnet** API credentials:

```env
API_KEY=your_testnet_api_key_here
SECRET_KEY=your_testnet_secret_key_here
```

---

## How to Run

```bash
python cli.py --symbol <SYMBOL> --quantity <QTY> --side <SIDE> --order_type <TYPE> [--price <PRICE>]
```

### Arguments

| Argument | Required | Accepted Values | Description |
|---|---|---|---|
| `--symbol` | ✅ | e.g. `BTCUSDT`, `ETHUSDT` | Futures trading pair (must end with `USDT`) |
| `--quantity` | ✅ | e.g. `0.002`, `1.0` | Quantity of the asset to trade |
| `--side` | ✅ | `BUY` or `SELL` | Direction of the trade |
| `--order_type` | ✅ | `MARKET` or `LIMIT` | Order execution type |
| `--price` | ⚠️ LIMIT only | e.g. `60000` | Limit price — required for LIMIT, ignored for MARKET |

---

## Examples

### MARKET Order — Buy

Executes immediately at the best available market price.

```bash
python cli.py --symbol BTCUSDT --quantity 1.0 --side BUY --order_type MARKET
```

**Expected output:**
```
=== Order Requested ===
Symbol: BTCUSDT
Quantity: 1.0
Side: BUY
Order Type: MARKET

=== Order Response ===
Order ID : 12495364494
Status : NEW
Executed Quantity : 0.000
Average Price : 0.00

=== Order Placed ===
```

---

### LIMIT Order — Buy

Places an open order that only fills when the price reaches your specified level.

```bash
python cli.py --symbol BTCUSDT --quantity 1.0 --side BUY --order_type LIMIT --price 60000
```

**Expected output:**
```
=== Order Requested ===
Symbol: BTCUSDT
Quantity: 1.0
Side: BUY
Order Type: LIMIT
Price: 60000.0

=== Order Response ===
Order ID : 12495394966
Status : NEW
Executed Quantity : 0.000
Average Price : 0.00

=== Order Placed ===
```

> LIMIT orders use **GTC** (Good Till Cancelled) time-in-force by default.

---

### SELL Examples

```bash
# Market sell
python cli.py --symbol BTCUSDT --quantity 1.0 --side SELL --order_type MARKET

# Limit sell
python cli.py --symbol BTCUSDT --quantity 1.0 --side SELL --order_type LIMIT --price 65000
```

---

## Logs

All activity is written to `logs/bot.log` (created automatically on first run). Each line follows this format:

```
<timestamp> | <module> | <level> | <message>
```

**Example:**
```
2026-02-23 15:06:06 | bot.client | INFO | Binance futures client initialized | Futures URL: https://testnet.binancefuture.com/fapi
2026-02-23 15:06:06 | bot.client | INFO | Sending Orders : {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 1.0}
2026-02-23 15:06:07 | bot.client | INFO | Order Response : {'orderId': 12495364494, 'status': 'NEW', ...}
```

To watch logs in real time:
```bash
tail -f logs/bot.log
```

---

## Assumptions

1. **Testnet only** — The bot is hardwired to `https://testnet.binancefuture.com/fapi`. It is **not** intended for live trading without modification.

2. **Credentials must be Binance Futures Testnet keys** — Regular Binance API keys will not work. Keys must be generated at [testnet.binancefuture.com](https://testnet.binancefuture.com).

3. **Minimum order notional of $100** — Binance Futures Testnet enforces a minimum order value of $100 (quantity × market price). For BTCUSDT near $95,000, use at least `0.002` BTC.

4. **LIMIT price must be within market range** — The testnet rejects LIMIT prices that are too far from the current market price (typically within ±20%). Prices significantly above or below the market will be rejected with an API error.

5. **Symbols must end with `USDT`** — The validator enforces this. Only USDT-margined perpetual futures are supported (e.g., `BTCUSDT`, `ETHUSDT`).

6. **LIMIT orders are GTC by default** — All LIMIT orders use `timeInForce=GTC` (Good Till Cancelled). Other time-in-force values are not supported via the CLI currently.

7. **`.env` file must be in the project root** — The bot loads credentials from `.env` relative to `cli.py`. The `.env` file must sit alongside `cli.py`.
