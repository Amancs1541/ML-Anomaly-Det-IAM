import {
  BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid, Legend
} from "recharts";

export default function ModelChart({ metrics }) {
  if (!metrics) return null;

  const models = Object.keys(metrics.f1);

  const data = models.map((model) => ({
    model,
    f1: metrics.f1[model],
    precision: metrics.precision[model],
    recall: metrics.recall[model]
  }));

  return (
    <div>
      <h3>Model Performance</h3>
      <BarChart width={600} height={300} data={data}>
        <CartesianGrid />
        <XAxis dataKey="model" />
        <YAxis />
        <Tooltip />
        <Legend />
        <Bar dataKey="f1" />
        <Bar dataKey="precision" />
        <Bar dataKey="recall" />
      </BarChart>
    </div>
  );
}