// Board.tsx: la mappa, con la pedina che cammina da un evento all'altro

import { useState } from 'react'
import mapImage from './assets/map.png'
import type { GameState } from './api'
import { MAP_HEIGHT, MAP_WIDTH, roads, start, zones, type Stop } from './boardData'
import EventWindow from './EventWindow'
import type { Hero } from './heroes'
import Music from './Music'
import Status from './Status'

type Props = {
  hero: Hero // l'eroe scelto
  firstState: GameState // lo stato della partita appena iniziata
  onFinish: (game: GameState) => void // la partita è finita
}

// Aspetta un po' di tempo, in millisecondi (1000 = un secondo)
const wait = (ms: number) => new Promise((resolve) => setTimeout(resolve, ms))

// Tutte le caselle da percorrere: sentiero comune e poi, dopo il bivio, la strada scelta
function findPath(game: GameState): Stop[] {
  if (game.current_storyline === 'common') return roads.common
  return [...roads.common, ...roads[game.current_storyline]]
}

// Il numero della casella dell'evento in cui ci troviamo secondo il backend
function findStop(game: GameState, path: Stop[]) {
  // Il backend riparte da 0 dopo il bivio, noi contiamo anche i 3 eventi comuni
  const eventNumber = game.current_storyline === 'common' ? game.tile_index : 3 + game.tile_index
  const important = path.filter((stop) => stop.type !== 'step') // solo eventi e boss
  return path.indexOf(important[eventNumber])
}

function Board({ hero, firstState, onFinish }: Props) {
  const [game, setGame] = useState(firstState) // lo stato mandato dal backend
  const [path, setPath] = useState<Stop[]>(roads.common) // le caselle da percorrere
  const [index, setIndex] = useState(-1) // dove si trova la pedina (-1 = partenza)
  const [mode, setMode] = useState<'start' | 'walking' | 'event'>('start')
  const [message, setMessage] = useState(firstState.narration)

  const position = index === -1 ? start : path[index]

  // Fa camminare la pedina fino al prossimo evento, poi apre la finestra
  async function walk(game: GameState) {
    const stops = findPath(game)
    const target = findStop(game, stops)
    setMode('walking')
    setPath(stops)

    // Abbiamo appena superato il bivio: diciamo quale strada si è aperta
    if (path === roads.common && stops !== roads.common) {
      const zone = zones.find((item) => item.road === game.current_storyline)
      setMessage(`Il sentiero si divide. La tua strada è: ${zone?.name}.`)
      await wait(1500)
    }

    for (let next = index + 1; next <= target; next++) {
      setIndex(next)
      await wait(230)
    }
    setMessage('')
    setMode('event')
  }

  // Quando si chiude la finestra: o la partita è finita, o si va avanti
  function closeWindow(latest: GameState) {
    if (latest.is_finished) onFinish(latest)
    else walk(latest)
  }

  // Trasforma una posizione sul disegno in percentuale,
  // così la mappa funziona con qualsiasi grandezza della finestra
  const place = (x: number, y: number) => ({
    left: `${(x / MAP_WIDTH) * 100}%`,
    top: `${(y / MAP_HEIGHT) * 100}%`,
  })

  return (
    <main className="board-screen">
      <div className="board">
        <img className="board-map" src={mapImage} alt="Mappa del gioco" />

        {zones.map((zone) => (
          <span key={zone.road} className={`zone ${zone.road}`} style={place(zone.x, zone.y)}>
            {zone.name}
          </span>
        ))}

        <img className="pawn" src={hero.pawn} alt={`Pedina: ${hero.name}`} style={place(position.x, position.y)} />

        <div className="hud">
          <Status health={game.health} maxHealth={game.max_health} score={game.score} />
        </div>

        <div className="controls">
          {mode === 'start' && (
            <button type="button" className="game-button" onClick={() => walk(game)}>
              Inizia
            </button>
          )}
          {message && <p aria-live="polite">{message}</p>}
        </div>
      </div>

      <Music boss={position.type === 'boss'} />

      {mode === 'event' && (
        <EventWindow
          hero={hero}
          game={game}
          opening={firstState.narration}
          onChange={setGame}
          onClose={closeWindow}
        />
      )}
    </main>
  )
}

export default Board
