# AGENT.md

## Project scope

This is a **planned** Django web application for a shared blogging platform.

The project is currently in the early setup phase. The intended architecture includes:

- `apps/blog` — blog posts (models, views, services, selectors)
- `apps/accounts` — user authentication
- `apps/web` — web interface (templates, URLs)

These apps have NOT been created yet. The initial task is to bootstrap the Django project.

---

## Important project conventions

- Put business logic in `services.py`.
- Put reusable database queries in `selectors.py`.
- Keep views simple.
- Use class-based views where appropriate.
- Use Django's built-in auth for user management.
- Name templates as `{app_name}/{model_name}_{action}.html`.

---

## Commands

- Initialize the project:
  `django-admin startproject config .`

- Run server:
  `python manage.py runserver`

- Run tests:
  `pytest`

- Create migrations:
  `python manage.py makemigrations`

- Apply migrations:
  `python manage.py migrate`

- Create a new app:
  `python manage.py startapp <name> apps/<name>`

- Lint:
  `ruff check .`

---

## Things that are easy to break

- User authentication
- Blog post creation
- Blog post filtering by author and date

---

## Change coupling

If you change:

- a model → also check forms, views, and admin
- blog post model → also check templates
- user authentication → also check permissions

---

## Constraints

- Do not edit old migrations.
- Create new migrations when models change.
- Keep the project simple and easy to understand.
- Follow Django best practices.
- All new features must have tests.

---

## Documentation use

- Use `openspec/specs/*` as the main project documentation.
- Keep documentation synchronized with the implementation.
- Report inconsistencies between documentation and code.

---

## Testing expectations

Add or update tests for:

- User login
- Blog post creation
- Blog post filtering
