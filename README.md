# Binance Futures Testnet Trading Bot

A simplified Python-based trading bot that places **MARKET** and **LIMIT** orders on the **Binance Futures Testnet (USDT-M)** using the Binance Futures REST API.

This project was developed as part of the **Python Developer Application Task** for **Primetrade.ai**.

---

# Features

- Place **MARKET** orders
- Place **LIMIT** orders
- Supports both **BUY** and **SELL**
- Command Line Interface (CLI)
- Input validation
- Modular project architecture
- REST API integration
- HMAC SHA256 request signing
- Logging of requests, responses, and errors
- Exception handling for invalid inputs, API errors, and network failures

---

# Project Structure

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
│   ├── market_order.log
│   └── limit_order.log
│
├── cli.py
├── README.md
├── requirements.txt
├── .env.example
└── .gitignore
```

---

# Requirements

- Python 3.10+
- requests
- python-dotenv

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Configuration

Create a `.env` file using the provided `.env.example`.

Example:

```env
BINANCE_TESTNET_API_KEY=YOUR_API_KEY
BINANCE_TESTNET_API_SECRET=YOUR_SECRET_KEY
BINANCE_TESTNET_BASE_URL=https://demo-fapi.binance.com
```

---

# Running the Application

## MARKET Order

```bash
python cli.py \
--symbol BTCUSDT \
--side BUY \
--type MARKET \
--quantity 0.001
```

---

## LIMIT Order

```bash
python cli.py \
--symbol BTCUSDT \
--side SELL \
--type LIMIT \
--quantity 0.001 \
--price 65000
```

---

# Example CLI Output

```
=======================================================
 BINANCE FUTURES TESTNET TRADING BOT
=======================================================

Order Request
----------------------------
Symbol      : BTCUSDT
Side        : BUY
Type        : MARKET
Quantity    : 0.001

Order Response
----------------------------
Order ID      : 123456789
Status        : NEW
Executed Qty  : 0.000
Average Price : 0.0

Order placed successfully.
```

---

# Logging

The application logs:

- Order requests
- Order parameters
- API responses
- HTTP status codes
- Validation messages
- Errors and exceptions

Logs are stored in the **logs/** directory.

Example log files included:

```
logs/
├── market_order.log
└── limit_order.log
```

---

# Error Handling

The application handles:

- Invalid symbols
- Invalid order side
- Invalid order type
- Invalid quantity
- Missing limit price
- API authentication errors
- HTTP request failures
- Network exceptions
- Unexpected runtime exceptions

---

# Testing

The application was tested using:

- Custom Binance Futures REST API implementation
- Official Binance Futures Connector SDK

Public Binance Futures endpoints (such as `/fapi/v1/time`) responded successfully.

Authenticated endpoints consistently returned:

```
HTTP Status : 401

Error Code : -2015

Message :

Invalid API-key, IP, or permissions for action
```

The same response was reproduced using both the custom REST implementation and Binance's official SDK with newly generated Demo Trading API credentials.

The project correctly implements:

- REST request signing
- Authentication flow
- Input validation
- Logging
- Error handling
- CLI interface

---

# Assumptions

- Binance Demo Trading credentials are used.
- Binance Futures Demo endpoint:

```
https://demo-fapi.binance.com
```

- MARKET and LIMIT orders are supported.
- BUY and SELL operations are supported.

---

# Technologies Used

- Python 3
- Requests
- python-dotenv
- HMAC SHA256
- REST API
- argparse
- logging

---

# Author

**Vigneshwar**

Python Developer Application Task

Primetrade.ai

---

# License

This project was created solely for the Primetrade.ai Python Developer Application Task.