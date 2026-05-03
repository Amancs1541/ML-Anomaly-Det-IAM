import React, { useEffect, useState } from "react";

export default function DatasetList() {
  const [datasets, setDatasets] = useState([]);
  const [selected, setSelected] = useState(null);

  useEffect(() => {
    fetch("http://localhost:8000/datasets")
      .then(res => res.json())
      .then(data => setDatasets(data));
  }, []);

  return (
    <div style={{ display: "flex", gap: "40px" }}>

      {/* LEFT PANEL */}
      <div>
        <h3>Datasets</h3>
        <ul>
          {datasets.map(d => (
            <li
              key={d.id}
              style={{ cursor: "pointer" }}
              onClick={() => setSelected(d)}
            >
              {d.id}
            </li>
          ))}
        </ul>
      </div>

      {/* RIGHT PANEL */}
      <div>
        {selected && (
          <>
            <h2>Dataset: {selected.id}</h2>

            {/* MODEL GRAPH */}
            <ModelChart metrics={selected.metrics} />

            {/* TIME SERIES */}
            <TimeSeriesChart data={selected.time_series} />
          </>
        )}
      </div>
    </div>
  );
}