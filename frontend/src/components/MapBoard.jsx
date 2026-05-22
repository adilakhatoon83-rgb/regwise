import { useState } from 'react'

const COLUMNS = [
  { key: 'pending',     label: 'Pending',     color: 'border-slate-500' },
  { key: 'in_progress', label: 'In Progress', color: 'border-amber-500' },
  { key: 'completed',   label: 'Completed',   color: 'border-emerald-500' },
  { key: 'overdue',     label: 'Overdue',     color: 'border-red-500' },
]

function ValidationModal({ map, onClose, onValidate }) {
  const [evidence, setEvidence] = useState('')
  const [result, setResult] = useState(null)
  const [busy, setBusy] = useState(false)

  const submit = async () => {
    setBusy(true)
    const r = await onValidate(map.id, evidence)
    setResult(r)
    setBusy(false)
  }

  return (
    <div className="fixed inset-0 bg-black/60 flex items-center justify-center z-50 p-4">
      <div className="glass w-full max-w-lg p-6 space-y-4">
        <h3 className="font-semibold text-white">Validate Completion — Agent 4</h3>
        <p className="text-sm text-slate-300"><strong className="text-white">MAP:</strong> {map.title}</p>
        <p className="text-xs text-slate-400"><strong>Required outcome:</strong> {map.measurable_outcome}</p>

        {!result && (
          <>
            <textarea
              className="w-full bg-slate-800 border border-white/10 rounded-lg p-3 text-sm text-white placeholder-slate-500 resize-none"
              rows={4}
              placeholder="Describe the evidence of completion (e.g., 'SOC was commissioned on 12 Jan 2025, deployment logs attached, 24x7 monitoring confirmed by IT Head sign-off…')"
              value={evidence}
              onChange={e => setEvidence(e.target.value)}
            />
            <div className="flex gap-3 justify-end">
              <button onClick={onClose} className="px-4 py-2 text-sm text-slate-300 hover:text-white">Cancel</button>
              <button
                onClick={submit}
                disabled={!evidence.trim() || busy}
                className="px-4 py-2 bg-blue-600 hover:bg-blue-500 disabled:opacity-50 text-white text-sm font-medium rounded-lg"
              >
                {busy ? 'ValidatorAgent thinking…' : 'Submit to ValidatorAgent'}
              </button>
            </div>
          </>
        )}

        {result && (
          <div className={`rounded-lg p-4 ${result.is_valid ? 'bg-emerald-500/10 border border-emerald-500/30' : 'bg-red-500/10 border border-red-500/30'}`}>
            <p className={`font-semibold ${result.is_valid ? 'text-emerald-400' : 'text-red-400'}`}>
              {result.is_valid ? '✓ Completion Validated' : '✗ Validation Failed'}
            </p>
            <p className="text-sm text-slate-300 mt-1">{result.reason}</p>
            <p className="text-xs text-slate-400 mt-1">Confidence: {(result.confidence * 100).toFixed(0)}%</p>
            {result.gaps?.length > 0 && (
              <ul className="mt-2 text-xs text-red-300 list-disc list-inside">
                {result.gaps.map((g, i) => <li key={i}>{g}</li>)}
              </ul>
            )}
            <button onClick={onClose} className="mt-3 px-4 py-2 bg-slate-700 text-sm text-white rounded-lg">Close</button>
          </div>
        )}
      </div>
    </div>
  )
}

function MapCard({ map, onStatusChange, onValidate }) {
  const [showModal, setShowModal] = useState(false)
  const daysLeft = map.deadline
    ? Math.ceil((new Date(map.deadline) - new Date()) / 86400000)
    : null

  return (
    <>
      <div className="bg-slate-800/60 border border-white/10 rounded-lg p-3 space-y-2">
        <div className="flex items-start justify-between gap-2">
          <p className="text-xs font-semibold text-white leading-snug">{map.title}</p>
          <span className={`badge-${map.priority} text-xs px-1.5 py-0.5 rounded font-medium shrink-0`}>
            {map.priority}
          </span>
        </div>

        <p className="text-xs text-blue-400">{map.department}</p>

        <p className="text-xs text-slate-400 leading-relaxed line-clamp-2">{map.description}</p>

        {daysLeft !== null && (
          <p className={`text-xs font-medium ${daysLeft < 0 ? 'text-red-400' : daysLeft < 14 ? 'text-amber-400' : 'text-slate-400'}`}>
            {daysLeft < 0 ? `${Math.abs(daysLeft)}d overdue` : `${daysLeft}d remaining`}
          </p>
        )}

        <div className="flex gap-1.5 pt-1 flex-wrap">
          {map.status === 'pending' && (
            <button
              onClick={() => onStatusChange(map.id, 'in_progress')}
              className="text-xs px-2 py-1 bg-amber-600/30 hover:bg-amber-600/50 text-amber-300 rounded"
            >
              Start
            </button>
          )}
          {map.status === 'in_progress' && (
            <button
              onClick={() => setShowModal(true)}
              className="text-xs px-2 py-1 bg-emerald-600/30 hover:bg-emerald-600/50 text-emerald-300 rounded"
            >
              Submit Evidence
            </button>
          )}
          {map.status === 'overdue' && (
            <button
              onClick={() => onStatusChange(map.id, 'in_progress')}
              className="text-xs px-2 py-1 bg-red-600/30 hover:bg-red-600/50 text-red-300 rounded"
            >
              Resume
            </button>
          )}
        </div>
      </div>

      {showModal && (
        <ValidationModal
          map={map}
          onClose={() => setShowModal(false)}
          onValidate={onValidate}
        />
      )}
    </>
  )
}

export default function MapBoard({ maps, onStatusChange, onValidate }) {
  const [filter, setFilter] = useState('')

  const filtered = filter
    ? maps.filter(m => m.department === filter)
    : maps

  const departments = [...new Set(maps.map(m => m.department))].sort()

  return (
    <div className="space-y-4">
      <div className="flex items-center gap-4 flex-wrap">
        <h2 className="text-lg font-semibold text-white">Measurable Action Points</h2>
        <select
          value={filter}
          onChange={e => setFilter(e.target.value)}
          className="ml-auto bg-slate-800 border border-white/10 text-slate-200 text-xs rounded-lg px-3 py-1.5"
        >
          <option value="">All departments</option>
          {departments.map(d => <option key={d} value={d}>{d}</option>)}
        </select>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {COLUMNS.map(col => {
          const colMaps = filtered.filter(m => m.status === col.key)
          return (
            <div key={col.key} className="glass p-3 space-y-3">
              <div className={`flex items-center justify-between border-b pb-2 ${col.color}`}>
                <span className="text-sm font-semibold text-white">{col.label}</span>
                <span className="text-xs text-slate-400 bg-slate-700 px-2 py-0.5 rounded-full">{colMaps.length}</span>
              </div>
              <div className="space-y-2 max-h-[60vh] overflow-y-auto">
                {colMaps.length === 0 && (
                  <p className="text-xs text-slate-500 text-center py-4">No items</p>
                )}
                {colMaps.map(m => (
                  <MapCard
                    key={m.id}
                    map={m}
                    onStatusChange={onStatusChange}
                    onValidate={onValidate}
                  />
                ))}
              </div>
            </div>
          )
        })}
      </div>
    </div>
  )
}
