# SecureTrack

A lightweight cybersecurity incident tracking platform for SOC analysts, built with Flask and designed for a 3-tier AWS deployment.

---

## Architecture

```
┌─────────────────────────────────────┐
│      Application Load Balancer      │
└────────────────┬────────────────────┘
                 │
┌────────────────▼────────────────────┐
│         EC2 Instances               │
│   Flask + Gunicorn (App Tier)       │
└────────────────┬────────────────────┘
                 │
┌────────────────▼────────────────────┐
│      Amazon RDS PostgreSQL          │
│         (Data Tier)                 │
└─────────────────────────────────────┘
```

**Local development** uses SQLite. Switch to PostgreSQL by setting `DATABASE_URL`.

---

## Project Structure

```
project/
├── app.py            # Application factory, routes
├── models.py         # SQLAlchemy models
├── database.py       # db instance (avoids circular imports)
├── config.py         # Environment-based configuration
├── requirements.txt
├── README.md
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── create.html
│   ├── detail.html
│   └── edit.html
└── static/
    └── css/
        └── style.css
```

---

## Local Development Setup

### 1. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment (optional)

Create a `.env` file or export variables:

```bash
export FLASK_ENV=development
export SECRET_KEY=your-secret-key-here
# Leave DATABASE_URL unset to use SQLite automatically
```

### 4. Run the application

```bash
python app.py
```

The app will be available at `http://localhost:5000`.

The SQLite database file (`securetrack.db`) is created automatically on first run.

---

## Environment Variables

| Variable       | Default                  | Description                          |
|----------------|--------------------------|--------------------------------------|
| `DATABASE_URL` | SQLite (local file)      | Full database connection string      |
| `SECRET_KEY`   | `dev-secret-key-...`     | Flask session secret (change in prod)|
| `FLASK_ENV`    | `development`            | `development` or `production`        |
| `PORT`         | `5000`                   | Port to listen on                    |

---

## Switching to PostgreSQL (AWS RDS)

Set `DATABASE_URL` to your RDS connection string — no code changes needed:

```bash
export DATABASE_URL="postgresql://username:password@your-rds-endpoint:5432/securetrack"
```

`psycopg2-binary` is already included in `requirements.txt`.

---

## AWS Deployment Notes

### EC2 (App Server)

```bash
# Install dependencies
pip install -r requirements.txt

# Set production environment variables
export FLASK_ENV=production
export SECRET_KEY=<strong-random-key>
export DATABASE_URL=postgresql://...

# Run with Gunicorn (production WSGI server)
gunicorn --workers 4 --bind 0.0.0.0:8000 "app:app"
```

### RDS PostgreSQL

- Engine: PostgreSQL 15+
- Create a database named `securetrack`
- Ensure the EC2 security group can reach the RDS security group on port 5432
- SQLAlchemy will create tables automatically on first startup

### Application Load Balancer

- Target group: EC2 instances on port 8000
- Health check path: `/`
- Listener: HTTP (80) → HTTPS (443) with ACM certificate

---

## Incident Fields

| Field       | Type    | Values                                           |
|-------------|---------|--------------------------------------------------|
| title       | string  | Free text                                        |
| description | text    | Free text                                        |
| severity    | string  | Low, Medium, High, Critical                      |
| status      | string  | Open, Investigating, Resolved, Closed            |
| source      | string  | Manual, GuardDuty, Security Hub, CloudWatch, WAF, Other |
| created_at  | datetime| Auto-generated (UTC)                             |
