---
title: PhishDetect
emoji: 🛡️
colorFrom: blue
colorTo: red
sdk: docker
pinned: false
---

# PhishDetect — Phishing Email Detection Web Application

A Flask web application that uses a fine-tuned BERT model to classify email content as Phishing or Legitimate. Built as part of TMF4935 Final Year Project II at UNIMAS.

---

## Project Structure

```
PhishDetect_WebApp/
├── app.py                          ← Flask application entry point
├── requirements.txt                ← Python dependencies
├── model/
│   ├── email.py                    ← Email dataclass
│   ├── predict.py                  ← BERT preprocessing and inference
│   └── bert_phishing_model/        ← Fine-tuned BERT model files
│       ├── config.json
│       ├── model.safetensors
│       ├── tokenizer.json
│       └── tokenizer_config.json
├── database/
│   ├── db.py                       ← SQLite schema, ORM-style classes
│   └── phishdetect.db              ← SQLite database (auto-created on first run)
├── routes/
│   ├── user_routes.py              ← Public-facing routes
│   └── admin_routes.py             ← Admin routes (login protected)
└── templates/                      ← Jinja2 HTML templates
    ├── base.html
    ├── index.html                  ← Email input page
    ├── result.html                 ← Detection result page
    ├── feedback.html               ← User feedback form
    ├── admin_base.html             ← Admin layout with sidebar
    ├── admin_login.html            ← Admin login page
    ├── admin_dashboard.html        ← Dashboard with statistics and charts
    ├── detection_logs.html         ← Detection history with full email view
    └── feedback_management.html    ← Feedback review and resolution
```

---

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the application
```bash
python app.py
```

Open your browser at: **http://localhost:5000**

The SQLite database is created automatically on first run.

---

## Admin Panel

- URL: `http://localhost:5000/admin/login`
- Default Admin ID: `admin`
- Default Password: `admin123`

---

## Pages

| Page | URL | Auth Required |
|---|---|---|
| Email Input | / | No |
| Detection Result | /result | No |
| User Feedback | /feedback | No |
| Admin Login | /admin/login | No |
| Admin Dashboard | /admin/dashboard | Yes |
| Detection Logs | /admin/logs | Yes |
| Feedback Management | /admin/feedback-management | Yes |
