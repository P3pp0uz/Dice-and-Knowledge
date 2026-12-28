// boardData.ts: dove si trovano le caselle sulla mappa

// Una casella: posizione sul disegno (x da sinistra, y dall'alto) e tipo.
// step = sasso di passaggio, event = moneta d'oro, boss = teschio rosso
export type Stop = {
  x: number
  y: number
  type: 'start' | 'step' | 'event' | 'boss'
}

// I nomi delle strade sono gli stessi usati dal backend
export type RoadName = 'common' | 'dark_swamp' | 'enchanted_forest' | 'mountain_fortress'

// Quanto è grande il disegno della mappa, in pixel
export const MAP_WIDTH = 480
export const MAP_HEIGHT = 270

export const start: Stop = { x: 34, y: 142, type: 'start' }

// Per ogni strada, tutte le caselle nell'ordine in cui le percorre la pedina
export const roads: Record<RoadName, Stop[]> = {
  // Sentiero Comune: 3 eventi, uguali per tutti
  common: [
    { x: 45, y: 136, type: 'step' },
    { x: 56, y: 130, type: 'step' },
    { x: 68, y: 125, type: 'step' },
    { x: 88, y: 120, type: 'event' },
    { x: 104, y: 127, type: 'step' },
    { x: 113, y: 135, type: 'step' },
    { x: 123, y: 144, type: 'step' },
    { x: 134, y: 148, type: 'event' },
    { x: 146, y: 145, type: 'step' },
    { x: 156, y: 138, type: 'step' },
    { x: 167, y: 131, type: 'step' },
    { x: 180, y: 124, type: 'event' },
    { x: 201, y: 127, type: 'step' },
  ],
  // Palude Oscura: 4 eventi e il boss
  dark_swamp: [
    { x: 218, y: 144, type: 'step' },
    { x: 224, y: 155, type: 'step' },
    { x: 230, y: 166, type: 'step' },
    { x: 236, y: 177, type: 'step' },
    { x: 244, y: 188, type: 'event' },
    { x: 252, y: 196, type: 'step' },
    { x: 263, y: 202, type: 'step' },
    { x: 284, y: 210, type: 'event' },
    { x: 299, y: 213, type: 'step' },
    { x: 311, y: 213, type: 'step' },
    { x: 326, y: 212, type: 'event' },
    { x: 344, y: 203, type: 'step' },
    { x: 366, y: 198, type: 'event' },
    { x: 378, y: 206, type: 'step' },
    { x: 387, y: 215, type: 'step' },
    { x: 396, y: 224, type: 'step' },
    { x: 404, y: 234, type: 'step' },
    { x: 414, y: 244, type: 'boss' },
  ],
  // Foresta Incantata: 4 eventi e il boss
  enchanted_forest: [
    { x: 225, y: 133, type: 'step' },
    { x: 238, y: 134, type: 'step' },
    { x: 252, y: 134, type: 'event' },
    { x: 263, y: 131, type: 'step' },
    { x: 274, y: 127, type: 'step' },
    { x: 292, y: 122, type: 'event' },
    { x: 310, y: 122, type: 'step' },
    { x: 332, y: 126, type: 'event' },
    { x: 346, y: 131, type: 'step' },
    { x: 358, y: 135, type: 'step' },
    { x: 371, y: 141, type: 'event' },
    { x: 381, y: 145, type: 'step' },
    { x: 393, y: 149, type: 'step' },
    { x: 404, y: 154, type: 'step' },
    { x: 420, y: 160, type: 'boss' },
  ],
  // Fortezza della Montagna: 4 eventi e il boss
  mountain_fortress: [
    { x: 219, y: 122, type: 'step' },
    { x: 225, y: 111, type: 'step' },
    { x: 232, y: 101, type: 'step' },
    { x: 244, y: 86, type: 'event' },
    { x: 259, y: 75, type: 'step' },
    { x: 270, y: 69, type: 'step' },
    { x: 284, y: 64, type: 'event' },
    { x: 305, y: 60, type: 'step' },
    { x: 326, y: 62, type: 'event' },
    { x: 341, y: 68, type: 'step' },
    { x: 352, y: 75, type: 'step' },
    { x: 366, y: 80, type: 'event' },
    { x: 377, y: 81, type: 'step' },
    { x: 390, y: 80, type: 'step' },
    { x: 403, y: 79, type: 'step' },
    { x: 414, y: 78, type: 'boss' },
  ],
}

// I nomi delle zone scritti sulla mappa
export const zones: { road: RoadName; name: string; x: number; y: number }[] = [
  { road: 'common', name: 'Sentiero Comune', x: 134, y: 166 },
  { road: 'mountain_fortress', name: 'Fortezza della Montagna', x: 322, y: 97 },
  { road: 'enchanted_forest', name: 'Foresta Incantata', x: 300, y: 160 },
  { road: 'dark_swamp', name: 'Palude Oscura', x: 300, y: 251 },
]
