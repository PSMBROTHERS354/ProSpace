import { Link, useLocation, useNavigate } from 'react-router-dom';
import { clearToken, getToken } from '../api/client.js';

function Navbar() {
  const navigate = useNavigate();
  const location = useLocation();
  const isLoggedIn = Boolean(getToken());

  function handleLogout() {
    clearToken();
    navigate('/login');
    window.location.reload();
  }

  const navLinkClass = ({ path }) =>
    location.pathname === path ? 'nav-link nav-link-active' : 'nav-link';

  return (
    <header className="site-header">
      <div className="site-header-inner">
        <Link to="/games" className="brand-link">
          <span className="brand-mark">P</span>
          <span>ProSpace</span>
        </Link>

        <nav className="site-nav">
          <Link to="/games" className={navLinkClass({ path: '/games' })}>
            Games
          </Link>
          <Link to="/pc-specs" className={navLinkClass({ path: '/pc-specs' })}>
            My PC
          </Link>
          {!isLoggedIn && (
            <>
              <Link to="/login" className={navLinkClass({ path: '/login' })}>
                Login
              </Link>
              <Link to="/register" className="button button-primary button-small">
                Register
              </Link>
            </>
          )}
          {isLoggedIn && (
            <button type="button" onClick={handleLogout} className="button button-secondary button-small">
              Logout
            </button>
          )}
        </nav>
      </div>
    </header>
  );
}

export default Navbar;
