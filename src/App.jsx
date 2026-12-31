
import { useState } from 'react'
import { analyseRequest as analyseClientRequest } from './services/analysisApi'

function Section({ title, subtitle, children, icon = '✦' }) {
  return (
    <section className="min-w-0 rounded-2xl border border-[#294338] bg-[#142720]/90 p-4 shadow-xl shadow-black/10 backdrop-blur-xl sm:p-5">
      <div className="mb-5 flex items-start gap-3">
        <span className="text-xl text-[#D7B98E]">{icon}</span>
        <div className="min-w-0">
          <h2 className="font-bold text-[#E9E5D8]">{title}</h2>
          {subtitle && (
            <p className="mt-1 text-xs leading-5 text-[#A8B6AC]">{subtitle}</p>
          )}
        </div>
      </div>
      {children}
    </section>
  )
}

function RequirementCard({ item, type }) {
  const style = type === 'confirmed'
    ? 'border-[#668B78]/30 bg-[#668B78]/5'
    : 'border-[#D7B98E]/30 bg-[#D7B98E]/5'

  return (
    <details className={`group min-w-0 rounded-xl border p-4 ${style}`}>
      <summary className="cursor-pointer list-none">
        <div className="flex items-start justify-between gap-3">
          <p className="min-w-0 break-words text-sm font-semibold leading-relaxed text-[#E9E5D8]">
            {item.title}
          </p>
          <span className="shrink-0 text-xs text-[#A8B6AC] transition group-open:rotate-180">
            ▼
          </span>
        </div>
        <p className="mt-2 text-xs text-[#A8B6AC]">
          View original evidence
        </p>
      </summary>

      <div className="mt-3 min-w-0 rounded-lg border border-[#294338] bg-[#0C1915] p-3">
        <p className="text-xs text-[#A8B6AC]">Original client quote</p>
        <p className="mt-2 break-words text-sm italic text-[#E9E5D8]">
          "{item.quote || 'No supporting quote available.'}"
        </p>
      </div>
    </details>
  )
}

function FlowNode({ number, title, description, status, accent = 'sage' }) {
  const colors = accent === 'champagne'
    ? {
        border: 'border-[#D7B98E]/40',
        icon: 'bg-[#D7B98E]/15 text-[#D7B98E]',
        status: 'text-[#D7B98E]',
      }
    : {
        border: 'border-[#668B78]/40',
        icon: 'bg-[#668B78]/15 text-[#B8D9C5]',
        status: 'text-[#B8D9C5]',
      }

  return (
    <div className={`flex min-h-36 min-w-0 flex-col rounded-2xl border ${colors.border} bg-[#142720]/90 p-4 transition hover:-translate-y-1 hover:bg-[#1B342A]`}>
      <div className="mb-3 flex items-center justify-between">
        <span className={`flex h-9 w-9 items-center justify-center rounded-xl text-sm font-extrabold ${colors.icon}`}>
          {number}
        </span>
        <span className="text-xs text-[#B8D9C5]">✓</span>
      </div>

      <h3 className="text-sm font-bold text-[#E9E5D8]">{title}</h3>

      <p className="mt-2 text-xs leading-5 text-[#A8B6AC]">
        {description}
      </p>

      <div className={`mt-auto pt-3 text-[10px] font-bold uppercase tracking-wider ${colors.status}`}>
        {status}
      </div>
    </div>
  )
}

function getQuestionPriority(question) {
  const criticalKeywords = [
    'budget',
    'deadline',
    'timeline',
    'payment gateway',
    'payment provider',
    'technology',
    'framework',
    'hosting',
    'authentication',
    'verification',
  ]

  const normalized = question.toLowerCase()

  return criticalKeywords.some(keyword => normalized.includes(keyword))
    ? 'Critical'
    : 'Important'
}

