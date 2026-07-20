import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

export default function TechnologyChart({ data }) {
  return (
    <div className="bg-slate-900 rounded-2xl p-6 mt-10">
      <h2 className="text-2xl font-bold mb-6">
        Technology Distribution
      </h2>

      <div style={{ width: "100%", height: 350 }}>
        <ResponsiveContainer>
          <BarChart data={data}>
            <XAxis dataKey="name" stroke="#ffffff"/>
            <YAxis stroke="#ffffff"/>
            <Tooltip
  contentStyle={{
    backgroundColor: "#1e293b",
    border: "1px solid #334155",
    color: "#fff",
  }}
  labelStyle={{ color: "#fff" }}
  itemStyle={{ color: "#7ED957" }}
/>
            <Bar
  dataKey="count"
  fill="#00ff00a9"
/>
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}