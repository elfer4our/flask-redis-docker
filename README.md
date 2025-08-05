# Flask Redis Cache App 🚀

A simple web app built with **Flask**, **Redis**, and **Docker**. This app demonstrates caching data using Redis with options to set, get, and clear cache through a user interface.

---

## 🧰 Tech Stack

- **Flask** — Python web framework
- **Redis** — In-memory cache for fast data access
- **Docker** — Containerization
- **Docker Compose** — Multi-container orchestration
- **GitHub Actions** — CI/CD automation

---

## 📦 Project Structure

```bash
flask-redis-app/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── cache.py
│   └── templates/
│       └── index.html
│
├── .github/
│   └── workflows/
│       └── ci.yml        # GitHub Actions CI
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
