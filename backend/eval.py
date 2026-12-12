"""Matching accuracy: a pair is predicted 'match' if cosine similarity >= THRESHOLD.
Replace eval_pairs.csv with your own labelled pairs (label 1 = should match, 0 = should not)."""
import csv, sys
from sentence_transformers import SentenceTransformer, util
THRESHOLD = float(sys.argv[1]) if len(sys.argv) > 1 else 0.40
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
rows = list(csv.DictReader(open("eval_pairs.csv", encoding="utf-8")))
correct = 0
for r in rows:
    s = util.cos_sim(model.encode(r["text1"]), model.encode(r["text2"])).item()
    pred = int(s >= THRESHOLD)
    correct += pred == int(r["label"])
    print(f"{s:.3f} pred={pred} true={r['label']}  {r['text1'][:35]} | {r['text2'][:35]}")
print(f"\nPairs: {len(rows)}  Threshold: {THRESHOLD}  Accuracy: {correct/len(rows)*100:.1f}%")
