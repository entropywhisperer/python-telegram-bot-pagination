# python-telegram-bot-pagination

A minimal, production-oriented example showing **how to implement pagination in a Telegram bot** using **python-telegram-bot v22+**, **FastAPI**, and **webhooks**.

This project demonstrates:

* Inline keyboard pagination
* Configurable page size and button layout
* FastAPI-based webhook integration (no long polling)
* Clean, extensible structure suitable for real projects

---

## ✨ Features

* ✅ Pagination with **Next / Previous** buttons
* ✅ Configurable **items per page**
* ✅ Configurable **buttons per row**
* ✅ Stateless webhook-based Telegram bot
* ✅ Async-first (FastAPI + PTB 22+)
* ✅ Ready for production deployment

---

## 🧱 Tech Stack

* **Python** >= 3.12
* **FastAPI** – HTTP server for Telegram webhooks
* **python-telegram-bot** 22.5 – Telegram Bot API
* **Uvicorn** – ASGI server
* **Pydantic v2** – configuration & validation

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/python-telegram-bot-pagination.git

cd python-telegram-bot-pagination
```

Create a virtual environment and install dependencies:

```bash
python -m venv .venv

source .venv/bin/activate

pip install .
```

---

## 🔐 Required Environment Variables

The application **will not start** unless all required environment variables are provided.

| Variable               | Description                                             |
| ---------------------- | ------------------------------------------------------- |
| `BOT_TOKEN`            | Telegram bot token from @BotFather                      |
| `WEBHOOK_URL`          | Public HTTPS URL Telegram will call (must be reachable) |
| `PAGINATION_PAGE_SIZE` | Number of items shown per page                          |
| `BUTTONS_PER_ROW`      | How many inline buttons per row                         |

Example:

```bash
export BOT_TOKEN=123456:ABCDEF
export WEBHOOK_URL=https://your-domain.com/webhook
export PAGINATION_PAGE_SIZE=8
export BUTTONS_PER_ROW=2
```

---

## 🚀 Running the App

Start the FastAPI server:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

Once running:

* The bot **automatically sets the webhook** to `WEBHOOK_URL`
* Telegram will send updates to FastAPI
* Pagination logic is handled via inline keyboard callbacks

---

## 🧭 Pagination Flow (High Level)

1. User triggers a command (e.g. `/start`)
2. Bot sends first page of items
3. Inline keyboard includes:

   * Item buttons
   * `⬅️ Prev` / `Next ➡️` buttons (when applicable)
4. Callback query handler:

   * Detects pagination
   * Re-renders the same message with updated page

No message spam. No duplicated handlers.

---

## ⚠️ Notes

* Webhooks **require HTTPS** (use ngrok or a real domain in development)
* This example focuses on pagination logic, not persistence
* Easily extendable with Redis / DB

---

## License

Licensed under the **MIT License**. See the [`LICENSE`](LICENSE) file for details.



