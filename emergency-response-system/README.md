# Emergency Response System

A desktop-based Emergency Response System built with **Python Tkinter** and **MySQL**. It lets users submit emergency reports, view submitted reports, and see a dashboard summary of total, active, and resolved incidents.

## Features

- **Dashboard:** Displays total incidents, active cases, and resolved cases.
- **Incident reporting:** Collects the reporter's name, phone number, location, emergency type, and description.
- **Location assistance:** Attempts to estimate the user's location using IP geolocation and provides a Google Maps link.
- **Translation:** Translates the name, location, emergency type, and description into English before saving.
- **Reports list:** Displays stored reports, newest first.
- **Emergency contacts:** Shows commonly used emergency contact numbers in India.

## Tech stack

- Python 3
- Tkinter / ttk
- MySQL
- `mysql-connector-python`
- `geocoder`
- `deep-translator`
- `python-dotenv`

## Project structure

```text
emergency-response-system/
├── ERS.py
├── README.md
├── requirements.txt
├── schema.sql
├── .env.example
└── .gitignore
```

## Prerequisites

1. Python 3 installed.
2. MySQL Server installed and running.
3. A MySQL account with permission to create/use the project database.
4. Internet access for IP-based location lookup, Google Maps, and translation.

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/emergency-response-system.git
cd emergency-response-system
```

Replace `YOUR-USERNAME` with your GitHub username.

### 2. Create and activate a virtual environment (recommended)

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the database and table

Log in to MySQL and run the SQL in `schema.sql`, for example:

```bash
mysql -u YOUR_MYSQL_USER -p < schema.sql
```

The script creates the `emergency_db` database and `emergency_reports` table.

### 5. Configure database credentials

Copy `.env.example` to a file named `.env`, then edit `.env` with your own local MySQL settings:

```dotenv
DB_HOST=localhost
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=emergency_db
```

**Do not commit `.env` to GitHub.** It is excluded by `.gitignore`. Keep real passwords private and use a dedicated MySQL user rather than an administrator account where possible.

### 6. Run the application

```bash
python ERS.py
```

## Emergency report table

The application expects an `emergency_reports` table with these columns:

| Column | Purpose |
|---|---|
| `id` | Auto-incrementing report ID |
| `name` | Reporter name |
| `phone` | Contact phone number |
| `location` | Reported location |
| `emergency_type` | Type of emergency |
| `description` | Additional details |
| `report_time` | Date and time submitted |
| `resolved` | `0` for active, `1` for resolved |

## Important notes

- The location feature uses IP geolocation, so its result may be approximate; it is not guaranteed to be GPS-accurate.
- The translation feature sends the name, location, emergency type, and description to the Google translation service through `deep-translator`. Avoid entering sensitive personal information unless you have appropriate consent and have reviewed the service's privacy implications.
- The **Resolve Report** button currently displays instructions to contact a support team; it does not update the database's `resolved` field.
- The emergency contact numbers shown in the interface should be independently verified and kept up to date before real-world use.
- This is a project/demo application, not a replacement for official emergency services. In an emergency, contact the appropriate local emergency service directly.

## Contributing

Contributions and suggestions are welcome. For significant changes, open an issue first to discuss what you would like to change.

## License

No license has been selected yet. Add a `LICENSE` file before allowing others to reuse, modify, or distribute this project.
