import { useEffect, useState } from "react";

import { listAlgorithms } from "../api.js";
import AlgorithmCard from "../components/AlgorithmCard.jsx";

export default function Home() {
  const [algorithms, setAlgorithms] = useState([]);
  const [query, setQuery] = useState("");
  const [sort, setSort] = useState("new");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const fetchAlgorithms = async (options = {}) => {
    setLoading(true);
    setError(null);
    try {
      const data = await listAlgorithms({
        q: (options.q ?? query) || undefined,
        sort: options.sort ?? sort
      });
      setAlgorithms(data);
    } catch (err) {
      setError("Algoritmalar yuklenemedi.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchAlgorithms({ sort });
  }, [sort]);

  const handleSearch = (event) => {
    event.preventDefault();
    fetchAlgorithms({ q: query, sort });
  };

  return (
    <div className="fade-in">
      <section className="hero">
        <div className="hero-card">
          <h1>AlgoHab</h1>
          <p>
            AlgoHab, algoritma ve veri yapilari icin profesyonel bir bilgi ve
            uygulama merkezidir. Net aciklamalar, temiz kod ornekleri ve surekli
            guncellenen icerikler ile dogru cozumlere hizli ulas.
          </p>
          <form className="search-bar" onSubmit={handleSearch}>
            <input
              className="input"
              placeholder="Algoritma ara..."
              value={query}
              onChange={(event) => setQuery(event.target.value)}
            />
            <select
              className="select"
              value={sort}
              onChange={(event) => setSort(event.target.value)}
            >
              <option value="new">Yeni eklenen</option>
              <option value="views">Goruntuleme</option>
              <option value="az">A-Z</option>
            </select>
            <button className="button" type="submit">
              Ara
            </button>
          </form>
        </div>
        <div className="hero-card">
          <div className="stat-row">
            <span>Odak</span>
            <span>Algoritma, veri, teknik</span>
          </div>
          <div className="stat-row">
            <span>Rol Sistemi</span>
            <span>Admin / Moderator / User</span>
          </div>
          <div className="stat-row">
            <span>Odul</span>
            <span>AP puanlari</span>
          </div>
          <div className="stat-row">
            <span>Hedef</span>
            <span>Surekli genisleyen kutuphane</span>
          </div>
        </div>
      </section>

      {error && <div className="alert">{error}</div>}

      {loading ? (
        <div className="panel">Yukleniyor...</div>
      ) : (
        <div className="grid">
          {algorithms.map((algorithm) => (
            <AlgorithmCard key={algorithm.id} algorithm={algorithm} />
          ))}
        </div>
      )}
    </div>
  );
}
