# Binance Futures Testnet Trading Bot

A command-line Python application that places **Market** and **Limit** orders on the **Binance Futures Testnet (USDT-M)**.

The project demonstrates clean code organization, input validation, logging, and exception handling while interacting with the Binance Futures Testnet API.

---

## Features

- Place **Market Orders**
- Place **Limit Orders**
- Supports both **BUY** and **SELL** orders
- Command-line interface using **Typer**
- Input validation before order placement
- Structured logging of API requests, responses, and errors
- Exception handling for validation errors, API errors, and unexpected failures
- Modular project structure

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── logging_config.py
│   ├── orders.py
│   └── validators.py
│
├── logs/
│   └── trading.log
│
├── cli.py
├── README.md
├── requirements.txt
├── .gitignore
└── .env
```

---

## Prerequisites

- Python 3.10+
- Binance Demo Trading / Futures Testnet Account
- Binance API Key
- Binance Secret Key

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd trading_bot
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file in the project root.

```env
BINANCE_API_KEY=YOUR_API_KEY
BINANCE_SECRET_KEY=YOUR_SECRET_KEY
```

---

## Usage

### Place a Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

### Place a Limit Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

---

## Sample Output

```
===========================================
   Binance Futures Testnet Trading Bot
===========================================

Symbol        : BTCUSDT
Side          : BUY
Order Type    : MARKET
Quantity      : 0.001 BTC

Do you want to place this order? [y/N]: y

Submitting order...

===========================================
             ORDER RESPONSE
===========================================
Order ID      : 18224039207
Status        : NEW
Symbol        : BTCUSDT
Side          : BUY
Order Type    : MARKET
Quantity      : 0.0010
Executed Qty  : 0.0000
Price         : 0.00
===========================================

✅ Order placed successfully!
```

---

## Logging

All API requests, responses, and errors are recorded in:

```
logs/trading.log
```

The log file contains:

- Order request details
- Order response details
- Binance API errors
- Unexpected exceptions

---

## Assumptions

- The application is intended for **Binance Futures Testnet / Demo Trading** only.
- API credentials are stored securely using a `.env` file.
- LIMIT orders require a price.
- MARKET orders execute at the best available market price.

---

## Technologies Used

- Python 3
- python-binance
- Typer
- python-dotenv
- Logging

---

## Author

Niharika V
