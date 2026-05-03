import React, { useEffect, useState } from "react";
import { fetchDatasets } from "../api";
import ModelChart from "./ModelChart";
import TimeSeriesChart from "./TimeSeriesChart";

export default function DatasetList({ refresh }) {
  const [datasets, setDatasets] = useState([]);
  const [selected, setSelected] = useState(null);

  const load = async () => {
    const data = await fetchDatasets();
    setDatasets(data);
  };

  useEffect(() => {
    load();
  }, [refresh]);

  return (
    <div style={{ display: "flex", gap: "40px" }}>
      
      {/* LEFT PANEL */}
      <div>
        <h3>Datasets</h3>
        <ul>
          {datasets.map((d) => (
            <li
              key={d.id}
              style={{ cursor: "pointer", marginBottom: "10px" }}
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

            <ModelChart metrics={selected.metrics} />
            <TimeSeriesChart data={selected.time_series} />

            <p>
              Total anomalies:{" "}
              {selected.time_series.reduce(
                (sum, item) => sum + item.anomalies,
                0
              )}
            </p>
          </>
        )}
      </div>
    </div>
  );
}