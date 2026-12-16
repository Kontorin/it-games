import { useEffect, useState } from 'react'

interface HealthResponse {
  status: string
  service?: string
}

export default function App() {
  const [health, setHealth] = useState<HealthResponse | null>(null)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    fetch('/api/health')
      .then((res) => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`)
        return res.json()
      })
      .then((data: HealthResponse) => setHealth(data))
      .catch((err: unknown) => {
        setError(err instanceof Error ? err.message : 'Backend unavailable')
      })
  }, [])

  return (
    <main className="container">
      <h1>Омскодоку: Пасьянс</h1>
      <p className="subtitle">Модуль Д • Команда № 13 • Каркас SPA</p>
      <section className="card">
        <h2>Статус Backend API</h2>
        {health && (
          <p className="ok">
            Подключено: <strong>{health.status}</strong> ({health.service})
          </p>
        )}
        {error && <p className="err">Ошибка подключения к /api/health: {error}</p>}
        {!health && !error && <p>Проверка соединения...</p>}
      </section>
    </main>
  )
}
