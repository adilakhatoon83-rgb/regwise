import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Cell } from 'recharts'

function scoreColor(score) {
  if (score >= 80) return '#34d399'
  if (score >= 50) return '#fbbf24'
  return '#f87171'
}

export default function DepartmentChart({ scores }) {
  if (!scores || scores.length === 0) {
    return (
      <div className="glass p-5 flex items-center justify-center text-slate-500 text-sm h-64">
        Process regulations to see department scores
      </div>
    )
  }

  const data = scores.map(d => ({
    name: d.department.replace(' & ', '\n& '),
    score: d.score,
    total: d.total,
    completed: d.completed,
    overdue: d.overdue,
  }))

  return (
    <div className="glass p-5 space-y-3">
      <h3 className="text-sm font-semibold text-white">Department Compliance Scores</h3>
      <ResponsiveContainer width="100%" height={220}>
        <BarChart data={data} layout="vertical" margin={{ left: 10, right: 20 }}>
          <XAxis type="number" domain={[0, 100]} tick={{ fontSize: 10, fill: '#94a3b8' }}
            tickFormatter={v => `${v}%`} />
          <YAxis type="category" dataKey="name" width={130} tick={{ fontSize: 10, fill: '#cbd5e1' }} />
          <Tooltip
            contentStyle={{ background: '#1e293b', border: '1px solid rgba(255,255,255,0.1)', borderRadius: 8 }}
            labelStyle={{ color: '#e2e8f0', fontSize: 12 }}
            formatter={(v, _, { payload }) =>
              [`${v.toFixed(1)}% (${payload.completed}/${payload.total} MAPs done, ${payload.overdue} overdue)`, 'Score']
            }
          />
          <Bar dataKey="score" radius={[0, 4, 4, 0]}>
            {data.map((entry, i) => (
              <Cell key={i} fill={scoreColor(entry.score)} />
            ))}
          </Bar>
        </BarChart>
      </ResponsiveContainer>
    </div>
  )
}
