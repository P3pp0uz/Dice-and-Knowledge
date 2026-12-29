// heroes.ts: i dati dei quattro eroi

import mageCard from './assets/heroes/mage.png'
import archerCard from './assets/heroes/archer.png'
import knightCard from './assets/heroes/knight.png'
import thiefCard from './assets/heroes/thief.png'
import magePawn from './assets/pawns/mage.png'
import archerPawn from './assets/pawns/archer.png'
import knightPawn from './assets/pawns/knight.png'
import thiefPawn from './assets/pawns/thief.png'

// Descrive com'è fatto un eroe: quali informazioni ha e di che tipo sono
export type Hero = {
  id: string // il nome che capisce il backend di Giuseppe
  name: string // il nome che vede il giocatore
  card: string // immagine grande, per la scelta dell'eroe
  pawn: string // immagine piccola, la pedina sulla mappa
  health: number // punti vita
  luck: number // fortuna, si somma al dado
  strength: number // forza, si somma al danno contro il boss
  ability: string // abilità speciale
  activeAbility?: string // testo del pulsante, solo per chi ha un'abilità da attivare
}

// La lista dei quattro eroi, con gli stessi numeri usati dal backend
export const heroes: Hero[] = [
  {
    id: 'mage',
    name: 'Mago',
    card: mageCard,
    pawn: magePawn,
    health: 4,
    luck: 2,
    strength: 0,
    ability: 'Aggiunge due punti a ogni tiro di dado',
  },
  {
    id: 'archer',
    name: 'Arciere',
    card: archerCard,
    pawn: archerPawn,
    health: 5,
    luck: 0,
    strength: 1,
    ability: 'Una volta per partita elimina una risposta sbagliata',
    activeAbility: 'Elimina una risposta',
  },
  {
    id: 'knight',
    name: 'Cavaliere',
    card: knightCard,
    pawn: knightPawn,
    health: 6,
    luck: 0,
    strength: 3,
    ability: 'Ha più vita e fa più danni al boss',
  },
  {
    id: 'thief',
    name: 'Ladro',
    card: thiefCard,
    pawn: thiefPawn,
    health: 4,
    luck: 0,
    strength: 0,
    ability: 'Una volta per partita salta una domanda',
    activeAbility: 'Salta la domanda',
  },
]
