import { useState, useEffect, useCallback } from 'react'
import Header from './components/Header'
import RegulationFeed from './components/RegulationFeed'
import MapBoard from './components/MapBoard'
import DepartmentChart from './components/DepartmentChart'
import AgentLog from './components/AgentLog'
import StatsBar from './components/StatsBar'

const API = 'http://localhost:8000/api'

export default function App() {
  const [tab, setTab] = useState('dashboard')
  const [dashboard, setDashboard] = useState(null)
  const [regulations, setRegulations] = useState([])
  const [maps, setMaps] = useState([])
  const [loading, setLoading] = useState(false)

  const fetchAll = useCallback(async () => {
    try {
      const [d, r, m] = await Promise.all([
        fetch(`${API}/dashboard`).then(x => x.json()),
        fetch(`${API}/regulations`).then(x => x.json()),
        fetch(`${API}/maps`).then(x => x.json()),
      ])
      setDashboard(d)
      setRegulations(r)
      setMaps(m)
    } catch {/* backend not yet started */}
  }, [])

  useEffect(() => {
    fetchAll()
    const id = setInterval(fetchAll, 4000)
    return () => clearInterval(id)
  }, [fetchAll])

  const processRegulation = async (id) => {
    setLoading(true)
    await fetch(`${API}/regulations/${id}/process`, { method: 'POST' })
    setTimeout(fetchAll, 1000)
    setLoading(false)
  }

  const updateMapStatus = async (mapId, status) => {
    await fetch(`${API}/maps/${mapId}/status`, {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ status }),
    })
    fetchAll()
  }

  const validateMap = async (mapId, evidence) => {
    const res = await fetch(`${API}/maps/${mapId}/validate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ evidence }),
    })
    fetchAll()
    return res.json()
  }

  const tabs = [
    { id: 'dashboard', label: 'Dashboard' },
    { id: 'regulations', label: 'Regulations' },
    { id: 'maps', label: 'Action Points' },
    { id: 'logs', label: 'Agent Logs' },
  ]

  return (
    <div className="min-h-screen">
      <Header score={dashboard?.compliance_score} />

      {/* Tab nav */}
      <div className="border-b border-white/10 px-6">
        <div className="flex gap-1 max-w-7xl mx-auto">
          {tabs.map(t => (
            <button
              key={t.id}
              onClick={() => setTab(t.id)}
              className={`px-4 py-3 text-sm font-medium border-b-2 transition-colors ${
                tab === t.id
                  ? 'border-blue-400 text-blue-400'
                  : 'border-transparent text-slate-400 hover:text-slate-200'
              }`}
            >
              {t.label}
            </button>
          ))}
        </div>
      </div>

      <main className="max-w-7xl mx-auto p-6 space-y-6">
        {tab === 'dashboard' && dashboard && (
          <>
            <StatsBar data={dashboard} />
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              <DepartmentChart scores={dashboard.department_scores} />
              <AgentLog logs={dashboard.recent_logs} compact />
            </div>
          </>
        )}

        {tab === 'regulations' && (
          <RegulationFeed
            regulations={regulations}
            onProcess={processRegulation}
            loading={loading}
          />
        )}

        {tab === 'maps' && (
          <MapBoard
            maps={maps}
            onStatusChange={updateMapStatus}
            onValidate={validateMap}
          />
        )}

        {tab === 'logs' && dashboard && (
          <AgentLog logs={dashboard.recent_logs} />
        )}
      </main>
    </div>
  )
}
