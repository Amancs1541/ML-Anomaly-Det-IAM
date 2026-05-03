import React, { useState } from "react";
import { uploadFile } from "../api";

export default function Upload({ onUpload }) {
  const [file, setFile] = useState(null);
  const [msg, setMsg] = useState("");

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  const handleUpload = async () => {
    if (!file) {
      setMsg("Please select a file first");
      return;
    }

    const res = await uploadFile(file);

    if (res.status === "success") {
      setMsg("Upload successful");
      onUpload();
    } else {
      setMsg(res.message);
    }
  };

  return (
    <div style={{ marginBottom: "20px" }}>
      <h2>Upload IAM Logs</h2>

      <input type="file" onChange={handleFileChange} />

      <br /><br />

      {/* 🔥 REAL BUTTON */}
      <button onClick={handleUpload}>
        Upload
      </button>

      <p>{msg}</p>
    </div>
  );
}