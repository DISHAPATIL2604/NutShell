import React from "react";

function SummaryBox({ summary }) {

  return (
    <div className="card">

      <h2>Summary</h2>

      <div className="summary">

        {summary ? summary : "Your summary will appear here."}

      </div>

    </div>
  );
}

export default SummaryBox;
