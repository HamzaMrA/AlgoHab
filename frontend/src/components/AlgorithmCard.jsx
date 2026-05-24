import { Link } from "react-router-dom";

import AlgorithmVisual from "./AlgorithmVisual.jsx";

export default function AlgorithmCard({ algorithm }) {
  return (
    <Link to={`/algorithms/${algorithm.slug}`} className="card fade-in">
      <AlgorithmVisual type={algorithm.image_key} />
      <div>
        <h3 className="card-title">{algorithm.title}</h3>
        <p className="card-meta">
          <span>{algorithm.category}</span>
          <span>{algorithm.view_count} goruntuleme</span>
        </p>
      </div>
      <p>{algorithm.summary}</p>
    </Link>
  );
}
