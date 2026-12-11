async function request(url, options) {
  const res = await fetch(url, options)
  const data = await res.json().catch(() => null)
  if (!res.ok) throw new Error(data?.detail || 'Backend is not reachable. Is uvicorn running?')
  return data
}

export function upload(file) {
  const body = new FormData()
  body.append('file', file)
  return request('/api/upload', { method: 'POST', body })
}

export const getStats = () => request('/api/stats')

export const runQuery = (sql) =>
  request('/api/query', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ sql }),
  })
