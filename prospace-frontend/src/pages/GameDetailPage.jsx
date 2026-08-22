import { useEffect, useState } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import { apiFetch, getToken } from '../api/client.js';
import CompatibilityResult from '../components/CompatibilityResult.jsx';

function GameDetailPage() {
  const { slug } = useParams();
  const navigate = useNavigate();
  const [game, setGame] = useState(null);
  const [pcSpecId, setPcSpecId] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(true);
  const [checking, setChecking] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    async function loadGame() {
      setLoading(true);
      setError('');
      try {
        const gameData = await apiFetch(`/games/${slug}`);
        setGame(gameData);

        if (getToken()) {
          const specs = await apiFetch('/pc-specs/me');
          if (specs.length > 0) {
            setPcSpecId(specs[0].id);
          }
        }
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    loadGame();
  }, [slug]);

  async function handleCompatibilityCheck() {
    if (!getToken()) {
      navigate('/login');
      return;
    }

    if (!pcSpecId) {
      navigate('/pc-specs');
      return;
    }

    setChecking(true);
    setError('');
    setResult(null);

    try {
      const data = await apiFetch('/compatibility/check', {
        method: 'POST',
        body: JSON.stringify({
          game_slug: slug,
          pc_spec_id: pcSpecId,
        }),
      });
      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setChecking(false);
    }
  }

  if (loading) {
    return <div className="page-state">Loading game details...</div>;
  }

  if (error && !game) {
    return <div className="page-state error-state">{error}</div>;
  }

  return (
    <section className="content-grid game-detail-layout">
      <div className="game-hero card">
        <img
          src={game.cover_image_url || game.background_image_url || 'https://picsum.photos/seed/prospacehero/1200/500'}
          alt={game.title}
          className="game-hero-image"
        />
        <div className="game-hero-content">
          <p className="eyebrow">{game.release_date || 'Unknown release date'}</p>
          <h1>{game.title}</h1>
          <p>{game.description || 'No description available for this title.'}</p>
          <div className="stat-row">
            <span className="pill">Metacritic: {game.metacritic_score ?? 'N/A'}</span>
            <span className="pill">Playtime: {game.average_playtime ?? 'N/A'} hrs</span>
          </div>
          <button type="button" className="button button-primary" onClick={handleCompatibilityCheck} disabled={checking}>
            {checking ? 'Checking...' : 'Can I run this?'}
          </button>
        </div>
      </div>

      {error && <div className="page-state error-state">{error}</div>}
      <CompatibilityResult result={result} />

      <div className="detail-columns">
        <section className="card">
          <h2>Genres</h2>
          <div className="tag-wrap">
            {game.genres?.length ? game.genres.map((genre) => <span key={genre.id} className="pill">{genre.name}</span>) : <p>No genres available.</p>}
          </div>
        </section>

        <section className="card">
          <h2>Platforms</h2>
          <div className="tag-wrap">
            {game.platforms?.length ? game.platforms.map((platform) => <span key={platform.id} className="pill">{platform.name}</span>) : <p>No platforms available.</p>}
          </div>
        </section>
      </div>

      <section className="card">
        <h2>Requirement records</h2>
        {game.requirements?.length ? (
          <div className="requirement-list">
            {game.requirements.map((requirement) => (
              <article key={requirement.id} className="requirement-item">
                <h3>{requirement.requirement_type}</h3>
                <p>{requirement.raw_text}</p>
              </article>
            ))}
          </div>
        ) : (
          <p>No requirements stored for this game.</p>
        )}
      </section>
    </section>
  );
}

export default GameDetailPage;
