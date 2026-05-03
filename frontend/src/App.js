import React from "react";
import DatasetList from "./components/DatasetList";
import Upload from "./components/Upload";

function App() {
  return (
    <div>
      <h1>IAM Anomaly Dashboard</h1>
      <Upload />
      <DatasetList />
    </div>
  );
}

export default App;