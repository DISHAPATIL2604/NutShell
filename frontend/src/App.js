import React, { useState } from "react";
import axios from "axios";
import UploadBox from "./components/UploadBox";
import SummaryBox from "./components/SummaryBox";
import History from "./components/History";
import "./App.css";

function App() {

  const [text, setText] = useState("");
  const [summary, setSummary] = useState("");
  const [length, setLength] = useState("medium");
  const [loading, setLoading] = useState(false);

  const generateSummary = async () => {

    if (!text) return alert("Enter text first");

    setLoading(true);

    const res = await axios.post("http://localhost:5000/summarize", {
      text: text,
      length: length
    });

    setSummary(res.data.summary);
    setLoading(false);
  };

  return (
    <div className="app">

      <header className="header">
        <h1>TEXER</h1>
        <p>AI Powered Smart Text Summarizer</p>
      </header>

      <div className="main">

        <UploadBox
          text={text}
          setText={setText}
          length={length}
          setLength={setLength}
          generateSummary={generateSummary}
          loading={loading}
        />

        <SummaryBox summary={summary} />

      </div>

      <History />

    </div>
  );
}

export default App;
