
import { useState } from 'react'
import { analyseRequest as analyseClientRequest } from './services/analysisApi'

const sampleResult = {
  confirmed: [
    {
      title: 'Build a responsive website',
      quote: '"We need a responsive website for our business."',
    },
    {
      title: 'Include a contact page',
      quote: '"The website should have a contact page."',
    },
  ],
  unclear: [
    {
      title: 'Modern design',
      quote: '"We want a modern and attractive design."',
    },
  ],
  missing: [
    'Target audience',
    'Project deadline',
    'Budget',
    'Required number of pages',
  ],
  vague: ['Modern', 'Attractive', 'User-friendly'],
  questions: [
    'Who is the target audience for this website?',
    'What is your expected project deadline?',
    'Do you have any reference websites or design preferences?',
    'What is the estimated project budget?',
  ],
  brief:
    'Create a responsive business website with a contact page. The design should be modern and attractive. Further clarification is needed about the target audience, timeline, budget and design references.',
  deliverables: [
    'Responsive website',
    'Contact page',
    'Modern visual design',
  ],
}

function App() {
  const [request, setRequest] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [brief, setBrief] = useState('')
  const [checked, setChecked] = useState([])

  async function handleAnalyse() {
    if (!request.trim()) {
      setError('Please enter a client project request first.')
      return
    }

    setError('')
    setLoading(true)
    setResult(null)
    setBrief('')
    setChecked([])

    try {
      const data = await analyseClientRequest(request)

      setResult(data)
      setBrief(data.brief || '')
    } catch (err) {
      console.error('Analysis API error:', err)

      // Demo mode until the FastAPI backend is connected.
      await new Promise(resolve => setTimeout(resolve, 900))

      setResult(sampleResult)
      setBrief(sampleResult.brief)
      setError(
        'Demo mode: Backend is not connected yet. Showing sample analysis.'
      )
    } finally {
      setLoading(false)
    }
  }

  function toggleDeliverable(item) {
    setChecked(previous =>
      previous.includes(item)
        ? previous.filter(value => value !== item)
        : [...previous, item]
    )
  }

  async function copyBrief() {
    try {
      await navigator.clipboard.writeText(brief)
      setError('')
      alert('Project brief copied successfully!')
    } catch {
      setError('Unable to copy. Please copy the brief manually.')
    }
  }

  // Download the edited project brief as a text file.
  function downloadBrief() {
    if (!brief.trim()) {
      setError('There is no project brief to download.')
      return
    }

    const blob = new Blob([brief], {
      type: 'text/plain;charset=utf-8',
    })

    const url = URL.createObjectURL(blob)
    const link = document.createElement('a')

    link.href = url
    link.download = 'BriefReady_Project_Brief.txt'

    document.body.appendChild(link)
    link.click()
    document.body.removeChild(link)

    URL.revokeObjectURL(url)
    setError('')
  }

  const Section = ({ title, children, color }) => (
    <section className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
      <h2 className={`mb-4 text-lg font-bold ${color}`}>
        {title}
      </h2>
      {children}
    </section>
  )

  return (
    <div className="min-h-screen bg-slate-50">

      {/* Header */}
      <header className="border-b border-slate-200 bg-white px-8 py-5">
        <div className="mx-auto flex max-w-7xl items-center justify-between">
          <div>
            <h1 className="text-2xl font-extrabold text-indigo-700">
              BriefReady
            </h1>
            <p className="text-sm text-slate-500">
              Turn unclear requests into clear project briefs.
            </p>
          </div>

          <span className="rounded-full bg-indigo-50 px-4 py-2 text-sm font-semibold text-indigo-700">
            Project Workspace
          </span>
        </div>
      </header>

      <main className="mx-auto max-w-7xl space-y-7 px-6 py-8">

        {/* Page heading */}
        <div>
          <h2 className="text-3xl font-bold text-slate-900">
            Client Request Analysis
          </h2>
          <p className="mt-2 text-slate-500">
            Understand client expectations before starting the project.
          </p>
        </div>

        {/* Request input */}
        <section className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
          <label className="mb-3 block font-bold text-slate-800">
            Client Project Request
          </label>

          <textarea
            value={request}
            onChange={e => setRequest(e.target.value)}
            placeholder="Paste the client's project request here..."
            className="min-h-44 w-full rounded-xl border border-slate-300 p-4 outline-none focus:border-indigo-500 focus:ring-2 focus:ring-indigo-100"
          />

          {error && (
            <p className="mt-3 text-sm text-amber-700">
              {error}
            </p>
          )}

          <button
            onClick={handleAnalyse}
            disabled={loading}
            className="mt-4 rounded-xl bg-indigo-600 px-6 py-3 font-semibold text-white transition hover:bg-indigo-700 disabled:cursor-not-allowed disabled:opacity-60"
          >
            {loading ? 'Analysing request...' : '✦ Analyse Request'}
          </button>
        </section>

        {/* Loading state */}
        {loading && (
          <div className="rounded-xl bg-indigo-50 p-5 text-center text-indigo-700">
            Analysing the client request. Please wait...
          </div>
        )}

        {/* Analysis results */}
        {result && !loading && (
          <>

            {/* Requirement sections */}
            <div className="grid gap-5 md:grid-cols-3">

              <Section
                title="✓ Confirmed Requirements"
                color="text-emerald-700"
              >
                {result.confirmed?.map((item, index) => (
                  <div
                    key={index}
                    className="mb-3 rounded-lg bg-emerald-50 p-3"
                  >
                    <p className="font-semibold text-slate-800">
                      {item.title}
                    </p>
                    <p className="mt-1 text-sm text-slate-600">
                      {item.quote}
                    </p>
                  </div>
                ))}
              </Section>

              <Section
                title="? Unclear Requirements"
                color="text-amber-700"
              >
                {result.unclear?.map((item, index) => (
                  <div
                    key={index}
                    className="mb-3 rounded-lg bg-amber-50 p-3"
                  >
                    <p className="font-semibold text-slate-800">
                      {item.title}
                    </p>
                    <p className="mt-1 text-sm text-slate-600">
                      {item.quote}
                    </p>
                  </div>
                ))}
              </Section>

              <Section
                title="! Missing Requirements"
                color="text-rose-700"
              >
                <ul className="list-inside list-disc space-y-3 text-sm text-slate-700">
                  {result.missing?.map((item, index) => (
                    <li key={index}>{item}</li>
                  ))}
                </ul>
              </Section>

            </div>

            {/* Vague terms */}
            <Section
              title="Vague Terms Detected"
              color="text-purple-700"
            >
              <div className="flex flex-wrap gap-2">
                {result.vague?.map((item, index) => (
                  <span
                    key={index}
                    className="rounded-full bg-purple-100 px-4 py-2 text-sm font-medium text-purple-700"
                  >
                    {item}
                  </span>
                ))}
              </div>
            </Section>

            {/* Editable brief */}
            <Section
              title="Editable Project Brief"
              color="text-indigo-700"
            >
              <textarea
                value={brief}
                onChange={e => setBrief(e.target.value)}
                placeholder="Your generated project brief will appear here..."
                className="min-h-36 w-full rounded-xl border border-slate-300 p-4 outline-none focus:border-indigo-500"
              />

              <div className="mt-3 flex flex-wrap gap-3">
                <button
                  onClick={copyBrief}
                  disabled={!brief.trim()}
                  className="rounded-xl bg-indigo-600 px-5 py-2.5 font-semibold text-white hover:bg-indigo-700 disabled:cursor-not-allowed disabled:opacity-50"
                >
                  Copy Brief
                </button>

                <button
                  onClick={downloadBrief}
                  disabled={!brief.trim()}
                  className="rounded-xl bg-emerald-600 px-5 py-2.5 font-semibold text-white hover:bg-emerald-700 disabled:cursor-not-allowed disabled:opacity-50"
                >
                  Download Brief
                </button>
              </div>
            </Section>

            {/* Deliverables */}
            <Section
              title="Deliverables Checklist"
              color="text-emerald-700"
            >
              <div className="space-y-3">
                {result.deliverables?.map((item, index) => (
                  <label
                    key={index}
                    className="flex items-center gap-3 text-slate-700"
                  >
                    <input
                      type="checkbox"
                      checked={checked.includes(item)}
                      onChange={() => toggleDeliverable(item)}
                      className="h-4 w-4 accent-indigo-600"
                    />
                    {item}
                  </label>
                ))}
              </div>
            </Section>

            {/* Clarification questions */}
            <Section
              title="Client Clarification Questions"
              color="text-amber-700"
            >
              <ol className="list-inside list-decimal space-y-3 text-slate-700">
                {result.questions?.map((question, index) => (
                  <li key={index}>{question}</li>
                ))}
              </ol>
            </Section>

          </>
        )}

        {/* Empty state */}
        {!result && !loading && (
          <div className="rounded-2xl border border-dashed border-slate-300 bg-white p-10 text-center">
            <p className="text-lg font-semibold text-slate-700">
              Your analysis will appear here.
            </p>
            <p className="mt-2 text-sm text-slate-500">
              Enter a client request above and click Analyse Request.
            </p>
          </div>
        )}

      </main>
    </div>
  )
}

export default App
