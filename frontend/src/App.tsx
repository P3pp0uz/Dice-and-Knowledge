// App.tsx: il regista, decide quale schermata mostrare

import { useState } from 'react'
import './App.css'
import { startGame, type GameState } from './api'
import Board from './Board'
import ClassSelection from './ClassSelection'
import EndScreen from './EndScreen'
import type { Hero } from './heroes'

function App() {
  // screen ricorda quale schermata mostrare
  const [screen, setScreen] = useState<'home' | 'selection' | 'board' | 'end'>('home')
  const [hero, setHero] = useState<Hero | null>(null) // l'eroe scelto
  const [game, setGame] = useState<GameState | null>(null) // lo stato della partita
  const [error, setError] = useState('')

  // Quando si conferma l'eroe, chiede al backend di creare la partita
  async function confirmHero(chosen: Hero) {
    setError('')
    try {
      setGame(await startGame(chosen.id))
      setHero(chosen)
      setScreen('board')
    } catch {
      setError('Il server del gioco non risponde. Controlla che il backend sia acceso e riprova.')
    }
  }

  // 1. Pagina iniziale
  if (screen === 'home') {
    return (
      <main className="screen home">
        <h1>Dice &amp; Knowledge</h1>
        <p>Scegli il tuo eroe, tira il dado e metti alla prova le tue conoscenze.</p>
        <button type="button" className="game-button" onClick={() => setScreen('selection')}>
          Nuova partita
        </button>
      </main>
    )
  }

  // 2. Scelta dell'eroe
  if (screen === 'selection' || !hero || !game) {
    return <ClassSelection onConfirm={confirmHero} error={error} />
  }

  // 3. La mappa
  if (screen === 'board') {
    return (
      <Board
        hero={hero}
        firstState={game}
        onFinish={(finalState) => {
          setGame(finalState)
          setScreen('end')
        }}
      />
    )
  }

  // 4. Vittoria o game over
  return <EndScreen hero={hero} game={game} onRestart={() => setScreen('selection')} />
}

export default App
