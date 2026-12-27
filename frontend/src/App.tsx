// App.tsx: il regista, decide quale schermata mostrare

import { useState } from 'react'
import './App.css'
import Board from './Board'
import ClassSelection from './ClassSelection'
import type { Hero } from './heroes'

function App() {
  // started diventa true quando il giocatore preme "Nuova partita"
  const [started, setStarted] = useState(false)
  // hero ricorda l'eroe confermato. All'inizio è null, cioè "nessuno".
  const [hero, setHero] = useState<Hero | null>(null)

  // 1. La partita non è iniziata: mostra la pagina iniziale
  if (!started) {
    return (
      <main className="screen home">
        <h1>Dice &amp; Knowledge</h1>
        <p>Scegli il tuo eroe, tira il dado e metti alla prova le tue conoscenze.</p>
        <button type="button" className="game-button" onClick={() => setStarted(true)}>
          Nuova partita
        </button>
      </main>
    )
  }

  // 2. L'eroe non è ancora stato scelto: mostra le quattro carte
  if (hero === null) {
    return <ClassSelection onConfirm={setHero} />
  }

  // 3. L'eroe c'è: mostra la mappa
  return <Board hero={hero} />
}

export default App
