import { useEffect, useState } from 'react';
import { apiFetch } from '../api/client.js';
import GameCard from '../components/GameCard.jsx';

function GamesPage() {
  const [games, setGames] = useState([]);
  const [search, setSearch] = useState('');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    async function loadGames() {
      setLoading(true);
      setError('');
      try {
        const query = new URLSearchParams({
          has_requirements: 'true',
          limit: '40',
          ...(search.trim() ? { search: search.trim() } : {}),
        });
        const data = await apiFetch(`/games?${query.toString()}`);
        setGames(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    const timeout = setTimeout(loadGames, 250);
    return () => clearTimeout(timeout);
  }, [search]);

  return (
    <section className="content-grid">
      <div className="card hero-card">
        <p className="eyebrow">Supported catalog</p>
        <h1>Browse games with stored requirement data.</h1>
        <p>
          This page only shows games that your backend can actually evaluate in the compatibility endpoint.
        </p>
        <label className="field search-field">
          <span>Search games</span>
          <input
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Search by title"
          />
        </label>
      </div>

      {loading && <div className="page-state">Loading games...</div>}
      {error && <div className="page-state error-state">{error}</div>}

      {!loading && !error && (
        <div className="games-grid">
          {games.length > 0 ? (
            games.map((game) => <GameCard key={game.id} game={game} />)
          ) : (
            <div className="page-state">No games found for this search.</div>
          )}
        </div>
      )}
    </section>
  );
}

export default GamesPage;
