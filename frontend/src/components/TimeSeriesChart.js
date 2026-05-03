import {
  LineChart, Line, XAxis, YAxis, Tooltip, CartesianGrid
} from "recharts";

export default function TimeSeriesChart({ data }) {
  if (!data) return null;

  const formatted = data.map(d => ({
    ...d,
    time: new Date(d.time).toLocaleTimeString()
  }));

  return (
    <div>
      <h3>Anomaly Over Time</h3>
      <LineChart width={700} height={300} data={formatted}>
        <CartesianGrid />
        <XAxis dataKey="time" />
        <YAxis />
        <Tooltip />
        <Line dataKey="anomalies" />
      </LineChart>
    </div>
  );
}