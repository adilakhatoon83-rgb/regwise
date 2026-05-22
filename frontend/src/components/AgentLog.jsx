const AGENT_COLORS = {
  MonitorAgent:   'text-blue-400 bg-blue-500/10',
  ParserAgent:    'text-purple-400 bg-purple-500/10',
  RouterAgent:    'text-amber-400 bg-amber-500/10',
  ValidatorAgent: 'text-emerald-400 bg-emerald-500/10',
  System:         'text-slate-400 bg-slate-500/10',
}

export default function AgentLog({ logs, compact }) {
  if (!logs || logs.length === 0) {
    return (
      <div className="glass p-5 flex items-center justify-center text-slate-500 text-sm">
        No agent activity yet — process a regulation to start
      </div>
    )
  }

  return (
    <div className="glass p-5 space-y-3">
      {!compact && <h2 className="text-lg font-semibold text-white">Agent Activity Log</h2>}
      {compact && <h3 className="text-sm font-semibold text-white">Live Agent Activity</h3>}

      <div className={`space-y-2 ${compact ? 'max-h-64' : 'max-h-[70vh]'} overflow-y-auto`}>
        {logs.map(log => {
          const cls = AGENT_COLORS[log.agent] ?? AGENT_COLORS.System
          return (
            <div key={log.id} className="flex gap-3 items-start">
              <span className={`text-xs font-bold px-2 py-0.5 rounded shrink-0 ${cls}`}>
                {log.agent?.replace('Agent', '')}
              </span>
              <div className="min-w-0 flex-1">
                <p className="text-xs text-white font-medium">{log.action}</p>
                {!compact && log.details && (
                  <p className="text-xs text-slate-400 truncate">{log.details}</p>
                )}
              </div>
              <span className="text-xs text-slate-500 shrink-0">
                {new Date(log.timestamp).toLocaleTimeString('en-IN')}
              </span>
            </div>
          )
        })}
      </div>
    </div>
  )
}
