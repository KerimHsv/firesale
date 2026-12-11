# 🔥 FireSale — Online Auction & Bidding Platform

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.0%2B-092E20?logo=django&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16%2B-4169E1?logo=postgresql&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-lightgrey.svg)

**FireSale** is a full-stack online auction and bidding platform built with **Django** and **PostgreSQL**. It provides a secure, transparent, and automated marketplace for real-time bidding, instant buyouts, wallet-backed deposits, and end-to-end delivery tracking.

---

## ✨ Key Features

- **Real-Time Auction Engine** — Timed auctions with minimum bid increments, automatic anti-sniping extensions, and instant **Buy Now** options.
- **Wallet & Deposit System** — Built-in user deposit balance, commission calculation, and checkout workflow.
- **Database-Level Integrity (PostgreSQL)** — Custom `auction_core` schema in 3NF with PL/pgSQL triggers (`trg_validate_and_place_bid`, `trg_prevent_end_time_change`) and analytical views (`v_active_auctions`, `v_auction_winners`, `v_user_bidding_summary`).
- **Social & Engagement Tools** — Watchlist, live listing presence, direct messaging between buyers and sellers, comments, seller follows, and real-time notifications (`WON`, `LOST`, `OUTBID`, `NEW_BID`).
- **Trust & Moderation** — Expert verification badges, user reputation scores, identity verification, and reporting tools.
- **Multi-Language Support (i18n)** — Built-in localization and language switching.
- **Production Ready** — Configured with `gunicorn` and `whitenoise` for static asset serving.

---

## 🏗️ Database Architecture

```mermaid
erDiagram
    USERS ||--o{ PRODUCT : "1:N sells"
    CATEGORY ||--o{ PRODUCT : "1:N classifies"
    PRODUCT ||--o{ PRODUCT_IMAGE : "1:N has"
    USERS ||--o{ BID : "1:N places"
    PRODUCT ||--o{ BID : "1:N receives"
    PRODUCT ||--o| AUCTION_RESULT : "1:1 ends in"
    BID ||--o| AUCTION_RESULT : "1:1 wins"
    USERS ||--o{ NOTIFICATION : "1:N receives"
    PRODUCT ||--o{ NOTIFICATION : "1:N concerns"
```

---

## 🛠️ Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend** | Python, Django 5+, Gunicorn, WhiteNoise |
| **Database** | PostgreSQL (`psycopg2-binary`), PL/pgSQL Triggers & Views |
| **Frontend** | Django Templates, CSS3, Vanilla JS (i18n) |
| **Media & Docs** | Pillow, ReportLab, python-docx |

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/KerimHsv/firesale.git
cd firesale
```

### 2. Create a virtual environment & install dependencies
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure environment variables
Copy `.env.example` to `.env` and fill in your database credentials and `SECRET_KEY`:
```bash
cp .env.example .env
```

### 4. Set up the database
```bash
python manage.py migrate
```
*(Optional)* To load the standalone PostgreSQL schema and seed data:
```sql
CREATE DATABASE online_auction_db;
\c online_auction_db;
\i schema.sql
\i insert.sql
```

### 5. Run the development server
```bash
python manage.py runserver
```
Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

---

## 📁 Project Structure

```text
firesale/
├── auctions/          # Core Django app (models, views, forms, templates, static, i18n)
├── commerce/          # Django project settings, URLs, WSGI/ASGI
├── capstone_m3/       # SQL schema, seed data & architecture documentation
├── schema.sql         # PostgreSQL DDL (tables, constraints, triggers, views)
├── insert.sql         # Sample seed data
├── build.sh           # Deployment build script
├── requirements.txt   # Python dependencies
└── manage.py
```

---

## 👥 Authors

- **Kerim Hasanov** ([@KerimHsv](https://github.com/KerimHsv))
- **Ali Aliyev** ([@Ali772-dev](https://github.com/Ali772-dev))

---

## 📄 License

This project is licensed under the MIT License.
