from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sentence_transformers import SentenceTransformer, util

app = FastAPI(title="AI-Driven Semantic Matching System")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# Pretrained embedding model (loaded once at startup)
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

class MatchRequest(BaseModel):
    query: str = Field(min_length=1)
    criteria: list[str] = Field(min_length=1)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/match")
def match(req: MatchRequest):
    # 1) text -> embeddings   2) cosine similarity   3) rank
    q = model.encode(req.query, convert_to_tensor=True)
    c = model.encode(req.criteria, convert_to_tensor=True)
    scores = util.cos_sim(q, c)[0].tolist()
    ranked = sorted(
        ({"text": t, "score": round(s, 4)} for t, s in zip(req.criteria, scores)),
        key=lambda r: r["score"], reverse=True)
    for i, r in enumerate(ranked, 1):
        r["rank"] = i
    return {"query": req.query, "results": ranked}
