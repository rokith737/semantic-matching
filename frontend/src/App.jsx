import { useState } from "react";
const API = import.meta.env.VITE_API || "http://localhost:8000";

export default function App() {
  const [query, setQuery] = useState("Looking for a Python developer with machine learning experience");
  const [criteria, setCriteria] = useState(
`Developed machine learning applications using Python
Java developer with web development experience
Worked on vehicle engineering systems
Built REST APIs using FastAPI
Chef with restaurant management experience`);
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function run() {
    setLoading(true); setError("");
    try {
      const res = await fetch(`${API}/match`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ query, criteria: criteria.split("\n").map(s => s.trim()).filter(Boolean) }),
      });
      if (!res.ok) throw new Error(`Server returned ${res.status}`);
      setResults((await res.json()).results);
    } catch (e) { setError(`Could not reach the matching API (${e.message}). Is the backend running on ${API}?`); }
    setLoading(false);
  }

  return (
    <main>
      <h1>Semantic Matching</h1>
      <p className="sub">Ranks criteria by meaning, not by shared keywords.</p>
      <label htmlFor="q">Reference text</label>
      <textarea id="q" rows={2} value={query} onChange={e => setQuery(e.target.value)} />
      <label htmlFor="c">Criteria (one per line)</label>
      <textarea id="c" rows={6} value={criteria} onChange={e => setCriteria(e.target.value)} />
      <button onClick={run} disabled={loading}>{loading ? "Matching…" : "Rank matches"}</button>
      {error && <p className="err" role="alert">{error}</p>}
      <ol>
        {results.map(r => (
          <li key={r.rank} className={r.rank === 1 ? "top" : ""}>
            <div className="row"><span>{r.rank}. {r.text}</span><b>{(r.score * 100).toFixed(1)}%</b></div>
            <div className="bar"><i style={{ width: `${Math.max(0, r.score) * 100}%` }} /></div>
          </li>
        ))}
      </ol>
    </main>
  );
}
