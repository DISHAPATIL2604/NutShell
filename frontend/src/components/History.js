import React, { useEffect, useState } from "react";
import axios from "axios";

function History() {

  const [history, setHistory] = useState([]);

  useEffect(()=>{

    axios.get("http://localhost:5000/history")
      .then(res => setHistory(res.data))

  },[])

  return (

    <div className="history">

      <h2>Recent Summaries</h2>

      {history.map((item,index)=>(
        <div className="history-card" key={index}>
          <p>{item.text}</p>
        </div>
      ))}

    </div>

  )
}

export default History;
