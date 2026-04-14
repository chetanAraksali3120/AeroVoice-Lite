import { useState } from "react";
import "./App.css";

function App() {
  const [text, setText] = useState("");
  const [lang, setLang] = useState("en");
  const [audioUrl, setAudioUrl] = useState("");
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [metrics, setMetrics] = useState(null);

  const handleGenerate = async () => {
    if (!text.trim()) {
      setMessage("Please enter some text.");
      return;
    }

    setLoading(true);
    setMessage("");
    setAudioUrl("");
    setMetrics(null);

    try {
      const response = await fetch("http://127.0.0.1:8000/synthesize", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          text,
          lang,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Something went wrong");
      }

      setAudioUrl(data.audio_url);
      setMetrics(data);
      setMessage("✅ Speech generated successfully!");
    } catch (error) {
      setMessage(`❌ ${error.message}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <div className="card">
        <h1>AeroVoice</h1>
        <p className="subtitle">Offline Multilingual TTS Engine</p>

        <textarea
          placeholder="Enter text here..."
          value={text}
          onChange={(e) => setText(e.target.value)}
          rows="6"
        />

        <div className="controls">
          <select value={lang} onChange={(e) => setLang(e.target.value)}>
            <option value="en">English</option>
            <option value="hi">Hindi</option>
          </select>

          <button onClick={handleGenerate} disabled={loading}>
            {loading ? "Generating..." : "Generate Speech"}
          </button>
        </div>

        {message && <p className="message">{message}</p>}

        {audioUrl && (
          <div className="audio-section">
            <h3>Generated Audio</h3>
            <audio controls src={audioUrl}></audio>
            <a href={audioUrl} target="_blank" rel="noreferrer">
              Open Audio in New Tab
            </a>
          </div>
        )}

        {metrics && (
          <div className="metrics-grid">
            <div className="metric-card">
              <h4>⚡ First Audio</h4>
              <p>{metrics.first_audio_latency_sec} sec</p>
            </div>

            <div className="metric-card">
              <h4>⏱ Total Time</h4>
              <p>{metrics.generation_time_sec} sec</p>
            </div>

            <div className="metric-card">
              <h4>📦 English Model</h4>
              <p>{metrics.english_model_mb} MB</p>
            </div>

            <div className="metric-card">
              <h4>📦 Hindi Model</h4>
              <p>{metrics.hindi_model_mb} MB</p>
            </div>

            <div className="metric-card">
              <h4>📦 Total Size</h4>
              <p>{metrics.total_model_mb} MB</p>
            </div>

            <div className="metric-card">
              <h4>🧠 CPU Only</h4>
              <p>{metrics.cpu_only ? "Yes" : "No"}</p>
            </div>

            <div className="metric-card">
              <h4>🌐 Offline</h4>
              <p>{metrics.offline ? "Yes" : "No"}</p>
            </div>

            <div className="metric-card">
              <h4>✅ Under 500MB</h4>
              <p>{metrics.within_500mb_limit ? "Yes" : "No"}</p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;