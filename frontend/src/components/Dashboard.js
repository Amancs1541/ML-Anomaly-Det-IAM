import React from "react";

export default function Dashboard({ data }) {
  if (!data) return null;

  return (
    <div>
      <h2>Dashboard</h2>
      <p>Total Logs: {data.total_records}</p>
      <p>Anomalies: {data.anomalies}</p>
    </div>
  );
}