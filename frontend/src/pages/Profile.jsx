import { useEffect, useState } from "react";

import { updateMe } from "../api.js";
import { useAuth } from "../context/AuthContext.jsx";

export default function Profile() {
  const { user, refreshMe } = useAuth();
  const [form, setForm] = useState({
    job: "",
    job_experience: "",
    gender: "",
    favorite_algorithm: ""
  });
  const [message, setMessage] = useState("");

  useEffect(() => {
    if (user) {
      setForm({
        job: user.job || "",
        job_experience: user.job_experience || "",
        gender: user.gender || "",
        favorite_algorithm: user.favorite_algorithm || ""
      });
    }
  }, [user]);

  if (!user) return null;

  const updateField = (field) => (event) => {
    setForm((prev) => ({ ...prev, [field]: event.target.value }));
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    await updateMe(form);
    await refreshMe();
    setMessage("Profil guncellendi.");
  };

  return (
    <div className="panel fade-in" style={{ maxWidth: "600px", margin: "0 auto" }}>
      <h2 className="card-title">Profil</h2>
      <div className="profile-summary">
        <div className="stat-row">
          <span>Ad Soyad</span>
          <span>{user.name} {user.lastname}</span>
        </div>
        <div className="stat-row">
          <span>E-posta</span>
          <span>{user.email}</span>
        </div>
        <div className="stat-row">
          <span>AP Puani</span>
          <span>{user.ap_points}</span>
        </div>
        <div className="stat-row">
          <span>Rol</span>
          <span>{user.role}</span>
        </div>
      </div>
      {message && <div className="badge">{message}</div>}
      <form className="form-grid" onSubmit={handleSubmit}>
        <input className="input" placeholder="Meslek" value={form.job} onChange={updateField("job")} />
        <input className="input" placeholder="Deneyim (yil/ay)" value={form.job_experience} onChange={updateField("job_experience")} />
        <input className="input" placeholder="Cinsiyet" value={form.gender} onChange={updateField("gender")} />
        <input className="input" placeholder="Favori algoritma" value={form.favorite_algorithm} onChange={updateField("favorite_algorithm")} />
        <button className="button" type="submit">
          Guncelle
        </button>
      </form>
    </div>
  );
}
