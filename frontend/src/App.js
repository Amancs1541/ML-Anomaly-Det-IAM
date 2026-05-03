import React, { useState } from "react";
import Upload from "./components/Upload";
import DatasetList from "./components/DatasetList";

function App() {
  const [refresh, setRefresh] = useState(0);

  return (
    <div style={{ padding: "20px" }}>
      <h1>IAM Anomaly Detection Dashboard</h1>

      <Upload onUpload={() => setRefresh(r => r + 1)} />

      <DatasetList refresh={refresh} />
    </div>
  );
}

export default App;