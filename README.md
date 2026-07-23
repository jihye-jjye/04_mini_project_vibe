# Mini Project Vibe API

FastAPI, Supabase PostgreSQL, Gemini API로 만든 상품 CRUD·채팅 API입니다.

## 실행

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

`http://127.0.0.1:8000/docs`에서 API를 확인합니다.

## 데이터베이스

Supabase SQL Editor에서 `sql/init_products.sql`을 실행한 뒤 `.env`에 Supabase URL과 service role key를 넣습니다.

## 테스트

```powershell
python -m pytest -q
```

## Render 배포

저장소를 Render Web Service에 연결합니다. `render.yaml`을 사용하거나 Build Command를 `pip install -r requirements.txt`, Start Command를 `uvicorn app.main:app --host 0.0.0.0 --port $PORT`로 설정합니다. Gemini와 Supabase 값은 Render 환경 변수로 등록합니다.

