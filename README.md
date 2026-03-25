# MoveMate

**A full-stack apartment move management web app built with Flask and MySQL.**

MoveMate lets users plan and track their entire moving process: from creating a move with source and destination addresses, to organizing rooms, packing boxes, cataloguing items, and linking service providers.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1-000000?style=flat&logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1?style=flat&logo=mysql&logoColor=white)

## Features

- **Authentication:** Register and log in with username/password sessions
- **Move Management:** Create moves with source/destination addresses, dates, estimated cost, and status tracking (Planned → In Progress → Completed)
- **Room & Box Hierarchy:** Organize each move into rooms, then pack items into labeled boxes with weight and fragile flags
- **Item Catalogue:** Track item names, categories, values, and quantities per box
- **Service Providers:** Browse available providers (movers, storage, cleaning) by service type and rating, then link them to a move
- **Profile Management:** Update contact info and home address

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.11, Flask 3.1 |
| Database | MySQL 8.0 (stored procedures for all DB operations) |
| ORM / DB Access | PyMySQL + custom DAO layer |
| Frontend | Jinja2 templates, vanilla CSS |
| Config | python-dotenv |

## Project Structure

```
movemate/
├── app/
│   ├── app.py                  # Flask app entry point
│   ├── config.py               # DB config loaded from .env
│   ├── db.py                   # PyMySQL connection + stored procedure caller
│   ├── routes/                 # Flask blueprints (one per resource)
│   │   ├── auth_routes.py
│   │   ├── customer_routes.py
│   │   ├── move_routes.py
│   │   ├── room_routes.py
│   │   ├── box_routes.py
│   │   ├── item_routes.py
│   │   └── provider_routes.py
│   ├── dao/                    # Data Access Objects (call stored procedures)
│   │   ├── address_dao.py
│   │   ├── customer_dao.py
│   │   ├── move_dao.py
│   │   ├── room_dao.py
│   │   ├── box_dao.py
│   │   ├── item_dao.py
│   │   ├── login_dao.py
│   │   └── service_provider_dao.py
│   ├── templates/              # Jinja2 HTML templates
│   └── static/
│       └── style.css
├── movemate_db_dump.sql        # Full schema + demo data
├── requirements.txt
├── .env.example
└── README.md
```

## Local Setup

### Prerequisites
- Python 3.11+
- MySQL 8.0 running locally

### 1. Clone and install dependencies

```bash
git clone https://github.com/rohan7503/movemate.git
cd movemate

python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` with your local values:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=movemate_db
FLASK_SECRET_KEY=replace-with-a-long-random-string
```

### 3. Import the database

```bash
mysql -u root -p < movemate_db_dump.sql
```

This creates the `movemate_db` database, all tables, stored procedures, and loads demo data so the app works immediately after setup.

### 4. Run the app

```bash
python app/app.py
```

Visit `http://127.0.0.1:5000` in your browser.

## Database Design

All database interactions go through **MySQL stored procedures** — there are no raw SQL strings in the application code. The DAO layer calls procedures like `create_move`, `get_moves_by_customer`, `create_or_get_address`, etc.

Key tables: `customer`, `address`, `move`, `room`, `box`, `item`, `service_provider`, `move_service_provider`

The full schema (DDL + procedures + demo data) is in [`movemate_db_dump.sql`](movemate_db_dump.sql).

## Screenshots

**Landing page**
![Landing page](screenshots/landing.png)

**My Moves — with status badges**
![My Moves](screenshots/moves.png)

**Rooms and Boxes**
![Rooms](screenshots/rooms.png)
![Boxes](screenshots/boxes.png)

## License

MIT
