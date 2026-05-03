import {
  LineChart, Line, XAxis, YAxis, Tooltip, CartesianGrid
} from "recharts";

export default function TimeSeriesChart({ data }) {
  if (!data) return null;

  return (
    <LineChart width={700} height={300} data={data}>
      <CartesianGrid />
      <XAxis dataKey="time" />
      <YAxis />
      <Tooltip />
      <Line dataKey="anomalies" />
    </LineChart>
  );
}