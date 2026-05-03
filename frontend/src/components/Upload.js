import React, { useState } from "react";
import { uploadFile } from "../api";

export default function Upload() {
  const [result, setResult] = useState(null);

  const handleUpload = async (e) => {
    const file = e.target.files[0];
    const res = await uploadFile(file);
    setResult(res);
  };

  return (
    <div>
      <h2>Upload IAM Logs</h2>
      <input type="file" onChange={handleUpload} />

      {result && (
        <div>
          <p>Status: {result.status}</p>
          <p>Total: {result.total_records}</p>
          <p>Anomalies: {result.anomalies}</p>
        </div>
      )}
    </div>
  );
}