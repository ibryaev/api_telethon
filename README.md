# API Telethon

Lightweight REST API written in FastAPI for receiving data about Telegram users via Telethon.

## Features

* Receive full or partial data about user providing their username or ID.
* Integrations with telethon and aiogram, that returns their types models.
* Cache.
* Async/await.
* Ability to proxy traffic using SOCKS5.
* PEP484 (mypy).

## Requirements

* Python 3.14. Not tested on other versions.
* Linux. Not tested on other OSs.
* Telegram account.

## Download

1. Create Telegram app:

    * Go into https://my.telegram.org.
    * Login.
    * Go into "Development tools".
    * Create app and copy `app_id`, `api_hash`.

2. Initialize, download requirements, configure:

Before start configuring it is recommended to read [config file](src/config.py).

```
git clone https://github.com/ibryaev/api_telethon; cd api_telethon
python3 -m venv .venv; source .venv/bin/activate
pip install -r requirements.txt
nano example.env; mv example.env .env
```

3. Done, you can run app: `python3 src/main.py`.
