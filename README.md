# HerDaily

A daily planner built with React and Django REST Framework. View tasks by date, track habits and goals, and keep journal entries alongside daily routines.

## Follow a task through the stack

1. [The React client](frontend/src/api/client.js) sends requests to a configurable API base URL.
2. [The task viewset](backend/todo/views.py) handles CRUD operations and a completion toggle.
3. [The calendar](frontend/src/pages/CalendarPage.jsx) groups the results by due date.
4. [API tests](backend/todo/tests.py) check that a completed task can be reopened and that an invalid priority does not create a record.

## Local development

Use Python 3.14, Node.js 24 and two terminals. The default development database is SQLite. Keep the server local and use sample entries only. The current prototype shares task records across the instance.

**API** · From the project root in PowerShell

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py test todo
python manage.py runserver
```

**Client** · From the project root in a second terminal

```sh
cd frontend
npm ci
npm run dev
```

Open [the planner](http://localhost:5173). The default API URL is `http://127.0.0.1:8000/api/`. To change it, set `VITE_API_BASE_URL` in `frontend/.env.local` and restart Vite.

Run `npm run build` in the frontend directory for a production build. See [render.yaml](render.yaml) for the server environment variables. Per-user data isolation is a prerequisite for a shared deployment.
