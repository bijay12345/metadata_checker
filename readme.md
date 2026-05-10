# Start the Application

Backend:

```powershell
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Frontend:

```powershell
cd frontend
npm i
npm run dev
```

Open the frontend at:

```text
http://localhost:5173
```
