// Music.tsx: la musica di sottofondo e il pulsante per spegnerla

import { useEffect, useRef, useState } from 'react'
import bossMusic from './assets/music/boss.mp3'
import mapMusic from './assets/music/map.mp3'

type Props = {
  boss: boolean // true quando siamo davanti al boss
}

function Music({ boss }: Props) {
  // Il browser ricorda la scelta, così chi la spegne non la ritrova accesa
  const [on, setOn] = useState(localStorage.getItem('music') !== 'off')
  const player = useRef<HTMLAudioElement>(null) // il lettore audio della pagina

  // Ogni volta che cambia il pulsante o il brano, fa partire o ferma la musica
  useEffect(() => {
    if (!player.current) return
    player.current.volume = 0.4 // da 0 (muto) a 1 (massimo)
    if (on) player.current.play().catch(() => {}) // se il browser la blocca, si gioca senza
    else player.current.pause()
    localStorage.setItem('music', on ? 'on' : 'off')
  }, [on, boss])

  return (
    <>
      {/* loop: quando il brano finisce, ricomincia */}
      <audio ref={player} src={boss ? bossMusic : mapMusic} loop />
      <button type="button" className="small-button music-button" aria-pressed={on} onClick={() => setOn(!on)}>
        Musica: {on ? 'sì' : 'no'}
      </button>
    </>
  )
}

export default Music
