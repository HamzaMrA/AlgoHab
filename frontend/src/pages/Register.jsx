import { useState } from "react";
import { useNavigate } from "react-router-dom";

import { registerRequest } from "../api.js";
import { useAuth } from "../context/AuthContext.jsx";

export default function Register() {
  const navigate = useNavigate();
  const { login } = useAuth();
  const [step, setStep] = useState(1);
  const [form, setForm] = useState({
    name: "",
    lastname: "",
    email: "",
    password: "",
    job: "",
    job_experience: "",
    gender: "",
    favorite_algorithm: ""
  });
  const [passwordConfirm, setPasswordConfirm] = useState("");
  const [error, setError] = useState("");
  const hasUppercase = /[A-Z]/.test(form.password);
  const hasNumber = /\d/.test(form.password);
  const passwordsMatch =
    form.password.length > 0 &&
    passwordConfirm.length > 0 &&
    form.password === passwordConfirm;

  const updateField = (field) => (event) => {
    setForm((prev) => ({ ...prev, [field]: event.target.value }));
  };

  const resolveRegisterError = (err) => {
    const detail = err?.response?.data?.detail;
    if (Array.isArray(detail)) {
      return detail.map((item) => item?.msg).filter(Boolean).join(" ");
    }
    if (typeof detail === "string" && detail.trim()) {
      return detail;
    }
    if (!err?.response) {
      return "Sunucuya baglanti kurulamadi.";
    }
    return "Kayit basarisiz. Alanlari kontrol et.";
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    if (step === 1) {
      handleNext();
      return;
    }
    setError("");
    if (!/^(?=.*[A-Z])(?=.*\d).+$/.test(form.password)) {
      setError("Sifre en az 1 buyuk harf ve 1 sayi icermeli.");
      return;
    }
    if (form.password !== passwordConfirm) {
      setError("Sifreler eslesmiyor.");
      return;
    }
    try {
      await registerRequest(form);
      await login(form.email, form.password);
      navigate("/");
    } catch (err) {
      setError(resolveRegisterError(err));
    }
  };

  const handleNext = () => {
    setError("");
    const requiredFields = [
      "name",
      "lastname",
      "email",
      "job",
      "job_experience",
      "gender",
      "favorite_algorithm"
    ];
    const missing = requiredFields.some((field) => !String(form[field]).trim());
    if (missing) {
      setError("Lutfen tum bilgileri doldurun.");
      return;
    }
    setStep(2);
  };

  const handleBack = () => {
    setError("");
    setStep(1);
  };

  return (
    <div className="panel fade-in" style={{ maxWidth: "560px", margin: "0 auto" }}>
      <h2 className="card-title">Kayit Ol</h2>
      <div className="form-step">
        <span className={`step-pill ${step === 1 ? "active" : ""}`}>
          1. Bilgiler
        </span>
        <span className={`step-pill ${step === 2 ? "active" : ""}`}>
          2. Sifre
        </span>
      </div>
      {error && <div className="alert">{error}</div>}
      <form className="form-grid" onSubmit={handleSubmit}>
        {step === 1 ? (
          <>
            <input className="input" placeholder="Ad" value={form.name} onChange={updateField("name")} required />
            <input className="input" placeholder="Soyad" value={form.lastname} onChange={updateField("lastname")} required />
            <input className="input" placeholder="E-posta" type="email" value={form.email} onChange={updateField("email")} required />
            <input className="input" placeholder="Meslek" value={form.job} onChange={updateField("job")} required />
            <select className="select" value={form.job_experience} onChange={updateField("job_experience")} required>
              <option value="" disabled>
                Deneyim (yil)
              </option>
              <option value="0-1">0-1 yil</option>
              <option value="1-3">1-3 yil</option>
              <option value="3-5">3-5 yil</option>
              <option value="5-10">5-10 yil</option>
              <option value="10-20">10-20 yil</option>
            </select>
            <select className="select" value={form.gender} onChange={updateField("gender")} required>
              <option value="" disabled>
                Cinsiyet
              </option>
              <option value="erkek">Erkek</option>
              <option value="kadin">Kadin</option>
            </select>
            <input className="input" placeholder="Favori algoritma" value={form.favorite_algorithm} onChange={updateField("favorite_algorithm")} required />
            <div className="form-actions">
              <button className="button" type="button" onClick={handleNext}>
                Devam
              </button>
            </div>
          </>
        ) : (
          <>
            <div className="form-section">Sifre belirleme</div>
            <input className="input" placeholder="Sifre giriniz" type="password" value={form.password} onChange={updateField("password")} required />
            <input className="input" placeholder="Sifrenizi tekrar giriniz" type="password" value={passwordConfirm} onChange={(event) => setPasswordConfirm(event.target.value)} required />
            <div className="form-help">Sifre kurallari</div>
            <div className="rule-list">
              <div className={`rule-item ${hasUppercase ? "rule-ok" : "rule-bad"}`}>
                <span className="rule-label">En az 1 buyuk harf</span>
                <span className="rule-status">{hasUppercase ? "OK" : "Eksik"}</span>
              </div>
              <div className={`rule-item ${hasNumber ? "rule-ok" : "rule-bad"}`}>
                <span className="rule-label">En az 1 sayi</span>
                <span className="rule-status">{hasNumber ? "OK" : "Eksik"}</span>
              </div>
              <div className={`rule-item ${passwordsMatch ? "rule-ok" : "rule-bad"}`}>
                <span className="rule-label">Sifreler eslesiyor</span>
                <span className="rule-status">{passwordsMatch ? "OK" : "Eksik"}</span>
              </div>
            </div>
            <div className="form-actions">
              <button className="button secondary" type="button" onClick={handleBack}>
                Geri
              </button>
              <button className="button" type="submit">
                Kaydi tamamla
              </button>
            </div>
          </>
        )}
      </form>
    </div>
  );
}
