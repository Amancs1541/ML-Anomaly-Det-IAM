import {
  BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid
} from "recharts";

export default function ModelChart({ metrics }) {
  if (!metrics) return null;

  const data = Object.keys(metrics).map((model) => ({
    model,
    f1: metrics[model].f1,
    precision: metrics[model].precision,
    recall: metrics[model].recall,
  }));

  return (
    <BarChart width={500} height={300} data={data}>
      <CartesianGrid />
      <XAxis dataKey="model" />
      <YAxis />
      <Tooltip />
      <Bar dataKey="f1" />
    </BarChart>
  );
}