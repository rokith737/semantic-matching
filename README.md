# AI-Driven Semantic Matching System
Python · FastAPI · Sentence Transformers · React.js · Docker

## Run (Docker)
    docker compose up --build        # UI: http://localhost:5173   API docs: http://localhost:8000/docs
## Run (manual)
    cd backend && pip install -r requirements.txt && uvicorn main:app --reload
    cd frontend && npm install && npm run dev
## Evaluate
    cd backend && python eval.py 0.40     # threshold optional
Replace eval_pairs.csv with your own labelled pairs. The bundled 8 pairs are only a sample.
