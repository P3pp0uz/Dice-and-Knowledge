// EventWindow.tsx: la finestra di un evento o del boss.
// Funziona a passi: arrivo → tiro del dado → domanda → risultato

import { useState } from 'react'
import {
  activateAbility,
  answerQuestion,
  rollDice,
  type AnswerResult,
  type GameState,
  type Question,
} from './api'
import { bosses, eventImage, eventTexts } from './eventData'
import type { Hero } from './heroes'
import Status from './Status'

const BOSS_MAX_HP = 40
const wait = (ms: number) => new Promise((resolve) => setTimeout(resolve, ms))

type Props = {
  hero: Hero
  game: GameState
  opening: string // la prima narrazione della partita, già letta sulla mappa
  onChange: (game: GameState) => void // avvisa la mappa che lo stato è cambiato
  onClose: (game: GameState) => void // chiude la finestra e si va avanti
}

function EventWindow({ hero, game, opening, onChange, onClose }: Props) {
  // Dopo la risposta il backend passa già all'evento successivo:
  // qui teniamo da parte quello che stiamo mostrando
  const [event] = useState(game.current_event)
  const [boss] = useState(game.in_boss_fight ? bosses[game.current_storyline] : undefined)

  const [step, setStep] = useState<'arrival' | 'passed' | 'question' | 'result'>('arrival')
  const [dice, setDice] = useState<number | null>(null) // il numero sul dado
  const [bonus, setBonus] = useState(0) // quanto ha aggiunto la fortuna (solo il Mago)
  const [text, setText] = useState(() => {
    // Quando arriva il boss il Narratore (IA) scrive una scena nuova: se c'è, usiamo quella
    if (boss) return game.narration !== opening ? game.narration : boss.text
    return eventTexts[event?.image_key ?? ''] ?? ''
  })
  const [intro, setIntro] = useState('') // frase del ChallengeDesigner
  const [question, setQuestion] = useState<Question | null>(null)
  const [removed, setRemoved] = useState<number | null>(null) // risposta tolta dall'Arciere
  const [chosen, setChosen] = useState<number | null>(null) // risposta cliccata
  const [result, setResult] = useState<AnswerResult | null>(null)
  const [points, setPoints] = useState(0) // punti guadagnati adesso
  const [busy, setBusy] = useState(false) // true mentre aspettiamo il backend
  const [error, setError] = useState('')
  const [showMap, setShowMap] = useState(false) // true mentre si guarda la mappa

  // Esegue una richiesta al backend: spegne i pulsanti e, se va male, avvisa
  async function ask(action: () => Promise<void>) {
    setBusy(true)
    setError('')
    try {
      await action()
    } catch {
      if (step === 'arrival') setDice(null) // il tiro non è riuscito: toglie il dado
      setError('Il server del gioco non risponde. Controlla che il backend sia acceso e riprova.')
    }
    setBusy(false)
  }

  // Passo 1: tira il dado
  const roll = () =>
    ask(async () => {
      const request = rollDice(game.game_id)

      // Il dado gira finché il backend non risponde, almeno per mezzo secondo
      let finished = false
      const stop = () => {
        finished = true
      }
      request.then(stop, stop)
      for (let i = 0; i < 7 || !finished; i++) {
        setDice(Math.floor(Math.random() * 20) + 1)
        await wait(80)
      }

      const answer = await request
      setDice(answer.total_roll)
      setBonus(answer.total_roll - answer.raw_roll)
      setPoints(answer.state.score - game.score)

      // Mostra la frase del Narratore solo se ne ha scritta una nuova
      const narration = answer.state.narration !== game.narration ? answer.state.narration : ''

      if (answer.resolution === 'passed_by_roll') {
        // Se il prossimo è il boss, la narrazione parla già di lui: la leggeremo là
        setText(answer.state.in_boss_fight ? '' : narration)
        setIntro('')
        setStep('passed')
      } else {
        const rawIntro = answer.state.challenge_intro?.trim() ?? ''
        setText(narration)
        setIntro(rawIntro && rawIntro !== narration.trim() ? rawIntro : '')
        setQuestion(answer.state.current_question)
        setStep('question')
      }
      onChange(answer.state)
    })

  // Passo 2: risponde alla domanda
  const choose = (option: number) =>
    ask(async () => {
      setChosen(option)
      const answer = await answerQuestion(game.game_id, option)
      setResult(answer)
      setPoints(answer.state.score - game.score)
      setStep('result')
      onChange(answer.state)
    })

  // L'abilità speciale di Arciere e Ladro, una volta per partita
  const ability = () =>
    ask(async () => {
      const answer = await activateAbility(game.game_id)
      onChange(answer.state)
      if (answer.ability_result.event_skipped) {
        if (boss) nextRound()
        else onClose(answer.state)
      } else {
        setRemoved(answer.ability_result.removed_option_index ?? null)
      }
    })

  // Contro il boss si ricomincia da capo, con un altro tiro
  function nextRound() {
    setStep('arrival')
    setDice(null)
    setBonus(0)
    setText('Il boss è ancora in piedi. Tira il dado per attaccare di nuovo.')
    setIntro('')
    setQuestion(null)
    setRemoved(null)
    setChosen(null)
    setResult(null)
  }

  // Il pulsante Continua
  function goOn() {
    if (boss && !game.is_finished) nextRound()
    else onClose(game)
  }

  // Che colore dare a ogni risposta
  function optionClass(index: number) {
    if (result && index === result.correct_index) return 'option right'
    if (result && index === chosen) return 'option wrong'
    if (index === chosen) return 'option chosen'
    return 'option'
  }

  // Il giocatore vuole vedere la mappa: al posto della finestra c'è solo il pulsante per tornare.
  // Domanda, dado e risposte restano in memoria, quindi si riprende da dove si era.
  if (showMap) {
    return (
      <button type="button" className="game-button back-button" onClick={() => setShowMap(false)}>
        Torna {boss ? 'al boss' : 'all’evento'}
      </button>
    )
  }

  return (
    <div className="overlay">
      <section className="window" role="dialog" aria-modal="true" aria-labelledby="window-title">
        {/* Colonna sinistra: immagine, vite e dado */}
        <div className="window-side">
          <img src={boss?.image ?? eventImage(event?.image_key ?? '')} alt="" />
          {boss && (
            <div className="boss-bar" role="img" aria-label={`Vita del boss: ${game.boss_hp} su ${BOSS_MAX_HP}`}>
              <span style={{ width: `${(game.boss_hp / BOSS_MAX_HP) * 100}%` }} />
              <b>
                {game.boss_hp} / {BOSS_MAX_HP}
              </b>
            </div>
          )}
          <Status health={game.health} maxHealth={game.max_health} score={game.score} />
          {boss && !game.is_finished && (
            <p>
              Attacchi rimasti: <b>{game.boss_questions_left}</b>
            </p>
          )}
        </div>

        {/* Colonna destra: testo, domanda e pulsanti */}
        <div className="window-main">
          <div className="window-top">
            <h2 id="window-title">{boss?.name ?? event?.title}</h2>
            <button type="button" className="small-button" onClick={() => setShowMap(true)}>
              Guarda la mappa
            </button>
          </div>

          {step !== 'result' && text && <p className="story">{text}</p>}

          {step === 'arrival' && dice === null && !boss && (
            <p>
              Numero fortunato: <b>{event?.number}</b>. Se esce, superi l’evento senza domande.
            </p>
          )}

          {dice !== null && step !== 'result' && (
            <p className="roll">
              <span className="dice">{dice}</span>
              {step === 'passed' && <span>È il numero fortunato! Superi l’evento senza domande.</span>}
              {step === 'question' && (
                <span>{question?.difficulty === 'hard' ? 'Domanda difficile' : 'Domanda facile'}</span>
              )}
              {bonus > 0 && (
                <span>
                  (<b>+{bonus}</b> fortuna)
                </span>
              )}
            </p>
          )}

          {question && step !== 'arrival' && (
            <>
              {step === 'question' && intro && <p className="story">{intro}</p>}
              <p className="question">{question.text}</p>
              <div className="options">
                {question.options.map((option, index) => (
                  <button
                    key={option}
                    type="button"
                    className={optionClass(index)}
                    disabled={busy || step === 'result' || index === removed}
                    onClick={() => choose(index)}
                  >
                    <b>{'ABCD'[index]}</b> <span>{option}</span>
                  </button>
                ))}
              </div>
            </>
          )}

          {step === 'result' && result && (
            <div className={result.is_correct ? 'result good' : 'result bad'} aria-live="polite">
              <p>
                <strong>{result.is_correct ? 'Risposta giusta!' : 'Risposta sbagliata.'}</strong>{' '}
                {result.damage_dealt > 0 && (
                  <>
                    Colpisci il boss: <b>-{result.damage_dealt}</b> vita.{' '}
                  </>
                )}
                {points > 0 && (
                  <>
                    <b>+{points}</b> punti.
                  </>
                )}
                {!result.is_correct && 'Perdi una vita.'}
              </p>
              {result.feedback && result.feedback !== result.explanation && (
                <p className="feedback">{result.feedback}</p>
              )}
              <p>{result.explanation}</p>
            </div>
          )}

          {step === 'passed' && (
            <p>
              <b>+{points}</b> punti.
            </p>
          )}

          {error && (
            <p className="error" role="alert">
              {error}
            </p>
          )}

          <div className="actions">
            {step === 'arrival' && (
              <button type="button" className="game-button" disabled={busy} onClick={roll}>
                {busy ? 'Il dado gira...' : 'Tira il dado'}
              </button>
            )}
            {step === 'question' && hero.activeAbility && !game.ability_used && (
              <button type="button" className="game-button ability" disabled={busy} onClick={ability}>
                {hero.activeAbility}
              </button>
            )}
            {(step === 'passed' || step === 'result') && (
              <button type="button" className="game-button" onClick={goOn}>
                Continua
              </button>
            )}
          </div>
        </div>
      </section>
    </div>
  )
}

export default EventWindow
