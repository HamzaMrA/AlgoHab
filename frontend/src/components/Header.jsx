import { Link, NavLink } from "react-router-dom";

import { useAuth } from "../context/AuthContext.jsx";

export default function Header() {
  const { user, logout } = useAuth();

  return (
    <header className="header">
      <Link className="brand" to="/">
        <span className="brand-badge">AH</span>
        AlgoHab
      </Link>
      <nav className="nav-links">
        <NavLink className="nav-pill" to="/">
          Algoritmalar
        </NavLink>
        {user && (
          <NavLink className="nav-pill" to="/profile">
            Profil
          </NavLink>
        )}
        {user && (user.role === "admin" || user.role === "moderator") && (
          <NavLink className="nav-pill nav-accent" to="/admin">
            Yonetim
          </NavLink>
        )}
        {user ? (
          <button className="nav-pill" type="button" onClick={logout}>
            Cikis
          </button>
        ) : (
          <>
            <NavLink className="nav-pill" to="/login">
              Giris
            </NavLink>
            <NavLink className="nav-pill" to="/register">
              Kayit Ol
            </NavLink>
          </>
        )}
        {user && (
          <span className="badge">
            AP: {user.ap_points}
          </span>
        )}
      </nav>
    </header>
  );
}
