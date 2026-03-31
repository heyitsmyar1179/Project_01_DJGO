# Project_01_DJGO — Django Portfolio

A complete personal portfolio web application built with Django.

## 📁 Project Structure

```
Project_01_DJGO/
├── manage.py
├── requirements.txt
├── README.md
├── db.sqlite3              ← auto-created after migrations
├── myportfolio/            ← Django project (settings, urls, wsgi)
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── portfolio/              ← Main app
    ├── models.py           ← Skill, Project, Experience, Contact
    ├── views.py            ← home, projects, about, contact
    ├── urls.py
    ├── forms.py
    ├── admin.py
    ├── templates/portfolio/
    │   ├── base.html
    │   ├── home.html
    │   ├── projects.html
    │   ├── about.html
    │   └── contact.html
    ├── static/portfolio/
    │   ├── css/style.css
    │   └── js/main.js
    └── management/commands/
        └── seed_data.py    ← python manage.py seed_data
```

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run migrations
```bash
python manage.py migrate
```

### 3. (Optional) Seed sample data
```bash
python manage.py seed_data
```

### 4. Create admin user
```bash
python manage.py createsuperuser
```

### 5. Run development server
```bash
python manage.py runserver
```

### 6. Open in browser
- Portfolio → http://127.0.0.1:8000/
- Admin Panel → http://127.0.0.1:8000/admin/

## 📄 Pages

| URL         | Description                    |
|-------------|--------------------------------|
| `/`         | Home — hero, skills, projects  |
| `/about/`   | About me + experience timeline |
| `/projects/`| Full project listing           |
| `/contact/` | Contact form                   |
| `/admin/`   | Django admin panel             |

## 🗃️ Models

- **Skill** — name, level, percentage, icon
- **Project** — title, description, tech stack, links, featured flag
- **Experience** — title, company, dates, description
- **Contact** — name, email, subject, message (from contact form)

## ✏️ Customization

Edit these files to personalize:
- `base.html` — your name, social links
- `home.html` — hero text and role
- `about.html` — bio text and contact details
- `settings.py` — `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS` for production

