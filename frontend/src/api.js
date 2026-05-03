const BASE_URL = "https://refactored-palm-tree-jj9g7xjvrjjgfjqqp-8000.app.github.dev";

export async function uploadFile(file) {
  const formData = new FormData();
  formData.append("file", file);

  const res = await fetch(`${BASE_URL}/upload`, {
    method: "POST",
    body: formData,
  });

  return res.json();
}

export async function fetchDatasets() {
  const res = await fetch(`${BASE_URL}/datasets`);
  return res.json();
}