# Binance Futures Testnet Trading Bot

## Features

- Place Market Orders
- Place Limit Orders
- Supports BUY and SELL
- CLI based input
- Input validation
- Logging
- Error handling

## Installation

```bash
git clone <repository-url>
cd trading_bot

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file:

```env
BINANCE_API_KEY=your_api_key
BINANCE_SECRET_KEY=your_secret_key
```

## Example Commands

### Market Buy

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Market Sell

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

### Limit Buy

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 100000
```

### Limit Sell

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 150000
```

## Assumptions

- Only USDT-M Futures are supported.
- Only MARKET and LIMIT order types are implemented.
- Binance Futures Testnet is used.