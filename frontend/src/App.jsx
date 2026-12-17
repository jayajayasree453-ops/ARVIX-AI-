
import { useEffect, useState } from 'react'
import './App.css'

const API = 'http://127.0.0.1:8000'

function App() {
  const [messages, setMessages] = useState([
    {
      role: 'assistant',
      text: "Hello Jaya! I'm ARVIX AI, your personal desktop assistant. How can I help you today?"
    }
  ])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [status, setStatus] = useState('Checking...')
  const [memories, setMemories] = useState([])
  const [memoryKey, setMemoryKey] = useState('')
  const [memoryValue, setMemoryValue] = useState('')
  const [notice, setNotice] = useState('')

  useEffect(() => {
    checkStatus()
    loadMemories()
  }, [])

  async function checkStatus() {
    try {
      const response = await fetch(`${API}/health`)
      if (!response.ok) throw new Error('Offline')
      setStatus('Online')
    } catch {
      setStatus('Offline')
    }
  }

  async function loadMemories() {
    try {
      const response = await fetch(`${API}/memory`)
      const data = await response.json()
      setMemories(data.memories || [])
    } catch {
      setMemories([])
    }
  }

  async function sendMessage(event) {
    event?.preventDefault()
    const message = input.trim()
    if (!message || loading) return

    setMessages(prev => [...prev, { role: 'user', text: message }])
    setInput('')
    setLoading(true)

    try {
      const params = new URLSearchParams({ message })
      const response = await fetch(`${API}/chat?${params}`, {
        method: 'POST'
      })
      const data = await response.json()
      if (!response.ok) throw new Error(data.detail || 'Request failed')

      setMessages(prev => [
        ...prev,
        { role: 'assistant', text: data.response || 'No response received.' }
      ])
    } catch (error) {
      setMessages(prev => [
        ...prev,
        { role: 'assistant', text: `Connection error: ${error.message}` }
      ])
    } finally {
      setLoading(false)
    }
  }

  

async function startListening() {
  setNotice('Listening... Please speak.');

  try {
    const response = await fetch(`${API}/voice/listen`, {
      method: 'POST'
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error('Voice request failed');
    }

    // Display close confirmation
    if (data.action === 'confirmation_required') {
      setNotice(data.result || 'Do you want to close this application? Say Yes or No.');
      return;
    }

    // Close completed
    if (data.action === 'application_close') {
      setNotice(data.result || 'Close command processed.');
      return;
    }

    // User cancelled
    if (data.action === 'cancelled') {
      setNotice(data.result || 'Close action cancelled.');
      return;
    }

    // Application opened
    if (data.action === 'application_open') {
      setNotice(data.result || 'Application opened.');
      return;
    }

    // Normal voice input
    if (data.action === 'chat') {
      setInput(data.recognized_text || '');
      setNotice('Voice recognized. Press Send to continue.');
      return;
    }

    setNotice(data.result || 'Voice command processed.');

  } catch (error) {
    setNotice('Could not connect to voice service.');
  }
}

  async function openApplication(appName) {
    try {
      const params = new URLSearchParams({ app_name: appName })
      const response = await fetch(`${API}/automation/open?${params}`, {
        method: 'POST'
      })
      const data = await response.json()
      setNotice(data.result || 'Application request completed.')
    } catch {
      setNotice('Could not connect to the backend.')
    }
  }

  async function saveMemory(event) {
    event.preventDefault()
    if (!memoryKey.trim() || !memoryValue.trim()) return

    try {
      const params = new URLSearchParams({
        key: memoryKey,
        value: memoryValue
      })
      const response = await fetch(`${API}/memory/save?${params}`, {
        method: 'POST'
      })
      const data = await response.json()
      if (!response.ok) throw new Error('Save failed')

      setNotice(data.result || 'Memory saved.')
      setMemoryKey('')
      setMemoryValue('')
      loadMemories()
    } catch {
      setNotice('Unable to save memory.')
    }
  }

  async function speakMessage(text) {
    try {
      const params = new URLSearchParams({ message: text })
      await fetch(`${API}/voice/speak?${params}`, { method: 'POST' })
    } catch {
      setNotice('Voice service unavailable.')
    }
  }

  return (
    <main className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">A</div>
          <div>
            <h2>ARVIX<span> AI</span></h2>
            <p>PERSONAL ASSISTANT</p>
          </div>
        </div>

        <div className="side-label">WORKSPACE</div>
        <div className="nav-item active">✧ <span>AI Assistant</span></div>
        <div className="nav-item">◉ <span>Voice Control</span></div>
        <div className="nav-item">⌘ <span>PC Automation</span></div>
        <div className="nav-item">▤ <span>Personal Memory</span></div>

        <div className="sidebar-bottom">
          <div className="mini-status">
            <span className={`status-dot ${status === 'Online' ? 'online' : ''}`} />
            <span>System {status}</span>
          </div>
          <p>ARVIX AI v1.0.0</p>
        </div>
      </aside>

      <section className="main-area">
        <header className="topbar">
          <div>
            <p className="eyebrow">YOUR PERSONAL AI SPACE</p>
            <h1>Welcome back, Jaya <span>✦</span></h1>
          </div>
          <div className="top-status">
            <span className={`status-dot ${status === 'Online' ? 'online' : ''}`} />
            {status}
          </div>
        </header>

        <section className="hero-card">
          <div className="hero-content">
            <p className="eyebrow">INTELLIGENCE. SIMPLICITY. CONTROL.</p>
            <h2>Your world,<br />powered by <span>ARVIX AI.</span></h2>
            <p className="hero-description">
              Your personal assistant for conversations, voice commands
              and everyday desktop tasks.
            </p>
            <div className="hero-tag"><span /> LOCAL AI · OLLAMA</div>
          </div>
          <div className="orb-wrap">
            <div className="orb-ring ring-one" />
            <div className="orb-ring ring-two" />
            <div className="orb">A</div>
            <span className="orb-spark spark-one">✦</span>
            <span className="orb-spark spark-two">✧</span>
          </div>
        </section>

        <div className="dashboard-grid">
          <section className="panel chat-panel">
            <div className="panel-heading">
              <div>
                <p className="eyebrow">AI CONVERSATION</p>
                <h2>Chat with ARVIX</h2>
              </div>
              <span className="live-pill">● LIVE</span>
            </div>

            <div className="chat-messages">
              {messages.map((message, index) => (
                <div className={`message ${message.role}`} key={index}>
                  <div className="message-avatar">
                    {message.role === 'assistant' ? 'A' : 'J'}
                  </div>
                  <div className="message-content">
                    <span>{message.role === 'assistant' ? 'ARVIX AI' : 'YOU'}</span>
                    <p>{message.text}</p>
                    {message.role === 'assistant' && index > 0 && (
                      <button className="speak-button" onClick={() => speakMessage(message.text)}>
                        ♫ Listen
                      </button>
                    )}
                  </div>
                </div>
              ))}
              {loading && <div className="typing">ARVIX is thinking...</div>}
            </div>

            <form className="chat-form" onSubmit={sendMessage}>
              <button type="button" className="voice-button" onClick={startListening} title="Voice input">
                🎙
              </button>
              <input
                value={input}
                onChange={event => setInput(event.target.value)}
                placeholder="Ask ARVIX anything..."
              />
              <button className="send-button" type="submit" disabled={loading}>
                ➤
              </button>
            </form>
            <p className="notice">{notice || 'Your conversations are powered by local Ollama AI.'}</p>
          </section>

          <div className="right-column">
            <section className="panel automation-panel">
              <div className="panel-heading">
                <div>
                  <p className="eyebrow">DESKTOP CONTROL</p>
                  <h2>Quick Actions</h2>
                </div>
                <span className="panel-icon">⌘</span>
              </div>
              <div className="app-actions">
                {[
                  ['▣', 'Notepad', 'notepad'],
                  ['▦', 'Calculator', 'calculator'],
                  ['▧', 'Paint', 'paint'],
                  ['▤', 'Explorer', 'explorer']
                ].map(([icon, label, value]) => (
                  <button key={value} onClick={() => openApplication(value)}>
                    <span>{icon}</span>
                    {label}
                  </button>
                ))}
              </div>
            </section>

            <section className="panel memory-panel">
              <div className="panel-heading">
                <div>
                  <p className="eyebrow">PERSONAL KNOWLEDGE</p>
                  <h2>My Memory</h2>
                </div>
                <span className="panel-icon">▤</span>
              </div>
              <form className="memory-form" onSubmit={saveMemory}>
                <input
                  placeholder="Memory title"
                  value={memoryKey}
                  onChange={event => setMemoryKey(event.target.value)}
                />
                <input
                  placeholder="Memory detail"
                  value={memoryValue}
                  onChange={event => setMemoryValue(event.target.value)}
                />
                <button type="submit">+ Save Memory</button>
              </form>
              <div className="memory-list">
                {memories.length === 0 ? (
                  <p className="empty-memory">No memories saved yet.</p>
                ) : memories.map((item, index) => (
                  <div className="memory-item" key={`${item.key}-${index}`}>
                    <span>✧</span>
                    <div><strong>{item.key}</strong><p>{item.value}</p></div>
                  </div>
                ))}
              </div>
            </section>
          </div>
        </div>

        <footer className="footer">
          <span>✦ ARVIX AI</span>
          <span>Built with React · FastAPI · Ollama</span>
        </footer>
      </section>
    </main>
  )
}

export default App
