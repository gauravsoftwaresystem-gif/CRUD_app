# Gaurav Ecom — Django E-Commerce Product CRUD

A clean Python/Django e-commerce product catalog & inventory CRUD app with a studio 3D product showcase built using open-source GitHub UI/UX libraries:

- **[themesberg/flowbite](https://github.com/themesberg/flowbite)** — Clean e-commerce product cards, inventory table, badges, and form controls.
- **[nolimits4web/atropos](https://github.com/nolimits4web/atropos)** — Subtle Apple-style 3D parallax depth on product cards.
- **[mrdoob/three.js](https://github.com/mrdoob/three.js)** — Clean soft-lit 3D studio product viewer on the storefront hero, product detail page, and live create/edit form preview.

## Run Locally

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_items
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

Open http://127.0.0.1:8000/ in your browser.

## Run Tests

```powershell
.\.venv\Scripts\python.exe manage.py test -v 2
```
