import React, { useMemo, useState } from 'react'
import Map, { ViewState } from 'react-map-gl'
import DeckGL from 'deck.gl'
import { ScatterplotLayer } from '@deck.gl/layers'

const MAPBOX_TOKEN = import.meta.env.VITE_MAPBOX_TOKEN
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export default function App() {
  const [points, setPoints] = useState<any[]>([])
  const [viewState, setViewState] = useState<ViewState>({
    latitude: 37.7749,
    longitude: -122.4194,
    zoom: 3
  })
  const [message, setMessage] = useState('What is near San Francisco?')
  const [answer, setAnswer] = useState('')

  const layers = useMemo(() => [
    new ScatterplotLayer({
      id: 'floats',
      data: points,
      getPosition: (d: any) => [d.longitude, d.latitude],
      getFillColor: [0, 128, 255],
      getRadius: 50000,
      pickable: true
    })
  ], [points])

  async function loadFloats() {
    const res = await fetch(`${API_URL}/data/floats`)
    const data = await res.json()
    setPoints(data)
  }

  async function sendMessage() {
    const res = await fetch(`${API_URL}/chat`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message })
    })
    const data = await res.json()
    setAnswer(data.answer)
  }

  return (
    <div style={{ display: 'grid', gridTemplateColumns: '2fr 1fr', height: '100vh' }}>
      <div>
        <DeckGL layers={layers} initialViewState={viewState} controller>
          <Map
            mapboxAccessToken={MAPBOX_TOKEN}
            mapStyle="mapbox://styles/mapbox/light-v11"
            onLoad={loadFloats}
          />
        </DeckGL>
      </div>
      <div style={{ padding: 16, display: 'flex', flexDirection: 'column', gap: 8 }}>
        <h2>FloatChat</h2>
        <textarea value={message} onChange={e => setMessage(e.target.value)} rows={6} />
        <button onClick={sendMessage}>Ask</button>
        <pre>{answer}</pre>
      </div>
    </div>
  )
}


