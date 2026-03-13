import React from "react";

function UploadBox({ text, setText, length, setLength, generateSummary, loading }) {

  return (
    <div className="card">

      <textarea
        placeholder="Paste text, upload PDF/DOCX, or write anything..."
        value={text}
        onChange={(e) => setText(e.target.value)}
      />

      <div className="controls">

        <select value={length} onChange={(e)=>setLength(e.target.value)}>

          <option value="short">Short Summary</option>
          <option value="medium">Medium Summary</option>
          <option value="detailed">Detailed Summary</option>

        </select>

        <button onClick={generateSummary}>
          {loading ? "Generating..." : "Generate Summary"}
        </button>

      </div>

    </div>
  );
}

export default UploadBox;
