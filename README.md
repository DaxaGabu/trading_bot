# Binance Futures Testnet Trading Bot

## Project Overview

This project is a simple Python Trading Bot for Binance Futures Testnet (USDT-M).

It supports:

- Market Orders
- Limit Orders
- BUY Orders
- SELL Orders
- Input Validation
- Logging
- Error Handling
- Command Line Interface (CLI)

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── __init__.py
│
├── logs/
│
├── cli.py
├── .env
├── README.md
└── requirements.txt
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Go to project folder

```bash
cd trading_bot
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

## API Configuration

Create a `.env` file.

```
BINANCE_API_KEY=YOUR_API_KEY
BINANCE_API_SECRET=YOUR_SECRET_KEY
```

---

## How to Run

### Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```

---

## Features

- Binance Futures Testnet
- BUY & SELL Orders
- Market & Limit Orders
- Logging
- Exception Handling
- Input Validation
- CLI Support

---

## Assumptions

- User already has Binance Futures Testnet API Keys.
- Internet connection is available.
- Python 3.10 or later is installed.
