# Gheymat? | قیمت؟

A simple bot for the Iranian messaging platform Bale.ir that keeps track of currency and commodity prices in real-time.

Currently, the bot can show:
- USD/USDT price in Toman
- Bitcoin price
- Global gold price (PAXG)

Built with Python using `pyrobale` and the Nobitex API.

---

## Features

- Simple and lightweight
- Real-time price fetching
- Persian command support
- Easy to run and modify
- Uses `.env` for token security

---

## Commands

| Command | Description |
|---------|-------------|
| `/start` | Start the bot |
| `/help` | Show help message |
| `قیمت` | Show current prices |
| `نرخ` | Show current prices |
| `چند` | Show current prices |
| `چنده` | Show current prices |
| `نرخ ارز` | Show current prices |

---

## Technologies Used

- Python
- pyrobale
- requests
- python-dotenv
- Nobitex API (Which is publicly available.)

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Sambn16/pricechandbot.git
cd pricechandbot
```

### 2. Install dependencies manually

```bash
pip install requests python-dotenv pyrobale
```

### 3. Create a `.env` file

```env
TOKEN=YOUR_BALE_BOT_TOKEN_HERE
```

### 4. Run the bot

```bash
python main.py
```

---

## API

This project uses the Nobitex public API:

https://apiv2.nobitex.ir/

---

## Example Output

```text
نرخ‌ها در این لحظه (12:30:45)

قیمت دلار (USDT): 175,000 تومان
قیمت طلای جهانی (PAXG): 4,600 دلار
قیمت بیت‌کوین: 77,000 دلار
```

---

## Notes

- This is a small personal project.
- Prices are fetched in real-time from Nobitex.
- The bot is still under development and more features may be added later, specially since the internet blackout in Iran made this project and it'll probably get bigger and be available for other platforms.

---

## License

MIT License
