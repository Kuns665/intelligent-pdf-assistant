
import { useState, useEffect } from 'react'
import './App.css'

const API_URL = 'http://127.0.0.1:8000/api'

function App() {
  const [file, setFile] = useState(null)
  const [question, setQuestion] = useState('')
  const [answer, setAnswer] = useState('')
  const [history, setHistory] = useState([])
  const [loadingUpload, setLoadingUpload] = useState(false)
  const [loadingQuestion, setLoadingQuestion] = useState(false)
  const [loadingHistory, setLoadingHistory] = useState(true)
  const [error, setError] = useState('')

  // Charger l'historique depuis SQLite
  async function loadHistory() {
    try {
      const response = await fetch(`${API_URL}/conversations`)
      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || "Impossible de charger l'historique.")
      }

      setHistory(data.conversations || [])

    } catch (err) {
      setError(err.message)
    } finally {
      setLoadingHistory(false)
    }
  }

  // Charger automatiquement les conversations au démarrage
  useEffect(() => {
    loadHistory()
  }, [])

  // Importer un PDF
  async function uploadPDF() {
    if (!file) {
      setError('Veuillez sélectionner un fichier PDF.')
      return
    }

    setLoadingUpload(true)
    setError('')
    setAnswer('')

    try {
      const formData = new FormData()
      formData.append('file', file)

      const response = await fetch(`${API_URL}/upload-pdf`, {
        method: 'POST',
        body: formData
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || "Erreur lors de l'envoi du PDF.")
      }

      setAnswer(
        `PDF importé avec succès : ${data.filename}\n` +
        `Nombre de pages : ${data.pages}\n` +
        `Caractères extraits : ${data.characters_extracted}\n` +
        `Chunks créés : ${data.chunks_created}\n\n` +
        `${data.message}`
      )

    } catch (err) {
      setError(err.message)
    } finally {
      setLoadingUpload(false)
    }
  }

  // Poser une question à l'assistant IA
  async function askQuestion() {
    if (!question.trim()) {
      setError('Veuillez saisir une question.')
      return
    }

    const currentQuestion = question.trim()

    setLoadingQuestion(true)
    setError('')
    setAnswer('')

    try {
      const response = await fetch(`${API_URL}/ask`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          question: currentQuestion
        })
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Erreur lors de la question.')
      }

      setAnswer(data.answer || 'Aucune réponse reçue.')
      setQuestion('')

      // Recharger les conversations sauvegardées dans SQLite
      await loadHistory()

    } catch (err) {
      setError(err.message)
    } finally {
      setLoadingQuestion(false)
    }
  }

  // Supprimer une conversation
  async function deleteConversation(id) {
    try {
      setError('')

      const response = await fetch(`${API_URL}/conversations/${id}`, {
        method: 'DELETE'
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Erreur lors de la suppression.')
      }

      await loadHistory()

    } catch (err) {
      setError(err.message)
    }
  }

  // Supprimer tout l'historique
  async function clearHistory() {
    if (!window.confirm('Voulez-vous vraiment supprimer tout l’historique ?')) {
      return
    }

    try {
      setError('')

      const response = await fetch(`${API_URL}/conversations`, {
        method: 'DELETE'
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || "Erreur lors de la suppression de l'historique.")
      }

      setHistory([])

    } catch (err) {
      setError(err.message)
    }
  }

  return (
    <div className="app">

      <header className="header">
        <div className="brand">
          <div className="brand-icon">PDF</div>
          <div>
            <h1>Intelligent PDF Assistant</h1>
            <p>Ton assistant IA pour comprendre tes documents</p>
          </div>
        </div>

        <span className="status">● Assistant IA</span>
      </header>

      <main className="main">

        <section className="welcome">
          <span className="tag">
            INTELLIGENCE ARTIFICIELLE · RAG
          </span>

          <h2>Discute avec tes documents PDF</h2>

          <p>
            Importe un document, pose tes questions et obtiens des réponses
            basées sur son contenu avec les sources utilisées.
          </p>
        </section>

        {/* Importation PDF */}
        <section className="panel">
          <h3>1. Importer un document</h3>

          <p className="description">
            Sélectionne un fichier PDF depuis ton ordinateur.
          </p>

          <label className="file-picker">
            <span className="file-icon">📄</span>

            <span>
              <strong>
                {file ? file.name : 'Choisir un fichier PDF'}
              </strong>

              <small>
                {file ? 'Document sélectionné' : 'Format PDF uniquement'}
              </small>
            </span>

            <input
              type="file"
              accept=".pdf,application/pdf"
              onChange={(e) => setFile(e.target.files[0] || null)}
            />
          </label>

          <button
            className="primary-button"
            onClick={uploadPDF}
            disabled={loadingUpload || !file}
          >
            {loadingUpload ? 'Envoi en cours...' : 'Importer le PDF'}
          </button>
        </section>

        {/* Questions */}
        <section className="panel">
          <h3>2. Poser une question</h3>

          <p className="description">
            Interroge l'intelligence artificielle sur ton document.
          </p>

          <textarea
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Exemple : Quels sont les objectifs du projet ?"
            rows="4"
          />

          <button
            className="primary-button"
            onClick={askQuestion}
            disabled={loadingQuestion || !question.trim()}
          >
            {loadingQuestion ? 'L’IA réfléchit...' : 'Envoyer la question'}
          </button>
        </section>

        {/* Message d'erreur */}
        {error && (
          <div className="error-message">
            {error}
          </div>
        )}

        {/* Résultat de l'importation ou de la question */}
        {answer && (
          <section className="panel result">
            <h3>Résultat</h3>
            <div className="answer">{answer}</div>
          </section>
        )}

        {/* Historique des conversations */}
        <section className="panel history">

          <div className="history-header">
            <div>
              <h3>3. Historique des conversations</h3>
              <p className="description">
                Retrouvez vos anciennes questions et réponses.
              </p>
            </div>

            {history.length > 0 && (
              <button
                className="clear-button"
                onClick={clearHistory}
              >
                Effacer l'historique
              </button>
            )}
          </div>

          {loadingHistory ? (
            <div className="empty-history">
              <p>Chargement de l'historique...</p>
            </div>
          ) : history.length === 0 ? (
            <div className="empty-history">
              <span>💬</span>
              <p>Aucune conversation pour le moment.</p>
              <small>Pose ta première question à l'assistant IA.</small>
            </div>
          ) : (
            <div className="conversation-list">

              {history.map((item, index) => (
                <article className="conversation" key={item.id}>

                  <div className="conversation-number">
                    Conversation {index + 1}
                  </div>

                  <div className="question-item">
                    <strong>❓ Ta question</strong>
                    <p>{item.question}</p>
                  </div>

                  <div className="answer-item">
                    <strong>🤖 Réponse de l'assistant</strong>
                    <p>{item.answer}</p>
                  </div>

                  {item.sources && item.sources.length > 0 && (
                    <div className="sources">
                      <h4>📚 Sources du document</h4>

                      {item.sources.map((source, sourceIndex) => (
                        <div
                          className="source-item"
                          key={`${item.id}-${sourceIndex}`}
                        >
                          <strong>{source.document}</strong>
                          <span>Page {source.page}</span>
                        </div>
                      ))}
                    </div>
                  )}

                  <button
                    className="clear-button"
                    onClick={() => deleteConversation(item.id)}
                  >
                    Supprimer cette conversation
                  </button>

                </article>
              ))}

            </div>
          )}

        </section>

      </main>

      <footer>
        Intelligent PDF Assistant · FastAPI · React · ChromaDB · Ollama · SQLite
      </footer>

    </div>
  )
}

export default App
