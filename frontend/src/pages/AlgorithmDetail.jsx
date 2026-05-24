import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";

import {
  copyAlgorithm,
  createComment,
  getAlgorithm,
  listComments,
  viewAlgorithm
} from "../api.js";
import AlgorithmVisual from "../components/AlgorithmVisual.jsx";
import { useAuth } from "../context/AuthContext.jsx";

export default function AlgorithmDetail() {
  const { slug } = useParams();
  const { user, refreshMe } = useAuth();
  const [algorithm, setAlgorithm] = useState(null);
  const [comments, setComments] = useState([]);
  const [commentText, setCommentText] = useState("");
  const [copyMessage, setCopyMessage] = useState("");
  const [pageError, setPageError] = useState(null);
  const [commentError, setCommentError] = useState("");

  useEffect(() => {
    async function load() {
      try {
        const data = await getAlgorithm(slug);
        setAlgorithm(data);
        const viewResult = await viewAlgorithm(slug);
        if (viewResult?.view_count) {
          setAlgorithm((prev) => (prev ? { ...prev, view_count: viewResult.view_count } : prev));
        }
        if (viewResult?.points_awarded > 0) {
          await refreshMe();
        }
        const commentData = await listComments(slug);
        setComments(commentData);
      } catch (err) {
        setPageError("Algoritma yuklenemedi.");
      }
    }
    load();
  }, [slug]);

  const handleCopy = async () => {
    if (!algorithm) return;
    await navigator.clipboard.writeText(algorithm.cpp_code);
    if (!user) {
      setCopyMessage("Kod kopyalandi. AP icin giris yapmalisin.");
      return;
    }
    const result = await copyAlgorithm(slug);
    if (result.points_awarded > 0) {
      await refreshMe();
      setCopyMessage(`Kod kopyalandi. +${result.points_awarded} AP kazandin.`);
    } else {
      setCopyMessage("Kod kopyalandi. AP gunluk limit dolu.");
    }
  };

  const handleComment = async (event) => {
    event.preventDefault();
    if (!commentText.trim()) return;
    try {
      const newComment = await createComment(slug, { content: commentText });
      setComments((prev) => [newComment, ...prev]);
      setCommentText("");
      setCommentError("");
    } catch (err) {
      setCommentError("Yorum icin yeterli AP yok veya giris yapilmadi.");
    }
  };

  if (pageError) return <div className="alert">{pageError}</div>;
  if (!algorithm) return <div className="panel">Yukleniyor...</div>;

  const useCases = algorithm.use_cases.split("\n").filter(Boolean);
  const prosCons = algorithm.pros_cons.split("\n").filter(Boolean);

  return (
    <div className="fade-in">
      <section className="panel">
        <div className="detail-layout">
          <div>
            <h1 className="card-title">{algorithm.title}</h1>
            <p className="card-meta">
              <span>{algorithm.category}</span>
              <span>{algorithm.view_count} goruntuleme</span>
            </p>
            <p>{algorithm.description}</p>
            <div className="badge">Kullanim alanlari</div>
            <ul>
              {useCases.map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
            <div className="badge">Art / Eksi</div>
            <ul>
              {prosCons.map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
          </div>
          <div className="panel">
            <AlgorithmVisual type={algorithm.image_key} />
            <div className="stat-row">
              <span>Slug</span>
              <span>{algorithm.slug}</span>
            </div>
            <div className="stat-row">
              <span>Kategori</span>
              <span>{algorithm.category}</span>
            </div>
            <div className="stat-row">
              <span>Eklenme</span>
              <span>{new Date(algorithm.created_at).toLocaleDateString()}</span>
            </div>
          </div>
        </div>
      </section>

      <section className="panel" style={{ marginTop: "20px" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <h2 className="card-title">C++ Kod</h2>
          <button className="button" type="button" onClick={handleCopy}>
            Kodu kopyala
          </button>
        </div>
        {copyMessage && <p>{copyMessage}</p>}
        <pre className="code-block">
          <code>{algorithm.cpp_code}</code>
        </pre>
      </section>

      <section className="panel" style={{ marginTop: "20px" }}>
        <h2 className="card-title">Yorumlar</h2>
        {commentError && <div className="alert">{commentError}</div>}
        {user ? (
          <form className="form-grid" onSubmit={handleComment}>
            <textarea
              className="textarea"
              value={commentText}
              onChange={(event) => setCommentText(event.target.value)}
              placeholder="Yorumunu yaz..."
            />
            <button className="button" type="submit">
              Yorum ekle
            </button>
          </form>
        ) : (
          <p>Yorum yapmak icin giris yapmalisin.</p>
        )}
        <div className="form-grid" style={{ marginTop: "16px" }}>
          {comments.map((comment) => (
            <div key={comment.id} className="card">
              <strong>
                {comment.user.name} {comment.user.lastname}
              </strong>
              <span className="card-meta">
                {new Date(comment.created_at).toLocaleString()}
              </span>
              <p>{comment.content}</p>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
