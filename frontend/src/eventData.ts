// eventData.ts: immagini e testi degli eventi

import type { RoadName } from './boardData'

// Carica tutte le immagini della cartella assets/events in una volta sola
const images = import.meta.glob<string>('./assets/events/*.png', { eager: true, import: 'default' })

// Dal nome usato dal backend (per esempio "bridge") all'immagine
export const eventImage = (key: string) => images[`./assets/events/${key}.png`]

// La frase che si legge quando la pedina arriva sulla casella
export const eventTexts: Record<string, string> = {
  bridge: 'Le assi marce scricchiolano sotto i tuoi passi. Qualcosa si muove nell’acqua nera.',
  crossroads: 'Tre cartelli, tre direzioni. I sussurri nel buio giurano che sono tutte sbagliate.',
  archive_gate: 'Due battenti dorati custodiscono il sapere di mille architetti. Si aprono solo a chi lo merita.',

  swamp_mire: 'Radici e liane si intrecciano senza capo né coda, come codice che nessuno ha mai riordinato.',
  swamp_bog: 'Un serpente si morde la coda: qui ogni cosa dipende da un’altra, e nessuna viene per prima.',
  swamp_altar: 'Un blocco unico di pietra affonda nel fango. Troppo pesante da spostare, troppo fragile da toccare.',
  swamp_ford: 'Le pietre spariscono nella nebbia una dopo l’altra. Solo una lanterna segna la via.',

  forest_grove: 'Forme di luce galleggiano tra gli alberi. Sono idee pure, ancora senza un corpo.',
  forest_canopy: 'Ponti sospesi uniscono i rami. Se uno cade, gli altri reggono.',
  forest_shrine: 'Colonne ordinate e una sola porta d’ingresso. Qui ogni cosa mostra solo ciò che serve.',
  forest_spring: 'L’acqua è così limpida che il fondo sembra a un passo. La complessità resta nascosta sotto.',

  mountain_bastion: 'Due torri, due fuochi sempre accesi. Se una cade, l’altra resta di guardia.',
  mountain_citadel: 'Ogni pietra è stata controllata tre volte prima di essere posata. Ora tocca a te.',
  mountain_summit: 'I fulmini colpiscono la vetta da secoli. La bandiera è ancora lì.',
  mountain_tower: 'Da questa torre si vede tutta la fortezza. Chi comanda qui non ama le sorprese.',
}

// Il boss cambia aspetto a seconda della strada
type Boss = { name: string; image: string; text: string }

export const bosses: Partial<Record<RoadName, Boss>> = {
  dark_swamp: {
    name: 'L’Idra',
    image: eventImage('boss_dark_swamp'),
    text: 'Il Signore dell’Architettura emerge dal fango. Tre teste, tre voci, una domanda dopo l’altra.',
  },
  enchanted_forest: {
    name: 'L’Albero Corrotto',
    image: eventImage('boss_enchanted_forest'),
    text: 'Il Signore dell’Architettura si risveglia nel tronco più antico. Le radici chiudono ogni via di fuga.',
  },
  mountain_fortress: {
    name: 'Il Drago',
    image: eventImage('boss_mountain_fortress'),
    text: 'Il Signore dell’Architettura spiega le ali sopra la fortezza. Sei arrivato fin qui: ora dimostralo.',
  },
}
