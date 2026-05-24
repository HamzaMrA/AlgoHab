import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

import { useAuth } from "../context/AuthContext.jsx";

export default function Login() {
  const navigate = useNavigate();
  const { login } = useAuth();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (event) => {
    event.preventDefault();
    setError("");
    try {
      const me = await login(email, password);
      if (me && (me.role === "admin" || me.role === "moderator")) {
        navigate("/admin");
        return;
      }
      navigate("/");
    } catch (err) {
      setError("Giris basarisiz. Bilgileri kontrol et.");
    }
  };

  return (
    <div className="panel fade-in" style={{ maxWidth: "420px", margin: "0 auto" }}>
      <h2 className="card-title">Giris</h2>
      {error && <div className="alert">{error}</div>}
      <form className="form-grid" onSubmit={handleSubmit}>
        <input
          className="input"
          placeholder="E-posta"
          type="email"
          value={email}
          onChange={(event) => setEmail(event.target.value)}
          required
        />
        <input
          className="input"
          placeholder="Sifre"
          type="password"
          value={password}
          onChange={(event) => setPassword(event.target.value)}
          required
        />
        <button className="button" type="submit">
          Giris yap
        </button>
        <Link className="button secondary" to="/register">
          Kayit ol
        </Link>
      </form>
    </div>
  );
}
