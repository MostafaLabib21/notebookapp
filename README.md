# Simple Notebook (lab sample)

This is a minimal notebook app scaffold for your lab. It implements a single feature: creating a new note via an API and listing notes in a simple light-theme UI. The backend demonstrates the Command and Observer patterns.

Files of interest:
- `app.py`: Flask app and API endpoints (`POST /api/notes`, `GET /api/notes`).
- `commands.py`: `CreateNoteCommand` (Command pattern).
- `observers.py`: `NoteSubject` and `LoggerObserver` (Observer pattern).
- `models.py`: `Note` dataclass.
- `templates/index.html`, `static/app.js`, `static/style.css`: minimal frontend UI.

Setup (Windows PowerShell):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
# edit .env if needed
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

Linking to GitHub and live deployment
- Initialize git in the project and push to a GitHub repo:

```powershell
git init
git add .
git commit -m "Initial notebook scaffold"
git branch -M main
git remote add origin https://github.com/<your-username>/<repo>.git
git push -u origin main
```

- For live deployment, consider a free host like Render or Railway. After pushing to GitHub, connect your repo to Render and set build command to `python -m pip install -r requirements.txt` and start command to `python app.py`.

Notes
- This is an in-memory store (non-persistent) for the lab; replace with a database later.
- The project intentionally implements only the Create Note feature now — other features from the requirement analysis can be added incrementally.
