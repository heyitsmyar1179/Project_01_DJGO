"""
Management command: python manage.py seed_data
Populates the database with sample portfolio data.
"""
from django.core.management.base import BaseCommand
from portfolio.models import Skill, Project, Experience
from django.utils import timezone
import datetime


class Command(BaseCommand):
    help = 'Seed the database with sample portfolio data'

    def handle(self, *args, **kwargs):
        # Clear existing
        Skill.objects.all().delete()
        Project.objects.all().delete()
        Experience.objects.all().delete()

        # Skills
        skills = [
            ('Python',      'expert',       92, 'fab fa-python',     1),
            ('Django',       'expert',       90, 'fas fa-server',     2),
            ('JavaScript',   'advanced',     80, 'fab fa-js',         3),
            ('HTML/CSS',     'expert',       88, 'fab fa-html5',      4),
            ('PostgreSQL',   'advanced',     75, 'fas fa-database',   5),
            ('Git',          'advanced',     85, 'fab fa-git-alt',    6),
            ('REST APIs',    'expert',       90, 'fas fa-plug',       7),
            ('Docker',       'intermediate', 65, 'fab fa-docker',     8),
        ]
        for name, level, pct, icon, order in skills:
            Skill.objects.create(name=name, level=level, percentage=pct, icon=icon, order=order)

        # Projects
        projects = [
            {
                'title': 'E-Commerce Platform',
                'description': 'A full-featured e-commerce site built with Django, including cart management, Stripe payments, and an admin dashboard.',
                'tech_stack': 'Django, PostgreSQL, Stripe, Bootstrap, Redis',
                'github_url': 'https://github.com/',
                'live_url': '',
                'featured': True,
                'order': 1,
            },
            {
                'title': 'Task Management API',
                'description': 'RESTful API built with Django REST Framework for managing projects and tasks, featuring JWT authentication.',
                'tech_stack': 'Django REST Framework, JWT, PostgreSQL, Swagger',
                'github_url': 'https://github.com/',
                'live_url': 'https://example.com',
                'featured': True,
                'order': 2,
            },
            {
                'title': 'Personal Finance Tracker',
                'description': 'A web app to track income and expenses with charts, budgets, and export functionality.',
                'tech_stack': 'Django, Chart.js, SQLite, Celery',
                'github_url': 'https://github.com/',
                'live_url': '',
                'featured': True,
                'order': 3,
            },
            {
                'title': 'Blog Engine',
                'description': 'A markdown-powered blog with categories, tags, RSS feed, and full-text search.',
                'tech_stack': 'Django, Markdown, Haystack, ElasticSearch',
                'github_url': 'https://github.com/',
                'live_url': '',
                'featured': False,
                'order': 4,
            },
        ]
        for p in projects:
            Project.objects.create(**p)

        # Experiences
        Experience.objects.create(
            title='Full-Stack Developer',
            company='Tech Startup',
            location='Remote',
            start_date=datetime.date(2022, 6, 1),
            end_date=None,
            description='Building scalable web applications using Django, PostgreSQL, and React. Leading backend architecture decisions.',
            is_current=True,
        )
        Experience.objects.create(
            title='Junior Developer',
            company='Web Agency',
            location='Your City',
            start_date=datetime.date(2020, 9, 1),
            end_date=datetime.date(2022, 5, 31),
            description='Developed custom Django CMS solutions and REST APIs for various clients.',
            is_current=False,
        )

        self.stdout.write(self.style.SUCCESS('✅ Database seeded successfully!'))
        self.stdout.write('  → 8 skills, 4 projects, 2 experiences created.')
