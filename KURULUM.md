# Kurulum (başka bilgisayarda)

## Backend
```
cd backend
python -m venv venv
venv\Scripts\activate        # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
`backend/.env.example` dosyasını `backend/.env` adıyla kopyala, sonra içindeki DB ayarlarını (SQL Server, ODBC Driver 18) kendi makinene göre düzenle.

## Frontend
```
cd frontend
npm install
npm run dev
```
