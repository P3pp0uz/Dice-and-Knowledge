// api.ts: le chiamate al backend di Giuseppe.
// Il frontend non decide niente: chiede al backend e mostra la risposta.

import type { RoadName } from './boardData'

// L'indirizzo del backend sul nostro computer
const API_URL = 'http://localhost:8000/api/game'

// Un evento, cioè quello che si trova su una moneta d'oro
export type GameEvent = {
  id: number
  number: number // il numero fortunato
  title: string
  storyline: RoadName
  image_key: string // il nome dell'immagine da mostrare
}

// Una domanda. La risposta giusta non c'è: arriva solo dopo aver risposto.
export type Question = {
  id: number
  text: string
  options: string[]
  difficulty: 'easy' | 'hard'
  topic: string
}

// Lo stato della partita: il backend lo rimanda aggiornato a ogni chiamata
export type GameState = {
  game_id: string
  health: number
  max_health: number
  ability_used: boolean
  current_storyline: RoadName
  tile_index: number // a che evento siamo in questa strada (0 = il primo)
  score: number
  boss_hp: number
  boss_questions_left: number
  in_boss_fight: boolean
  is_finished: boolean
  victory: boolean
  narration: string // il testo del Narratore (IA)
  challenge_intro: string // la frase del Progettista di sfide (IA)
  current_event: GameEvent | null
  current_question: Question | null
}

export type RollResult = {
  raw_roll: number // il numero uscito
  total_roll: number // il numero con la fortuna
  resolution: 'passed_by_roll' | 'question_required'
  state: GameState
}

export type AnswerResult = {
  is_correct: boolean
  correct_index: number
  explanation: string
  feedback: string // il commento del Valutatore (IA)
  damage_dealt: number
  state: GameState
}

export type AbilityResult = {
  ability_result: { removed_option_index?: number; event_skipped?: boolean }
  state: GameState
}

// Manda una richiesta al backend e aspetta la risposta
async function send<T>(path: string, body: object = {}): Promise<T> {
  const response = await fetch(API_URL + path, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  })
  if (!response.ok) throw new Error(`Il backend ha risposto con errore ${response.status}`)
  return response.json()
}

// Le quattro cose che possiamo chiedere
export const startGame = (heroId: string) => send<GameState>('/start', { character_class: heroId })
export const rollDice = (gameId: string) => send<RollResult>(`/${gameId}/roll`)
export const answerQuestion = (gameId: string, option: number) =>
  send<AnswerResult>(`/${gameId}/answer`, { chosen_option: option })
export const activateAbility = (gameId: string) => send<AbilityResult>(`/${gameId}/ability`)
