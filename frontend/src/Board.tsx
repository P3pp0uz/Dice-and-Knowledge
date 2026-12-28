// Board.tsx: la mappa, con la pedina che cammina e il dado

import { useState } from 'react'
import mapImage from './assets/map.png'
import { MAP_HEIGHT, MAP_WIDTH, roads, start, zones, type RoadName, type Stop } from './boardData'
import type { Hero } from './heroes'

type Props = {
  hero: Hero // l'eroe scelto nella schermata precedente
}

// Aspetta un po' di tempo, in millisecondi (1000 = un secondo)
const wait = (ms: number) => new Promise((resolve) => setTimeout(resolve, ms))

// Un numero a caso da 1 a 20, come un dado a venti facce
const rollD20 = () => Math.floor(Math.random() * 20) + 1

// Al bivio la strada dipende da quanti dei 3 eventi comuni sono stati superati
function chooseRoad(passed: number): RoadName {
  if (passed === 3) return 'mountain_fortress'
  if (passed === 2) return 'enchanted_forest'
  return 'dark_swamp'
}

function Board({ hero }: Props) {
  // La memoria della schermata: ogni riga ricorda una cosa
  const [path, setPath] = useState<Stop[]>(roads.common) // le caselle da percorrere
  const [index, setIndex] = useState(-1) // a che casella siamo (-1 = partenza)
  const [passed, setPassed] = useState(0) // quanti eventi comuni ha superato
  const [score, setScore] = useState(0) // i punti
  const [dice, setDice] = useState<number | null>(null) // l'ultimo numero uscito
  const [busy, setBusy] = useState(false) // true mentre la pedina si muove
  const [message, setMessage] = useState('Il viaggio comincia. Premi il pulsante per partire.')

  // La casella su cui si trova la pedina
  const position = index === -1 ? start : path[index]

  // Fa camminare la pedina, un sasso alla volta, fino al prossimo evento o al boss
  async function walk(stops: Stop[], from: number) {
    let next = from
    do {
      next = next + 1
      setIndex(next)
      await wait(230)
    } while (stops[next].type === 'step')

    setMessage(
      stops[next].type === 'boss'
        ? 'Sei arrivato dal boss. Preparati a combattere!'
        : 'Sei su una casella evento. Tira il dado!',
    )
  }

  // Cosa succede quando si preme il pulsante
  async function play() {
    setBusy(true) // spegne il pulsante finché non abbiamo finito

    // Prima mossa: dalla partenza al primo evento, senza dado
    if (index === -1) {
      await walk(path, index)
      setBusy(false)
      return
    }

    // Il dado gira: mostra qualche numero a caso prima di quello vero
    for (let i = 0; i < 8; i++) {
      setDice(rollD20())
      await wait(70)
    }
    const roll = rollD20()
    const total = Math.min(20, roll + hero.luck) // la fortuna si somma, ma il massimo resta 20
    setDice(roll)

    // DATI FINTI: per ora un evento è superato con 11 o più.
    // Quando colleghiamo il backend sarà lui a decidere, con le domande.
    const success = total >= 11
    const rollText = hero.luck > 0 ? `${roll}, con la fortuna ${total}` : `${roll}`
    setMessage(`Hai tirato ${rollText}. ${success ? 'Evento superato!' : 'Evento non superato.'}`)
    if (success) setScore(score + 100)
    await wait(1300)

    // Siamo ancora nel sentiero comune? Allora contiamo gli eventi superati
    let stops = path
    if (path === roads.common) {
      const newPassed = success ? passed + 1 : passed
      setPassed(newPassed)

      // Dopo il terzo evento c'è il bivio: aggiungiamo la strada giusta
      const isLastEvent = !path.slice(index + 1).some((stop) => stop.type === 'event')
      if (isLastEvent) {
        const road = chooseRoad(newPassed)
        stops = [...roads.common, ...roads[road]]
        setPath(stops)
        setMessage(`Eventi superati: ${newPassed} su 3. Vai verso: ${zones.find((zone) => zone.road === road)?.name}.`)
        await wait(1300)
      }
    }

    await walk(stops, index)
    setBusy(false) // riaccende il pulsante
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

        {/* In alto a sinistra: vite e punti */}
        <div className="hud">
          <span role="img" aria-label={`Vite: ${hero.health}`} className="hearts">
            {'♥'.repeat(hero.health)}
          </span>
          <span>
            Punti <b>{score}</b>
          </span>
        </div>

        {/* In basso a sinistra: pulsante, dado e messaggio */}
        <div className="controls">
          <button
            type="button"
            className="game-button"
            disabled={busy || position.type === 'boss'}
            onClick={play}
          >
            {index === -1 ? 'Inizia' : 'Tira il dado'}
          </button>
          <span className="dice" aria-label="Dado">
            {dice ?? 20}
          </span>
          <p aria-live="polite">{message}</p>
        </div>
      </div>
    </main>
  )
}

export default Board
