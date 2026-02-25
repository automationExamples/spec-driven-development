# Application Execution Guide

## Prerequisites

- **Python 3.10+** — for the backend
- **Node.js 18+** — for the frontend and tests

---

## 1. Install Dependencies

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

### Frontend
```bash
cd frontend
npm install
```

### Tests
```bash
# From the project root
npm install
npx playwright install chromium
```

---

## 2. Run Only the API (Backend)

```bash
cd backend
venv\Scripts\uvicorn main:app --port 8000 --reload
```

- API base URL → **http://localhost:8000**
- Swagger interactive docs → **http://localhost:8000/docs**

---

## 3. Run Only the UI (Frontend)

```bash
cd frontend
npm run dev
```

- App URL → **http://localhost:5173**

> ⚠️ The UI requires the backend to be running to load and save expenses.

---

## 4. Run Both (Full Stack)

Open **two terminals**:

**Terminal 1 — Backend:**
```bash
cd backend
venv\Scripts\uvicorn main:app --port 8000 --reload
```

**Terminal 2 — Frontend:**
```bash
cd frontend
npm run dev
```

Then open **http://localhost:5173** in your browser.

---

## 5. Run Tests

```bash
# From the project root
npm run test:cucumber
```

This single command:
1. **Auto-starts** the backend (port 8000) and frontend (port 5173) if not already running
2. Runs all **26 Playwright E2E tests**
3. Generates the **Cucumber HTML report**

> ✅ You do **not** need to manually start the servers before running tests.  
> Playwright's `webServer` config handles it automatically.

---

## 6. View Test Reports

### Cucumber HTML Report
```bash
# Open after tests have run
start cucumber-report\html\index.html
```

### Playwright HTML Report
```bash
npm run test:report
```

---

## 7. Regenerate Cucumber Report (without re-running tests)

```bash
npm run cucumber:report
```

---

## 8. Clean All Reports

Deletes `cucumber-report`, `playwright-report`, and `test-results`:

```bash
npm run clean
```

Run `npm run test:cucumber` afterwards to regenerate them fresh.

---

## Test Coverage Summary

| Suite | Tests |
|---|---|
| Add Expense | 7 |
| Edit & Delete | 9 |
| Filter & Search | 8 |
| Summary Stats | 6 |
| View Expenses | 4 |
| **Total** | **34** |

