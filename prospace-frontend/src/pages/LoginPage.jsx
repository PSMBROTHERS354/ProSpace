import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { apiFetch, setToken } from '../api/client.js';

function LoginPage() {
  const navigate = useNavigate();
  const [form, setForm] = useState({ email: '', password: '' });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  async function handleSubmit(event) {
    event.preventDefault();
    setError('');
    setLoading(true);

    try {
      const data = await apiFetch('/login', {
        method: 'POST',
        body: JSON.stringify(form),
      });
      setToken(data.access_token);
      navigate('/pc-specs');
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="auth-layout">
      <div className="auth-copy">
        <p className="eyebrow">ProSpace</p>
        <h1>Check if your PC can run the games you want to play.</h1>
        <p>
          Sign in to save your hardware profile, browse supported games, and run quick compatibility checks.
        </p>
      </div>

      <form className="card auth-card" onSubmit={handleSubmit}>
        <h2>Login</h2>
        <label className="field">
          <span>Email</span>
          <input
            type="email"
            value={form.email}
            onChange={(e) => setForm({ ...form, email: e.target.value })}
            placeholder="you@example.com"
            required
          />
        </label>
        <label className="field">
          <span>Password</span>
          <input
            type="password"
            value={form.password}
            onChange={(e) => setForm({ ...form, password: e.target.value })}
            placeholder="Enter password"
            required
          />
        </label>
        {error && <p className="form-error">{error}</p>}
        <button type="submit" className="button button-primary" disabled={loading}>
          {loading ? 'Logging in...' : 'Login'}
        </button>
        <p className="muted-text">
          No account yet? <Link to="/register">Create one</Link>
        </p>
      </form>
    </section>
  );
}

export default LoginPage;
