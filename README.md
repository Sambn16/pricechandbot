# Gheymat? | قیمت؟

A simple bot originally for the Iranian messaging platform Bale.ir during the internet blackout in Iran and now for Telegram that keeps track of currency and commodity prices in real-time.

Currently, the bot can show:
- USD/USDT price in Toman
- Bitcoin price in USDT and Toman
- Global gold price (XAU)

Built with Python using `pyrobale`, `python-telegram-bot` (v20+ async), and data fetched from Nobitex, goldprice.dev, and CoinGecko APIs.

---

## Features

- **Real-time price fetching:** Always up-to-date market rates[cite: 1].
- **Resilient API Handling:** Built-in fallback mechanisms if external APIs experience timeouts or restrictions.
- **Persian Command Support:** Uses Regex to flexibly detect natural inputs like `قیمت`, `چند`, `نرخ` even with varying punctuation (e.g., `قیمت؟`).
- **Async Database Integration:** Utilizes SQLAlchemy 2.0 and `aiosqlite` to efficiently register users and handle data without blocking concurrent requests.
- **Clean Markdown Output:** Neatly formatted responses for Telegram featuring monospace figures, emojis, and native blockquotes.
- **Secure Configuration:** Uses `.env` for token and API key security[cite: 1].

---

## Commands

| Command | Description |
|---------|-------------|
| `/start` | Start the bot and initialize database registration[cite: 1] |
| `/help` | Show help message[cite: 1] |
| `/price` , `/chand` , `/gheymat` | Fetch and show current prices |
| `قیمت` , `قیمت؟` , `قیمت ؟` | Regex-based detection for Persian keywords |
| `نرخ` , `چند` , `چنده` , `ارز` | Regex-based detection for Persian keywords[cite: 1] |

---

## Technologies Used

- Python[cite: 1]
- python-telegram-bot (v20+ Async)[cite: 1]
- SQLAlchemy & aiosqlite (Async Database)
- Khayyam (Persian Datetime)[cite: 1]
- pyrobale[cite: 1]
- requests[cite: 1]
- python-dotenv[cite: 1]
- Nobitex API (Publicly available)[cite: 1]
- Coingecko API[cite: 1]
- goldprice.dev API[cite: 1]

---

## Installation

### 1. Clone the repository

```bash
git clone [https://github.com/samousav/pricechandbot.git](https://github.com/samousav/pricechandbot.git)
cd pricechandbot