function App() {
  const [request, setRequest] = useState('')
  const [submittedRequest, setSubmittedRequest] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [brief, setBrief] = useState('')
  const [checked, setChecked] = useState([])

  const sampleRequests = [
    {
      title: 'Vague Website',
      text: 'I need a modern, attractive and user-friendly website for my business. It should be professional, fast and have a beautiful design.',
    },
    {
      title: 'E-commerce Website',
      text: 'I need an e-commerce website for college students. It should include product listings, shopping cart, online payments and order tracking. Use React and Tailwind CSS. Budget is ₹50,000 and deadline is 30 days.',
    },
    {
      title: 'Contradictory Request',
      text: 'I need a bakery website with online ordering and payment. However, the website must not accept online orders or payments. Use React and Tailwind CSS.',
    },
  ]

  async function handleAnalyse() {
    const cleanedRequest = request.trim()

    if (!cleanedRequest) {
      setError('Please enter a client project request first.')
      return
    }

    if (cleanedRequest.length < 20) {
      setError('Please enter at least 20 characters.')
      return
    }

    if (cleanedRequest.length > 10000) {
      setError('Request cannot exceed 10,000 characters.')
      return
    }

    setError('')
    setSubmittedRequest(cleanedRequest)
    setLoading(true)
    setResult(null)
    setBrief('')
    setChecked([])

    try {
      const data = await analyseClientRequest(cleanedRequest)
      setResult(data)
      setBrief(data.brief || '')
    } catch (err) {
      console.error('Analysis API error:', err)
      setError(
        err.message || 'Unable to analyse the request. Please try again.'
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
      window.alert('Project brief copied successfully!')
    } catch {
      setError('Unable to copy. Please copy the brief manually.')
    }
  }

  function downloadBrief(format) {
    if (!brief.trim()) {
      setError('There is no project brief to download.')
      return
    }

    const isMarkdown = format === 'md'
    const blob = new Blob([brief], {
      type: isMarkdown
        ? 'text/markdown;charset=utf-8'
        : 'text/plain;charset=utf-8',
    })

    const url = URL.createObjectURL(blob)
    const link = document.createElement('a')

    link.href = url
    link.download = isMarkdown
      ? 'BriefReady_Project_Brief.md'
      : 'BriefReady_Project_Brief.txt'

    document.body.appendChild(link)
    link.click()
    document.body.removeChild(link)
    URL.revokeObjectURL(url)
    setError('')
  }

  const confirmedCount = result?.confirmed?.length || 0
  const unclearCount = result?.unclear?.length || 0
  const missingCount = result?.missing?.length || 0
  const totalDeliverables = result?.deliverables?.length || 0

  const totalRequirements =
    confirmedCount + unclearCount + missingCount

  const readiness = totalRequirements
    ? Math.round((confirmedCount / totalRequirements) * 100)
    : 0

  const progress = totalDeliverables
    ? Math.round((checked.length / totalDeliverables) * 100)
    : 0

  return (
    <div className="relative min-h-screen overflow-x-hidden bg-[#0C1915] text-[#E9E5D8]">

      {/* Background */}
      <div className="pointer-events-none fixed inset-0 overflow-hidden">
        <div className="absolute -left-40 -top-40 h-96 w-96 rounded-full bg-[#668B78]/10 blur-[120px]" />
        <div className="absolute -right-40 top-60 h-96 w-96 rounded-full bg-[#D7B98E]/10 blur-[120px]" />
        <div className="absolute bottom-0 left-1/3 h-80 w-80 rounded-full bg-[#668B78]/10 blur-[120px]" />
      </div>

      {/* Header */}
      <header className="relative border-b border-[#294338] bg-[#0C1915]/90 backdrop-blur-xl">
        <div className="mx-auto flex max-w-7xl flex-wrap items-center justify-between gap-3 px-4 py-4 sm:gap-4 sm:px-6 sm:py-5">
          <div className="flex min-w-0 items-center gap-3">
            <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-gradient-to-br from-[#668B78] to-[#294338] text-xl font-black text-white shadow-lg sm:h-11 sm:w-11">
              B
            </div>
            <div className="min-w-0">
              <h1 className="text-xl font-extrabold tracking-tight text-[#E9E5D8] sm:text-2xl">
                BriefReady
              </h1>
              <p className="text-[10px] text-[#A8B6AC] sm:text-xs">
                Intelligent Project Planning Workspace
              </p>
            </div>
          </div>

          <div className="flex items-center gap-2 rounded-full border border-[#668B78]/30 bg-[#668B78]/10 px-3 py-2 sm:px-4">
            <span className="h-2 w-2 shrink-0 rounded-full bg-[#B8D9C5]" />
            <span className="text-[10px] font-semibold text-[#B8D9C5] sm:text-xs">
              AI Workspace
            </span>
          </div>
        </div>
      </header>

      <main className="relative mx-auto max-w-7xl space-y-6 px-4 py-6 sm:space-y-8 sm:px-5 sm:py-10">

        {/* Introduction */}
        <div className="max-w-3xl">
          <p className="mb-3 text-[10px] font-bold uppercase tracking-[0.2em] text-[#D7B98E] sm:text-xs sm:tracking-[0.25em]">
            AI-powered requirement intelligence
          </p>

          <h2 className="text-2xl font-extrabold leading-tight tracking-tight text-[#E9E5D8] sm:text-3xl md:text-4xl">
            From unclear ideas to
            <span className="bg-gradient-to-r from-[#B8D9C5] to-[#D7B98E] bg-clip-text text-transparent">
              {' '}clear project plans.
            </span>
          </h2>

          <p className="mt-4 max-w-2xl text-sm leading-7 text-[#A8B6AC] md:text-base">
            Analyse client requests, identify missing information and
            create structured project briefs before development begins.
          </p>
        </div>

        {/* Request input */}
        <section className="min-w-0 rounded-2xl border border-[#294338] bg-[#142720]/90 p-4 shadow-2xl sm:p-6 md:p-8">
          <div className="mb-5 flex items-start justify-between gap-3">
            <div className="min-w-0">
              <h3 className="text-base font-bold text-[#E9E5D8] sm:text-lg">
                Client Project Request
              </h3>
              <p className="mt-1 text-xs text-[#A8B6AC]">
                Paste the original client message below.
              </p>
            </div>

            <span className="shrink-0 rounded-lg border border-[#D7B98E]/30 bg-[#D7B98E]/10 px-2 py-2 text-[10px] font-semibold text-[#D7B98E] sm:px-3 sm:text-xs">
              STEP 01
            </span>
          </div>

          <p className="mb-4 rounded-lg border border-[#D7B98E]/20 bg-[#D7B98E]/5 p-3 text-xs leading-6 text-[#A8B6AC]">
            Your request is sent to Google Gemini for AI-powered analysis.
            Avoid entering sensitive or confidential information.
          </p>

          {/* Sample requests */}
          <div className="mb-4">
            <p className="mb-2 text-xs font-semibold text-[#A8B6AC]">
              Try a sample request:
            </p>

            <div className="flex flex-wrap gap-2">
              {sampleRequests.map(sample => (
                <button
                  key={sample.title}
                  type="button"
                  onClick={() => {
                    setRequest(sample.text)
                    setSubmittedRequest('')
                    setError('')
                    setResult(null)
                    setBrief('')
                    setChecked([])
                  }}
                  className="rounded-lg border border-[#668B78]/40 bg-[#668B78]/10 px-3 py-2 text-xs font-semibold text-[#B8D9C5] transition hover:bg-[#668B78]/20"
                >
                  {sample.title}
                </button>
              ))}
            </div>
          </div>

          <textarea
            value={request}
            onChange={e => {
              setRequest(e.target.value)
              setError('')
            }}
            maxLength={10000}
            placeholder="Example: I need an e-commerce website for college students..."
            className="min-h-40 w-full resize-y rounded-xl border border-[#294338] bg-[#0C1915] p-3 text-sm leading-7 text-[#E9E5D8] outline-none transition placeholder:text-[#718078] focus:border-[#668B78] focus:ring-4 focus:ring-[#668B78]/10 sm:min-h-44 sm:p-5"
          />

          <div className="mt-2 flex flex-wrap justify-between gap-2 text-xs text-[#A8B6AC]">
            <span>Minimum 20 characters required</span>
            <span>{request.length}/10,000</span>
          </div>

          {error && (
            <p className="mt-3 break-words rounded-lg border border-rose-400/30 bg-rose-400/10 p-3 text-sm text-rose-300">
              {error}
            </p>
          )}

          <button
            onClick={handleAnalyse}
            disabled={loading}
            className="mt-5 w-full rounded-xl bg-[#668B78] px-6 py-4 text-sm font-bold text-white transition hover:brightness-110 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {loading ? 'Analysing...' : 'Analyse Project Request →'}
          </button>
        </section>

        {/* Loading */}
        {loading && (
          <div className="rounded-xl border border-[#668B78]/30 bg-[#668B78]/5 p-6 text-center">
            <div className="mx-auto mb-3 h-8 w-8 animate-spin rounded-full border-2 border-[#668B78]/20 border-t-[#B8D9C5]" />
            <p className="font-semibold text-[#B8D9C5]">
              Analysing your project request...
            </p>
            <p className="mt-2 text-xs text-[#A8B6AC]">
              Identifying requirements and preparing your project brief.
            </p>
          </div>
        )}

        {/* Results */}
        {result && !loading && (
          <div className="min-w-0 space-y-7">

            {/* Side-by-side request and analysis */}
            <div className="grid min-w-0 grid-cols-1 gap-4 lg:grid-cols-2 lg:gap-5">

              {/* Left: Original request */}
              <section className="min-w-0 rounded-2xl border border-[#294338] bg-[#142720]/90 p-4 sm:p-5">
                <h3 className="mb-3 text-lg font-bold text-[#E9E5D8]">
                  Original Client Request
                </h3>
                <p className="whitespace-pre-wrap break-words text-sm leading-7 text-[#B8C5BB]">
                  {submittedRequest}
                </p>
              </section>

              {/* Right: Actual analysis counts */}
              <section className="min-w-0 rounded-2xl border border-[#294338] bg-[#142720]/90 p-4 sm:p-5">
                <h3 className="mb-3 text-lg font-bold text-[#E9E5D8]">
                  BriefReady Analysis
                </h3>

                <p className="mb-5 text-sm leading-7 text-[#B8C5BB]">
                  AI-identified requirements from the submitted client request.
                </p>

                <div className="grid grid-cols-3 gap-2 sm:gap-3">
                  <div className="min-w-0 rounded-xl border border-[#668B78]/30 bg-[#0C1915]/70 p-2 sm:p-3">
                    <p className="text-xl font-bold text-[#B8D9C5] sm:text-2xl">
                      {confirmedCount}
                    </p>
                    <p className="mt-1 break-words text-[10px] text-[#A8B6AC] sm:text-xs">
                      Confirmed
                    </p>
                  </div>

                  <div className="min-w-0 rounded-xl border border-[#D7B98E]/30 bg-[#0C1915]/70 p-2 sm:p-3">
                    <p className="text-xl font-bold text-[#D7B98E] sm:text-2xl">
                      {unclearCount}
                    </p>
                    <p className="mt-1 break-words text-[10px] text-[#A8B6AC] sm:text-xs">
                      Unclear
                    </p>
                  </div>

                  <div className="min-w-0 rounded-xl border border-rose-400/30 bg-[#0C1915]/70 p-2 sm:p-3">
                    <p className="text-xl font-bold text-rose-300 sm:text-2xl">
                      {missingCount}
                    </p>
                    <p className="mt-1 break-words text-[10px] text-[#A8B6AC] sm:text-xs">
                      Missing
                    </p>
                  </div>
                </div>
              </section>
            </div>

            {/* Summary */}
            <section className="rounded-2xl border border-[#294338] bg-[#142720]/90 p-4 sm:p-6">
              <p className="text-xs font-bold uppercase tracking-widest text-[#D7B98E]">
                Analysis overview
              </p>
              <h3 className="mt-2 text-xl font-bold text-[#E9E5D8]">
                Your requirement snapshot
              </h3>

              <div className="mt-5 grid grid-cols-1 gap-3 sm:grid-cols-3">
                {[
                  {
                    count: confirmedCount,
                    title: 'Confirmed',
                    description: 'Explicit requirements',
                    color: 'text-[#B8D9C5]',
                    border: 'border-[#668B78]/30',
                  },
                  {
                    count: unclearCount,
                    title: 'Unclear',
                    description: 'Need clarification',
                    color: 'text-[#D7B98E]',
                    border: 'border-[#D7B98E]/30',
                  },
                  {
                    count: missingCount,
                    title: 'Missing',
                    description: 'Information not provided',
                    color: 'text-rose-300',
                    border: 'border-rose-400/30',
                  },
                ].map(item => (
                  <div
                    key={item.title}
                    className={`rounded-xl border ${item.border} bg-[#0C1915]/70 p-4 sm:p-5`}
                  >
                    <p className={`text-3xl font-extrabold ${item.color}`}>
                      {item.count}
                    </p>
                    <p className="mt-2 text-sm font-semibold">
                      {item.title}
                    </p>
                    <p className="mt-1 text-xs text-[#A8B6AC]">
                      {item.description}
                    </p>
                  </div>
                ))}
              </div>
            </section>

            {/* Readiness */}
            <Section
              title="Project Readiness"
              subtitle="How much of the initial requirement information is confirmed?"
              icon="◈"
            >
              <div className="flex flex-wrap items-center justify-between gap-4">
                <div>
                  <p className="text-4xl font-extrabold text-[#B8D9C5]">
                    {readiness}%
                  </p>
                  <p className="mt-2 text-xs text-[#A8B6AC]">
                    Requirement completeness
                  </p>
                </div>
                <span className="rounded-full border border-[#D7B98E]/30 bg-[#D7B98E]/10 px-3 py-2 text-center text-xs font-semibold text-[#D7B98E] sm:px-4">
                  {readiness >= 80
                    ? 'High completeness'
                    : readiness >= 50
                      ? 'Partially defined'
                      : 'More information needed'}
                </span>
              </div>

              <div className="mt-5 h-3 overflow-hidden rounded-full bg-[#0C1915]">
                <div
                  className="h-full rounded-full bg-gradient-to-r from-[#668B78] to-[#D7B98E] transition-all duration-500"
                  style={{ width: `${readiness}%` }}
                />
              </div>

              <p className="mt-3 text-xs leading-5 text-[#A8B6AC]">
                Calculated from confirmed, unclear and missing requirement
                items. This is an informational completeness indicator,
                not approval to begin development.
              </p>
            </Section>

            {/* Workflow */}
            <Section
              title="Project Requirement Flow"
              subtitle="From the original client request to a structured project brief."
              icon="✧"
            >
              <div className="mb-5">
                <p className="text-sm font-semibold text-[#E9E5D8]">
                  Analysis workflow
                </p>
                <p className="mt-1 text-xs leading-5 text-[#A8B6AC]">
                  Initial analysis has been completed. Client clarification may still be required.
                </p>
              </div>

              <div className="grid grid-cols-1 items-center gap-2 md:grid-cols-[1fr_auto_1fr_auto_1fr_auto_1fr_auto_1fr]">
                <FlowNode
                  number="01"
                  title="Client Request"
                  description="Original project description received."
                  status="Request received"
                />

                <div className="flex justify-center text-xl text-[#D7B98E]">
                  ➜
                </div>

                <FlowNode
                  number="02"
                  title="AI Analysis"
                  description="Gemini analyses the client's message."
                  status="AI processed"
                />

                <div className="flex justify-center text-xl text-[#D7B98E]">
                  ➜
                </div>

                <FlowNode
                  number="03"
                  title="Classification"
                  description="Requirements grouped by their clarity."
                  status="Requirements identified"
                />

                <div className="flex justify-center text-xl text-[#D7B98E]">
                  ➜
                </div>

                <FlowNode
                  number="04"
                  title="Clarification"
                  description="Questions prepared for the client."
                  status="Awaiting responses"
                  accent="champagne"
                />

                <div className="flex justify-center text-xl text-[#D7B98E]">
                  ➜
                </div>

                <FlowNode
                  number="05"
                  title="Project Brief"
                  description="Editable draft project scope."
                  status="Draft generated"
                  accent="champagne"
                />
              </div>

              <div className="mt-5 rounded-xl border border-[#294338] bg-[#0C1915] p-4">
                <p className="text-sm font-semibold text-[#E9E5D8]">
                  ✦ From uncertainty to clarity
                </p>
                <p className="mt-1 text-xs leading-5 text-[#A8B6AC]">
                  BriefReady organises the client's request, highlights
                  missing information and prepares an editable project brief.
                  Client responses are still required to resolve outstanding questions.
                </p>
              </div>
            </Section>

            {/* Requirement cards */}
            <div className="grid min-w-0 grid-cols-1 gap-4 lg:grid-cols-3 lg:gap-5">
              <Section
                title="Confirmed Requirements"
                subtitle="Explicitly mentioned by the client"
                icon="✓"
              >
                <div className="space-y-3">
                  {result.confirmed?.length ? (
                    result.confirmed.map((item, index) => (
                      <RequirementCard
                        key={index}
                        item={item}
                        type="confirmed"
                      />
                    ))
                  ) : (
                    <p className="text-sm text-[#A8B6AC]">
                      No confirmed requirements identified.
                    </p>
                  )}
                </div>
              </Section>

              <Section
                title="Unclear Requirements"
                subtitle="Details that need further explanation"
                icon="?"
              >
                <div className="space-y-3">
                  {result.unclear?.length ? (
                    result.unclear.map((item, index) => (
                      <RequirementCard
                        key={index}
                        item={item}
                        type="unclear"
                      />
                    ))
                  ) : (
                    <p className="text-sm text-[#A8B6AC]">
                      No unclear requirements identified.
                    </p>
                  )}
                </div>
              </Section>

              <Section
                title="Missing Information"
                subtitle="Information not found in the request"
                icon="!"
              >
                <div className="space-y-3">
                  {result.missing?.length ? (
                    result.missing.map((item, index) => (
                      <div
                        key={index}
                        className="flex min-w-0 items-start gap-3 rounded-xl border border-rose-400/20 bg-rose-400/5 p-3"
                      >
                        <span className="mt-0.5 shrink-0 text-rose-300">●</span>
                        <p className="break-words text-sm text-[#E9E5D8]">{item}</p>
                      </div>
                    ))
                  ) : (
                    <p className="text-sm text-[#A8B6AC]">
                      No missing information identified.
                    </p>
                  )}
                </div>
              </Section>
            </div>

            {/* Vague terms */}
            <Section
              title="Vague Terms Detected"
              subtitle="Words that may need more precise definitions"
              icon="◈"
            >
              {result.vague?.length ? (
                <div className="flex flex-wrap gap-2">
                  {result.vague.map((item, index) => (
                    <span
                      key={index}
                      className="max-w-full break-words rounded-full border border-[#D7B98E]/30 bg-[#D7B98E]/10 px-4 py-2 text-xs font-semibold text-[#D7B98E]"
                    >
                      {item}
                    </span>
                  ))}
                </div>
              ) : (
                <p className="text-sm text-[#A8B6AC]">
                  No specific vague terms detected.
                </p>
              )}
            </Section>

            {/* Clarification */}
            <Section
              title="Client Clarification"
              subtitle="Questions to resolve missing and unclear details"
              icon="?"
            >
              {result.questions?.length ? (
                <div className="space-y-3">
                  {result.questions.map((question, index) => {
                    const priority = getQuestionPriority(question)
                    const critical = priority === 'Critical'

                    return (
                      <div
                        key={index}
                        className="flex min-w-0 gap-3 rounded-xl border border-[#294338] bg-[#0C1915]/70 p-3 sm:gap-4 sm:p-4"
                      >
                        <span className="flex h-7 w-7 shrink-0 items-center justify-center rounded-lg bg-[#D7B98E]/10 text-xs font-bold text-[#D7B98E]">
                          {String(index + 1).padStart(2, '0')}
                        </span>

                        <div className="min-w-0 flex-1">
                          <div className="mb-2">
                            <span className={`rounded-full px-2.5 py-1 text-[10px] font-bold uppercase ${
                              critical
                                ? 'bg-rose-400/10 text-rose-300'
                                : 'bg-[#D7B98E]/10 text-[#D7B98E]'
                            }`}>
                              {priority}
                            </span>
                          </div>
                          <p className="break-words text-sm leading-6 text-[#E9E5D8]">
                            {question}
                          </p>
                        </div>
                      </div>
                    )
                  })}
                </div>
              ) : (
                <p className="text-sm text-[#A8B6AC]">
                  No clarification questions generated.
                </p>
              )}
            </Section>

            {/* Editable brief */}
            <Section
              title="Editable Project Brief"
              subtitle="Review, modify and export your generated project brief."
              icon="▤"
            >
              <textarea
                value={brief}
                onChange={e => setBrief(e.target.value)}
                placeholder="Your generated project brief will appear here..."
                className="min-h-64 w-full rounded-xl border border-[#294338] bg-[#0C1915] p-3 text-sm leading-7 text-[#E9E5D8] outline-none transition focus:border-[#668B78] focus:ring-4 focus:ring-[#668B78]/10 sm:p-5"
              />

              <div className="mt-4 flex flex-col gap-3 sm:flex-row sm:flex-wrap">
                <button
                  onClick={copyBrief}
                  disabled={!brief.trim()}
                  className="w-full rounded-xl bg-[#668B78] px-5 py-3 text-sm font-bold text-white transition hover:brightness-110 disabled:opacity-40 sm:w-auto"
                >
                  Copy Brief
                </button>

                <button
                  onClick={() => downloadBrief('txt')}
                  disabled={!brief.trim()}
                  className="w-full rounded-xl border border-[#668B78]/40 bg-[#668B78]/10 px-5 py-3 text-sm font-bold text-[#B8D9C5] transition hover:bg-[#668B78]/20 disabled:opacity-40 sm:w-auto"
                >
                  Download TXT ↓
                </button>

                <button
                  onClick={() => downloadBrief('md')}
                  disabled={!brief.trim()}
                  className="w-full rounded-xl border border-[#D7B98E]/40 bg-[#D7B98E]/10 px-5 py-3 text-sm font-bold text-[#D7B98E] transition hover:bg-[#D7B98E]/20 disabled:opacity-40 sm:w-auto"
                >
                  Export Markdown ↓
                </button>
              </div>
            </Section>

            {/* Deliverables */}
            <Section
              title="Deliverables Checklist"
              subtitle="Track the project deliverables and completion status."
              icon="✓"
            >
              <div className="mb-5">
                <div className="mb-2 flex justify-between text-xs">
                  <span className="text-[#A8B6AC]">Completion progress</span>
                  <span className="font-bold text-[#B8D9C5]">
                    {progress}%
                  </span>
                </div>

                <div className="h-2 overflow-hidden rounded-full bg-[#0C1915]">
                  <div
                    className="h-full rounded-full bg-gradient-to-r from-[#668B78] to-[#B8D9C5] transition-all duration-300"
                    style={{ width: `${progress}%` }}
                  />
                </div>
              </div>

              <div className="space-y-3">
                {result.deliverables?.map((item, index) => (
                  <label
                    key={index}
                    className="flex min-w-0 cursor-pointer items-start gap-3 rounded-xl border border-[#294338] bg-[#0C1915]/70 p-3 transition hover:border-[#668B78]/40 sm:p-4"
                  >
                    <input
                      type="checkbox"
                      checked={checked.includes(item)}
                      onChange={() => toggleDeliverable(item)}
                      className="mt-1 h-4 w-4 shrink-0 accent-[#668B78]"
                    />

                    <span className={`min-w-0 break-words text-sm leading-6 ${
                      checked.includes(item)
                        ? 'text-[#718078] line-through'
                        : 'text-[#E9E5D8]'
                    }`}>
                      {item}
                    </span>
                  </label>
                ))}
              </div>

              <p className="mt-4 text-xs text-[#A8B6AC]">
                {checked.length} of {totalDeliverables} deliverables completed.
              </p>
            </Section>
          </div>
        )}

        {/* Empty state */}
        {!result && !loading && !error && (
          <div className="rounded-2xl border border-dashed border-[#294338] bg-[#142720]/50 px-4 py-12 text-center sm:px-6 sm:py-16">
            <div className="mx-auto mb-5 flex h-16 w-16 items-center justify-center rounded-2xl border border-[#668B78]/30 bg-[#668B78]/10 text-3xl text-[#B8D9C5]">
              ✧
            </div>
            <h3 className="text-lg font-bold text-[#E9E5D8] sm:text-xl">
              Your project intelligence starts here.
            </h3>
            <p className="mx-auto mt-3 max-w-md text-sm leading-6 text-[#A8B6AC]">
              Submit a client request to discover confirmed requirements,
              unclear details, missing information and actionable next steps.
            </p>
          </div>
        )}

        {/* Footer */}
        <footer className="border-t border-[#294338] px-2 py-6 text-center">
          <p className="text-xs text-[#A8B6AC]">
            BriefReady · AI-powered Project Clarification Assistant
          </p>
        </footer>
      </main>
    </div>
  )
}

export default App
