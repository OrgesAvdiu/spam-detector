import { useState } from "react";

export default function Home() {
  const [message, setMessage] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setResult(null);
    try {
      const res = await fetch("http://localhost:8000/api/detect_spam", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message }),
      });
      const data = await res.json();
      setResult(data);
    } catch (err) {
      setResult({ classification: "Error", explanation: "Could not connect to backend." });
    }
    setLoading(false);
  };

  return (
    <main style={{ minHeight: '100vh', background: 'linear-gradient(135deg, #f8fafc 0%, #e0e7ef 100%)', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ background: '#fff', maxWidth: 420, width: '100%', borderRadius: 16, boxShadow: '0 4px 24px rgba(0,0,0,0.08)', padding: 32 }}>
        <h2 style={{ textAlign: 'center', marginBottom: 28, color: '#2d3748', letterSpacing: 1 }}>Spam Detector</h2>
        {!result ? (
          <form onSubmit={handleSubmit}>
            <textarea
              rows={5}
              style={{ width: "100%", fontSize: 17, padding: 12, borderRadius: 8, border: '1px solid #d1d5db', marginBottom: 18, resize: 'vertical', outline: 'none', boxSizing: 'border-box' }}
              placeholder="Type your message here..."
              value={message}
              onChange={e => setMessage(e.target.value)}
              required
            />
            <button
              type="submit"
              style={{ width: '100%', background: '#2563eb', color: '#fff', border: 'none', borderRadius: 8, padding: '12px 0', fontSize: 17, fontWeight: 600, cursor: 'pointer', boxShadow: '0 2px 8px rgba(37,99,235,0.08)' }}
              disabled={loading}
            >
              {loading ? "Checking..." : "Check Spam"}
            </button>
          </form>
        ) : (
          <div style={{ marginTop: 10, padding: 20, borderRadius: 10, background: '#f9fafb', boxShadow: '0 2px 8px rgba(0,0,0,0.04)' }}>
            <div style={{ fontSize: 18, fontWeight: 700, marginBottom: 8, color: result.classification === 'Spam' ? '#dc2626' : '#059669' }}>
              {result.classification === 'Spam' ? '🚫 Spam' : result.classification === 'Not Spam' ? '✅ Not Spam' : result.classification}
            </div>
            <div style={{ color: '#374151', fontSize: 15, marginBottom: 10 }}>
              <strong>Explanation:</strong> {result.explanation}
            </div>
            <button
              style={{ marginTop: 8, width: '100%', background: '#f3f4f6', color: '#374151', border: 'none', borderRadius: 8, padding: '10px 0', fontSize: 16, fontWeight: 500, cursor: 'pointer' }}
              onClick={() => { setResult(null); setMessage(""); }}
            >
              Retry
            </button>
          </div>
        )}
      </div>
    </main>
  );
}
