function Badge({ value, type = 'status' }) {
  if (!value) return null
  return (
    <span className={`badge-${value} text-xs px-2 py-0.5 rounded-full font-medium`}>
      {value}
    </span>
  )
}

export default function RegulationFeed({ regulations, onProcess, loading }) {
  const sourceColor = {
    RBI: 'bg-blue-600',
    SEBI: 'bg-purple-600',
    IRDAI: 'bg-teal-600',
  }

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between">
        <h2 className="text-lg font-semibold text-white">Regulatory Feed</h2>
        <span className="text-xs text-slate-400">Auto-refreshes every 4s</span>
      </div>

      {regulations.map(reg => (
        <div key={reg.id} className="glass p-5 space-y-3">
          <div className="flex items-start gap-4">
            <span className={`${sourceColor[reg.source] ?? 'bg-slate-600'} text-white text-xs font-bold px-2 py-1 rounded shrink-0`}>
              {reg.source}
            </span>
            <div className="flex-1 min-w-0">
              <h3 className="font-semibold text-white text-sm leading-snug">{reg.title}</h3>
              <p className="text-xs text-slate-400 mt-0.5">{reg.circular_number}</p>
            </div>
            <div className="flex items-center gap-2 shrink-0">
              <Badge value={reg.priority} />
              <Badge value={reg.status} />
            </div>
          </div>

          {reg.summary && (
            <p className="text-sm text-slate-300 leading-relaxed border-l-2 border-blue-500/50 pl-3">
              {reg.summary}
            </p>
          )}

          <div className="flex items-center justify-between pt-1">
            <div className="flex items-center gap-4 text-xs text-slate-400">
              <span>Issued: {new Date(reg.date_issued).toLocaleDateString('en-IN')}</span>
              {reg.map_count > 0 && (
                <span className="text-blue-400 font-medium">{reg.map_count} MAPs generated</span>
              )}
            </div>

            {reg.status === 'pending' && (
              <button
                onClick={() => onProcess(reg.id)}
                disabled={loading}
                className="px-4 py-1.5 bg-blue-600 hover:bg-blue-500 disabled:opacity-50 text-white text-xs font-semibold rounded-lg transition-colors pulse-ring"
              >
                {loading ? 'Processing…' : 'Run Agent Pipeline'}
              </button>
            )}
            {reg.status === 'processing' && (
              <span className="text-xs text-blue-400 animate-pulse font-medium">
                ⚡ Agents working…
              </span>
            )}
            {reg.status === 'processed' && (
              <span className="text-xs text-emerald-400 font-medium">✓ Pipeline complete</span>
            )}
            {reg.status === 'error' && (
              <span className="text-xs text-red-400 font-medium">⚠ Pipeline error</span>
            )}
          </div>
        </div>
      ))}
    </div>
  )
}
