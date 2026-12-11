import { useState } from 'react'
import { upload, getStats, runQuery } from './api.js'

function Table({ rows }) {
  if (!rows.length) return <p>No rows.</p>
  const cols = Object.keys(rows[0])
  return (
    <div className="scroll">
      <table>
        <thead><tr>{cols.map((c) => <th key={c}>{c}</th>)}</tr></thead>
        <tbody>{rows.map((r, i) => <tr key={i}>{cols.map((c) => <td key={c}>{r[c]}</td>)}</tr>)}</tbody>
      </table>
    </div>
  )
}

export default function App() {
  const [page, setPage] = useState('Dashboard')
  const [stats, setStats] = useState(null)
  const [sql, setSql] = useState('SELECT * FROM sales')
  const [result, setResult] = useState([])
  const [message, setMessage] = useState('')

  async function safely(task) {
    setMessage('Working…')
    try { await task(); setMessage('') } catch (e) { setMessage(e.message) }
  }

  const onFile = (e) => {
    const file = e.target.files[0]
    e.target.value = ''
    if (file) safely(async () => {
      setStats(null)
      setResult([])
      await upload(file)
      setStats(await getStats())
    })
  }

  return (
    <main>
      <h1>BusinessPulse</h1>
      <label className="upload">Upload CSV<input type="file" accept=".csv" onChange={onFile} hidden /></label>
      <p role="status">{message}</p>
      <nav>
        {['Dashboard', 'Errors', 'SQL'].map((p) => (
          <button key={p} aria-pressed={page === p} onClick={() => setPage(p)}>{p}</button>
        ))}
      </nav>

      {!stats && <p>Upload sales.csv to begin.</p>}

      {stats && page === 'Dashboard' && (
        <>
          <div className="cards">
            {Object.entries(stats.kpi).map(([k, v]) => (
              <div key={k}>{k}<strong>{Number(v || 0).toLocaleString('en-IN')}</strong></div>
            ))}
          </div>
          {stats.products.map((p) => (
            <div key={p.product}>
              {p.product}: ₹{p.revenue.toLocaleString('en-IN')}
              <div className="bar" style={{ width: `${(p.revenue / stats.products[0].revenue) * 100}%` }} />
            </div>
          ))}
        </>
      )}

      {stats && page === 'Errors' && <Table rows={stats.errors} />}

      {stats && page === 'SQL' && (
        <>
          <textarea rows="3" value={sql} onChange={(e) => setSql(e.target.value)} aria-label="SQL query" />
          <button onClick={() => safely(async () => setResult(await runQuery(sql)))}>Run query</button>
          <Table rows={result} />
        </>
      )}
    </main>
  )
}
