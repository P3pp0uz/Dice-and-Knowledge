// EndScreen.tsx: la schermata finale, vittoria o game over

import type { GameState } from './api'
import { bosses } from './eventData'
import type { Hero } from './heroes'
import Status from './Status'

type Props = {
  hero: Hero
  game: GameState
  onRestart: () => void
}

function EndScreen({ hero, game, onRestart }: Props) {
  const boss = bosses[game.current_storyline]?.name

  // La frase cambia a seconda di come è finita
  let text = 'Hai finito le vite prima di arrivare al boss. Ripassa e riprova!'
  if (game.victory) text = `${boss} è a terra. Il sapere dell’Archivio è tuo!`
  else if (game.in_boss_fight && game.health > 0) text = `${boss} ha resistito a tutti i tuoi attacchi.`
  else if (game.in_boss_fight) text = `${boss} ti ha tolto l’ultima vita.`

  return (
    <main className={game.victory ? 'screen home end victory' : 'screen home end defeat'}>
      <h1>{game.victory ? 'Vittoria!' : 'Game over'}</h1>
      <img src={hero.card} alt={hero.name} />
      <p>{text}</p>
      <Status health={game.health} maxHealth={game.max_health} score={game.score} />
      <button type="button" className="game-button" onClick={onRestart}>
        Nuova partita
      </button>
    </main>
  )
}

export default EndScreen
