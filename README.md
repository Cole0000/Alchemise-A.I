# AlcheMise AI

Pantry tracking, spoilage alerts, ratio scaling, and hands-free prep built for real kitchen use.

## Introduction
Most cooking apps bury you in ads and assume you want to make another grocery run. **AlcheMise AI** is built around how a real kitchen actually works (*mise en place*). Whether you're cooking at home or running prep, forgotten ingredients and sloppy recipe math waste both time and money. AlcheMise AI keeps an exact count of what's in your pantry, tracks what's about to go bad, scales recipe ratios cleanly, and uses AI to suggest pairings and meals around the ingredients you already have on hand.

## Alpha Features
By the end of the Alpha milestone, AlcheMise AI will include:
* **Pantry Inventory API (Full CRUD):** Add, view, update, and remove ingredients with exact ounce tracking (`Numeric(10, 2)`), categories, and expiration timestamps.
* **AI Ingredient Pairing & Spoilage-First Suggestions *(Core AI Feature)*:** A Python/Scikit-Learn engine that looks at what's currently in your pantry, prioritizes items closest to their expiration date, and recommends flavor pairings, substitutions, and meal ideas to cut down on food waste.
* **Ratio-Based Culinary Math:** Deterministic scaling logic that adjusts ingredient weights cleanly across batch sizes without floating-point rounding drift.
* **Hands-Free Kitchen Frontend:** A React interface wired into the FastAPI backend for managing inventory, spotting spoilage alerts fast, and stepping through active prep.

## Technologies
* **Backend:** FastAPI (Python 3.12), Uvicorn, Pydantic v2
* **Database & ORM:** PostgreSQL 16 (`postgres:16-alpine`), SQLAlchemy 2.x, `psycopg2-binary`
* **AI / Machine Learning (Alpha Integration):** Python, Scikit-Learn
* **Frontend (Alpha Integration):** React
* **Containers & DevOps:** Docker, Docker Compose
* **API Docs & Testing:** OpenAPI / Swagger UI

## Ethics, Privacy & Security
* **User Data & Privacy:** The app only tracks kitchen data—ingredient names, weights, categories, expiration dates, and optional dietary preferences. It does not collect payment info, location data, or sensitive personal records. All database calls run through SQLAlchemy's parameterized ORM queries to guard against SQL injection.
* **Protecting Credentials:** Database credentials, API keys, and environment settings live in local `.env` files that stay out of Git via `.gitignore`. Any live production deployment must swap out local dev defaults for strong, unique credentials over HTTPS/TLS.
* **AI & Food Safety Risks:** Machine learning models can get things wrong—suggesting a bad substitution, missing an allergen, or misjudging how long something stays fresh. AlcheMise AI handles that in two ways:
  1. **No AI Guessing on Kitchen Math:** Weights, conversions, and recipe scaling stay in deterministic backend code backed by PostgreSQL `Numeric(10, 2)` precision—never left to an AI model.
  2. **Clear Food Safety & Allergen Disclaimers:** Any AI-generated meal idea or substitution flags users to check their own allergens and inspect perishable food before cooking or serving.

## Installation
Right now, this application runs locally through Docker so you don't have to install Python or PostgreSQL by hand.

1. Install [Docker Desktop](https://www.docker.com/products/docker-desktop/) and make sure it's running.
2. Clone this repository and open the project folder:
   ```bash
   git clone <repository-url>
   cd <project-folder>
   ```
3. Start the app:
   ```bash
   docker compose up --build -d
   ```
4. Open `http://localhost:8000/docs` in your browser to use the live API through Swagger UI.
5. When you're done, stop the containers without losing your saved pantry data:
   ```bash
   docker compose down
   ```

## Development Setup
To get a local dev environment up and running from the repo:

### Prerequisites
* [Git](https://git-scm.com/)
* [Docker Desktop](https://www.docker.com/products/docker-desktop/) (with Docker Compose v2)
* [VS Code](https://code.visualstudio.com/) (or your preferred editor)

### Initial Build
1. Clone this repository, open the project folder, and switch to the `development` branch:
   ```bash
   git clone <repository-url>
   cd <project-folder>
   git checkout development
   ```
2. Build and boot the FastAPI (`alchemise_api`) and PostgreSQL (`alchemise_db`) containers:
   ```bash
   docker compose up --build -d
   ```
   *`backend/` is bind-mounted into `/app` with Uvicorn hot-reload turned on, so code edits show up right away.*
3. Confirm the build is up:
   * Visit `http://localhost:8000/health` — you should see `"status": "ok"` and `"database": "connected"`.
   * Visit `http://localhost:8000/docs` to test endpoints in Swagger UI.

## API Quick Reference (Sprint 1)
| Method | Endpoint | What It Does |
| :--- | :--- | :--- |
| `GET` | `/health` | Checks API uptime and Postgres connection |
| `POST` | `/pantry` | Validates and adds a pantry item (`201 Created`) |
| `GET` | `/pantry` | Lists all pantry items ordered by ID |
| `GET` | `/pantry/{item_id}` | Pulls a single pantry item by ID |
| `PATCH` | `/pantry/{item_id}` | Updates specific fields (like `quantity_oz`) |
| `DELETE` | `/pantry/{item_id}` | Deletes a pantry item (`204 No Content`) |

## License
**All Rights Reserved** — Copyright © 2026 Jesse Shelton.  
This repository is publicly viewable for academic evaluation and portfolio review only. No part of this codebase may be copied, modified, distributed, or used for commercial purposes without explicit written permission from the author.

## Contributors
* **Jesse Shelton** — Solo Developer & Maintainer

## Project Status
**Alpha (In Active Development)** — Sprint 1 backend is done (Docker Compose setup, PostgreSQL 16 schema, and full Pantry CRUD API). Next up are the Scikit-Learn pairing/spoilage engine and the React frontend.