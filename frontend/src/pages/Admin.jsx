import { useEffect, useState } from "react";

import {
  adminStats,
  adminUsers,
  createAlgorithm,
  createModerator,
  deleteAlgorithm,
  deleteUser,
  listAlgorithms
} from "../api.js";
import { useAuth } from "../context/AuthContext.jsx";

export default function Admin() {
  const { user } = useAuth();
  const [stats, setStats] = useState(null);
  const [users, setUsers] = useState([]);
  const [algorithms, setAlgorithms] = useState([]);
  const [error, setError] = useState("");
  const [moderatorForm, setModeratorForm] = useState({
    name: "",
    lastname: "",
    email: "",
    password: "",
    job: "",
    job_experience: "",
    gender: ""
  });
  const [algorithmForm, setAlgorithmForm] = useState({
    slug: "",
    title: "",
    category: "",
    summary: "",
    description: "",
    use_cases: "",
    pros_cons: "",
    cpp_code: "",
    image_key: ""
  });

  useEffect(() => {
    async function load() {
      try {
        const [statsData, usersData, algosData] = await Promise.all([
          adminStats(),
          adminUsers(),
          listAlgorithms({ limit: 200, sort: "new" })
        ]);
        setStats(statsData);
        setUsers(usersData);
        setAlgorithms(algosData);
      } catch (err) {
        setError("Yonetim verileri yuklenemedi.");
      }
    }
    load();
  }, []);

  const handleModeratorChange = (field) => (event) => {
    setModeratorForm((prev) => ({ ...prev, [field]: event.target.value }));
  };

  const handleAlgorithmChange = (field) => (event) => {
    setAlgorithmForm((prev) => ({ ...prev, [field]: event.target.value }));
  };

  const submitModerator = async (event) => {
    event.preventDefault();
    await createModerator(moderatorForm);
    setModeratorForm({
      name: "",
      lastname: "",
      email: "",
      password: "",
      job: "",
      job_experience: "",
      gender: ""
    });
    const usersData = await adminUsers();
    setUsers(usersData);
  };

  const submitAlgorithm = async (event) => {
    event.preventDefault();
    await createAlgorithm(algorithmForm);
    setAlgorithmForm({
      slug: "",
      title: "",
      category: "",
      summary: "",
      description: "",
      use_cases: "",
      pros_cons: "",
      cpp_code: "",
      image_key: ""
    });
    const algosData = await listAlgorithms({ limit: 200, sort: "new" });
    setAlgorithms(algosData);
  };

  const removeUser = async (id) => {
    await deleteUser(id);
    setUsers((prev) => prev.filter((item) => item.id !== id));
  };

  const removeAlgorithm = async (id) => {
    await deleteAlgorithm(id);
    setAlgorithms((prev) => prev.filter((item) => item.id !== id));
  };

  if (error) return <div className="alert">{error}</div>;

  return (
    <div className="fade-in">
      <h2 className="card-title">Yonetim Paneli</h2>
      {stats && (
        <div className="grid" style={{ marginBottom: "20px" }}>
          <div className="card">
            <strong>Kullanici</strong>
            <span>{stats.users_total}</span>
          </div>
          <div className="card">
            <strong>Algoritma</strong>
            <span>{stats.algorithms_total}</span>
          </div>
          <div className="card">
            <strong>Yorum</strong>
            <span>{stats.comments_total}</span>
          </div>
          <div className="card">
            <strong>Toplam Goruntuleme</strong>
            <span>{stats.total_views}</span>
          </div>
        </div>
      )}

      <section className="panel" style={{ marginBottom: "20px" }}>
        <h3 className="card-title">Kullanicilar</h3>
        <table className="table">
          <thead>
            <tr>
              <th>Ad</th>
              <th>E-posta</th>
              <th>Rol</th>
              <th></th>
            </tr>
          </thead>
          <tbody>
            {users.map((u) => (
              <tr key={u.id}>
                <td>
                  {u.name} {u.lastname}
                </td>
                <td>{u.email}</td>
                <td><span className="tag">{u.role}</span></td>
                <td>
                  {user.role === "admin" || u.role !== "admin" ? (
                    <button className="button secondary" onClick={() => removeUser(u.id)}>
                      Sil
                    </button>
                  ) : null}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>

      {user.role === "admin" && (
        <section className="panel" style={{ marginBottom: "20px" }}>
          <h3 className="card-title">Moderator Ekle</h3>
          <form className="form-grid" onSubmit={submitModerator}>
            <input className="input" placeholder="Ad" value={moderatorForm.name} onChange={handleModeratorChange("name")} required />
            <input className="input" placeholder="Soyad" value={moderatorForm.lastname} onChange={handleModeratorChange("lastname")} required />
            <input className="input" placeholder="E-posta" type="email" value={moderatorForm.email} onChange={handleModeratorChange("email")} required />
            <input className="input" placeholder="Sifre" type="password" value={moderatorForm.password} onChange={handleModeratorChange("password")} required />
            <input className="input" placeholder="Meslek" value={moderatorForm.job} onChange={handleModeratorChange("job")} required />
            <input className="input" placeholder="Deneyim" value={moderatorForm.job_experience} onChange={handleModeratorChange("job_experience")} required />
            <input className="input" placeholder="Cinsiyet" value={moderatorForm.gender} onChange={handleModeratorChange("gender")} required />
            <button className="button" type="submit">
              Moderator ekle
            </button>
          </form>
        </section>
      )}

      {user.role === "admin" && (
        <section className="panel" style={{ marginBottom: "20px" }}>
          <h3 className="card-title">Algoritma Ekle</h3>
          <form className="form-grid" onSubmit={submitAlgorithm}>
            <input className="input" placeholder="Slug" value={algorithmForm.slug} onChange={handleAlgorithmChange("slug")} required />
            <input className="input" placeholder="Baslik" value={algorithmForm.title} onChange={handleAlgorithmChange("title")} required />
            <input className="input" placeholder="Kategori" value={algorithmForm.category} onChange={handleAlgorithmChange("category")} required />
            <input className="input" placeholder="Ozet" value={algorithmForm.summary} onChange={handleAlgorithmChange("summary")} required />
            <textarea className="textarea" placeholder="Aciklama" value={algorithmForm.description} onChange={handleAlgorithmChange("description")} required />
            <textarea className="textarea" placeholder="Kullanim alanlari" value={algorithmForm.use_cases} onChange={handleAlgorithmChange("use_cases")} required />
            <textarea className="textarea" placeholder="Art/Eksi" value={algorithmForm.pros_cons} onChange={handleAlgorithmChange("pros_cons")} required />
            <textarea className="textarea" placeholder="C++ kod" value={algorithmForm.cpp_code} onChange={handleAlgorithmChange("cpp_code")} required />
            <input className="input" placeholder="image_key (search/sort/graph/ds/string/dp/math/tech)" value={algorithmForm.image_key} onChange={handleAlgorithmChange("image_key")} required />
            <button className="button" type="submit">
              Algoritma ekle
            </button>
          </form>
        </section>
      )}

      {user.role === "admin" && (
        <section className="panel">
          <h3 className="card-title">Algoritma Listesi</h3>
          <table className="table">
            <thead>
              <tr>
                <th>Baslik</th>
                <th>Kategori</th>
                <th>Goruntuleme</th>
                <th></th>
              </tr>
            </thead>
            <tbody>
              {algorithms.map((algo) => (
                <tr key={algo.id}>
                  <td>{algo.title}</td>
                  <td>{algo.category}</td>
                  <td>{algo.view_count}</td>
                  <td>
                    <button className="button secondary" onClick={() => removeAlgorithm(algo.id)}>
                      Sil
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </section>
      )}
    </div>
  );
}
