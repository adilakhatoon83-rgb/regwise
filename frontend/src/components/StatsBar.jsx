function Stat({ label, value, color = 'text-white' }) {
  return (
    <div className="glass p-5 flex flex-col gap-1">
      <span className="text-xs text-slate-400 uppercase tracking-wider">{label}</span>
      <span className={`text-3xl font-black ${color}`}>{value}</span>
    </div>
  )
}

export default function StatsBar({ data }) {
  return (
    <div className="grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-7 gap-4">
      <Stat label="Compliance Score" value={`${data.compliance_score?.toFixed(1)}%`}
        color={data.compliance_score >= 80 ? 'text-emerald-400' : data.compliance_score >= 50 ? 'text-amber-400' : 'text-red-400'} />
      <Stat label="Regulations" value={data.total_regulations} />
      <Stat label="Processed" value={data.processed_regulations} color="text-blue-400" />
      <Stat label="Total MAPs" value={data.total_maps} />
      <Stat label="Completed" value={data.completed_maps} color="text-emerald-400" />
      <Stat label="In Progress" value={data.in_progress_maps} color="text-amber-400" />
      <Stat label="Overdue" value={data.overdue_maps} color="text-red-400" />
    </div>
  )
}
