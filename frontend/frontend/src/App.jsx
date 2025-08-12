import { useState } from "react";
import axios from "axios";

function App() {
  const [prompt, setPrompt] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);

  const sendPrompt = async () => {
    if (!prompt.trim()) {
      alert("Please enter a prompt.");
      return;
    }

    setLoading(true);
    try {
      const res = await axios.post("http://127.0.0.1:5000/ask", { prompt });
      setAnswer(res.data.answer || res.data.error || "No response");
    } catch (err) {
      setAnswer("Error connecting to backend");
    }
    setLoading(false);
  };

  return (
    <div style={{ padding: "20px", fontFamily: "Arial" }}>
      <h1>AI Chat (Hugging Face + Flask)</h1>
      <textarea
        value={prompt}
        onChange={(e) => setPrompt(e.target.value)}
        placeholder="Type your question..."
        rows="4"
        cols="50"
      />
      <br />
      <button onClick={sendPrompt} disabled={loading} style={{ marginTop: "10px" }}>
        {loading ? "Thinking..." : "Ask AI"}
      </button>
      <h3>Response:</h3>
      <div
        style={{
          whiteSpace: "pre-wrap",
          background: "#f4f4f4",
          padding: "10px",
          borderRadius: "5px",
          marginTop: "10px",
        }}
      >
        {answer}
      </div>
    </div>
  );
}

export default App;
