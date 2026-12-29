// Status.tsx: le vite e i punti, usati sia sulla mappa sia nella finestra

type Props = {
  health: number
  maxHealth: number
  score: number
}

function Status({ health, maxHealth, score }: Props) {
  return (
    <div className="status">
      <span role="img" aria-label={`Vite: ${health} su ${maxHealth}`} className="hearts">
        {'♥'.repeat(health)}
        {/* i cuori persi restano visibili, ma spenti */}
        <span className="lost">{'♥'.repeat(maxHealth - health)}</span>
      </span>
      <span>
        Punti <b>{score}</b>
      </span>
    </div>
  )
}

export default Status
