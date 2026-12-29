// ClassSelection.tsx: la schermata in cui il giocatore sceglie l'eroe

import { useState } from 'react'
import { heroes, type Hero } from './heroes'

// Quello che questa schermata riceve da App.tsx:
// onConfirm è la funzione da chiamare quando il giocatore conferma,
// error è il messaggio da mostrare se il backend non risponde
type Props = {
  onConfirm: (hero: Hero) => Promise<void>
  error: string
}

function ClassSelection({ onConfirm, error }: Props) {
  // selected ricorda quale eroe è stato cliccato.
  // All'inizio è null, cioè "nessuno".
  const [selected, setSelected] = useState<Hero | null>(null)
  // busy è true mentre aspettiamo che il backend prepari la partita
  const [busy, setBusy] = useState(false)

  async function confirm() {
    if (selected === null) return
    setBusy(true)
    await onConfirm(selected)
    setBusy(false)
  }

  return (
    <main className="screen">
      <h1>Scegli il tuo eroe</h1>

      <div className="hero-list">
        {/* map ripete la stessa carta per ogni eroe della lista */}
        {heroes.map((hero) => (
          <button
            key={hero.id}
            type="button"
            // se questa carta è quella scelta, aggiunge "selected" e si illumina
            className={selected?.id === hero.id ? 'hero-card selected' : 'hero-card'}
            aria-pressed={selected?.id === hero.id}
            // al clic, ricorda questo eroe
            onClick={() => setSelected(hero)}
          >
            <img src={hero.card} alt="" />
            <span className="hero-name">{hero.name}</span>
            <span className="hero-stats">
              <span>Vita <b>{hero.health}</b></span>
              <span>Fortuna <b>{hero.luck}</b></span>
              <span>Forza <b>{hero.strength}</b></span>
            </span>
            <span className="hero-ability">{hero.ability}</span>
          </button>
        ))}
      </div>

      {/* Il pulsante resta spento finché non c'è un eroe scelto */}
      <button
        type="button"
        className="game-button"
        disabled={selected === null || busy}
        onClick={confirm}
      >
        {busy ? 'Preparo la partita...' : 'Conferma scelta'}
      </button>

      {error && (
        <p className="error" role="alert">
          {error}
        </p>
      )}
    </main>
  )
}

export default ClassSelection
