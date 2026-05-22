export default function Header({ score }) {
  const color = score >= 80 ? 'text-emerald-400' : score >= 50 ? 'text-amber-400' : 'text-red-400'

  return (
    <header className="border-b border-white/10 bg-slate-900/80 backdrop-blur sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-lg bg-blue-600 flex items-center justify-center font-bold text-white text-lg">
            R
          </div>
          <div>
            <h1 className="text-lg font-bold text-white">RegWise</h1>
            <p className="text-xs text-slate-400">Agentic Regulatory Compliance · Canara Bank</p>
          </div>
        </div>

        {score !== undefined && (
          <div className="flex items-center gap-3">
            <span className="text-xs text-slate-400 uppercase tracking-wider">Compliance Score</span>
            <span className={`text-3xl font-black ${color}`}>
              {score?.toFixed(1) ?? '—'}%
            </span>
          </div>
        )}
      </div>
    </header>
  )
}
