
import React, { useState } from 'react'
import axios from 'axios'

const API = import.meta.env.VITE_API_BASE || 'http://localhost:8000'

export default function App() {
  const [prompt, setPrompt] = useState('cute cartoon avatar, friendly smile')
  const [style, setStyle] = useState('cartoon')
  const [hair, setHair] = useState('')
  const [outfit, setOutfit] = useState('')
  const [palette, setPalette] = useState('')
  const [seed, setSeed] = useState<string>('')
  const [guidance, setGuidance] = useState(7)
  const [steps, setSteps] = useState(28)
  const [width, setWidth] = useState(768)
  const [height, setHeight] = useState(768)
  const [reference, setReference] = useState<File | null>(null)
  const [jobId, setJobId] = useState<string | null>(null)
  const [imageUrl, setImageUrl] = useState<string | null>(null)
  const [busy, setBusy] = useState(false)

  const submit = async () => {
    setBusy(true)
    setImageUrl(null)
    const form = new FormData()
    form.append('prompt', prompt)
    form.append('style', style)
    if (hair) form.append('hair', hair)
    if (outfit) form.append('outfit', outfit)
    if (palette) form.append('color_palette', palette)
    if (seed) form.append('seed', seed)
    form.append('guidance', String(guidance))
    form.append('steps', String(steps))
    form.append('width', String(width))
    form.append('height', String(height))
    if (reference) form.append('reference', reference)

    const res = await axios.post(`${API}/api/generate`, form)
    setJobId(res.data.id)
    poll(res.data.id)
  }

  const poll = async (id: string) => {
    const iv = setInterval(async () => {
      const res = await axios.get(`${API}/api/jobs/${id}`)
      if (res.data.status === 'succeeded') {
        clearInterval(iv)
        setBusy(false)
        setImageUrl(`${API}/media/${res.data.image_path.split('/').pop()}`)
      } else if (res.data.status === 'failed') {
        clearInterval(iv)
        setBusy(false)
        alert('Generation failed: ' + res.data.error)
      }
    }, 1500)
  }

  return (
    <div className="max-w-6xl mx-auto p-6 space-y-6">
      <header className="flex items-center justify-between">
        <h1 className="text-2xl font-bold">AvatarForge</h1>
        <a className="underline opacity-80 hover:opacity-100" href="https://example.com" target="_blank">Docs</a>
      </header>

      <section className="grid md:grid-cols-2 gap-6">
        <div className="space-y-4">
          <label className="block">
            <span className="text-sm opacity-80">Prompt</span>
            <textarea value={prompt} onChange={e=>setPrompt(e.target.value)} className="w-full bg-neutral-900 rounded p-3 h-28" />
          </label>
          <div className="grid grid-cols-2 gap-3">
            <label className="block">
              <span className="text-sm opacity-80">Style</span>
              <select value={style} onChange={e=>setStyle(e.target.value)} className="w-full bg-neutral-900 rounded p-2">
                <option value="cartoon">Cartoon</option>
                <option value="anime">Anime</option>
                <option value="pixar">Pixar-like</option>
              </select>
            </label>
            <label className="block">
              <span className="text-sm opacity-80">Seed (optional)</span>
              <input value={seed} onChange={e=>setSeed(e.target.value)} placeholder="random if empty" className="w-full bg-neutral-900 rounded p-2"/>
            </label>
          </div>
          <div className="grid grid-cols-3 gap-3">
            <label className="block">
              <span className="text-sm opacity-80">Hair</span>
              <input value={hair} onChange={e=>setHair(e.target.value)} className="w-full bg-neutral-900 rounded p-2"/>
            </label>
            <label className="block">
              <span className="text-sm opacity-80">Outfit</span>
              <input value={outfit} onChange={e=>setOutfit(e.target.value)} className="w-full bg-neutral-900 rounded p-2"/>
            </label>
            <label className="block">
              <span className="text-sm opacity-80">Color palette</span>
              <input value={palette} onChange={e=>setPalette(e.target.value)} className="w-full bg-neutral-900 rounded p-2"/>
            </label>
          </div>

          <div className="grid grid-cols-4 gap-3">
            <label className="block">
              <span className="text-sm opacity-80">Guidance</span>
              <input type="number" value={guidance} onChange={e=>setGuidance(Number(e.target.value))} className="w-full bg-neutral-900 rounded p-2"/>
            </label>
            <label className="block">
              <span className="text-sm opacity-80">Steps</span>
              <input type="number" value={steps} onChange={e=>setSteps(Number(e.target.value))} className="w-full bg-neutral-900 rounded p-2"/>
            </label>
            <label className="block">
              <span className="text-sm opacity-80">Width</span>
              <input type="number" value={width} onChange={e=>setWidth(Number(e.target.value))} className="w-full bg-neutral-900 rounded p-2"/>
            </label>
            <label className="block">
              <span className="text-sm opacity-80">Height</span>
              <input type="number" value={height} onChange={e=>setHeight(Number(e.target.value))} className="w-full bg-neutral-900 rounded p-2"/>
            </label>
          </div>

          <label className="block">
            <span className="text-sm opacity-80">Reference (optional)</span>
            <input type="file" onChange={e=>setReference(e.target.files?.[0] || null)} />
          </label>

          <button onClick={submit} disabled={busy} className="bg-white text-black rounded px-4 py-2 font-semibold disabled:opacity-50">
            {busy ? 'Generating...' : 'Generate Avatar'}
          </button>
        </div>

        <div className="rounded-lg border border-neutral-800 p-4 min-h-[400px] flex items-center justify-center">
          {imageUrl ? (
            <img src={imageUrl} className="max-w-full max-h-[480px] rounded shadow" />
          ) : (
            <div className="opacity-60">Your avatar will appear here.</div>
          )}
        </div>
      </section>
    </div>
  )
}
