import { Link } from 'react-router-dom';

function GameCard({ game }) {
  return (
    <article className="game-card">
      <img
        src={game.cover_image_url || 'https://picsum.photos/seed/prospacegame/400/560'}
        alt={game.title}
        className="game-card-image"
        loading="lazy"
      />
      <div className="game-card-body">
        <div className="game-card-meta">
          <span>{game.release_date || 'Unknown date'}</span>
          <span>{game.metacritic_score ?? 'N/A'} Metacritic</span>
        </div>
        <h3>{game.title}</h3>
        <p className="game-card-slug">{game.slug}</p>
        <Link to={`/games/${game.slug}`} className="button button-primary button-full">
          View details
        </Link>
      </div>
    </article>
  );
}

export default GameCard;
