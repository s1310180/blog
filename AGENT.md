# AGENTS.md

## Project scope

This is a Django web application for creating and reading blog posts.

Main apps:

- `apps/blog` ? blog posts
- `apps/accounts` ? user authentication
- `apps/web` ? web interface

---

## Important project conventions

- Put business logic in `services.py`.
- Put reusable database queries in `selectors.py`.
- Keep views simple.

---

## Commands

- Run server:
  `python manage.py runserver`

- Run tests:
  `pytest`

- Create migrations:
  `python manage.py makemigrations`

- Apply migrations:
  `python manage.py migrate`

---

## Things that are easy to break

- User authentication
- Blog post creation
- Blog post filtering by author and date

---

## Change coupling

If you change:

- a model ¨ also check forms, views, and admin
- blog post model ¨ also check templates
- user authentication ¨ also check permissions

---

## Constraints

- Do not edit old migrations.
- Create new migrations when models change.
- Keep the project simple and easy to understand.
- Follow Django best practices.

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