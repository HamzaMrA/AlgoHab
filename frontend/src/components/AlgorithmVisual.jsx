export default function AlgorithmVisual({ type }) {
  switch (type) {
    case "search":
      return (
        <svg width="64" height="64" viewBox="0 0 64 64" fill="none">
          <circle cx="28" cy="28" r="14" stroke="#ffb454" strokeWidth="4" />
          <line x1="39" y1="39" x2="56" y2="56" stroke="#ffb454" strokeWidth="4" strokeLinecap="round" />
        </svg>
      );
    case "sort":
      return (
        <svg width="64" height="64" viewBox="0 0 64 64" fill="none">
          <rect x="10" y="38" width="10" height="16" rx="2" fill="#ffb454" />
          <rect x="28" y="28" width="10" height="26" rx="2" fill="#4dd6a1" />
          <rect x="46" y="18" width="10" height="36" rx="2" fill="#ff8f4b" />
        </svg>
      );
    case "graph":
      return (
        <svg width="64" height="64" viewBox="0 0 64 64" fill="none">
          <circle cx="14" cy="14" r="6" fill="#4dd6a1" />
          <circle cx="50" cy="18" r="6" fill="#ffb454" />
          <circle cx="20" cy="46" r="6" fill="#ff8f4b" />
          <circle cx="50" cy="46" r="6" fill="#a7b0bd" />
          <line x1="18" y1="18" x2="44" y2="20" stroke="#4b5563" strokeWidth="3" />
          <line x1="18" y1="18" x2="22" y2="40" stroke="#4b5563" strokeWidth="3" />
          <line x1="26" y1="44" x2="44" y2="44" stroke="#4b5563" strokeWidth="3" />
          <line x1="50" y1="24" x2="50" y2="40" stroke="#4b5563" strokeWidth="3" />
        </svg>
      );
    case "ds":
      return (
        <svg width="64" height="64" viewBox="0 0 64 64" fill="none">
          <rect x="10" y="14" width="44" height="10" rx="4" fill="#ffb454" />
          <rect x="10" y="28" width="44" height="10" rx="4" fill="#4dd6a1" />
          <rect x="10" y="42" width="44" height="10" rx="4" fill="#ff8f4b" />
        </svg>
      );
    case "string":
      return (
        <svg width="64" height="64" viewBox="0 0 64 64" fill="none">
          <rect x="8" y="18" width="48" height="8" rx="4" fill="#ffb454" />
          <rect x="8" y="30" width="32" height="8" rx="4" fill="#4dd6a1" />
          <rect x="8" y="42" width="40" height="8" rx="4" fill="#ff8f4b" />
        </svg>
      );
    case "dp":
      return (
        <svg width="64" height="64" viewBox="0 0 64 64" fill="none">
          <rect x="12" y="12" width="12" height="12" fill="#ffb454" />
          <rect x="28" y="12" width="12" height="12" fill="#4dd6a1" />
          <rect x="44" y="12" width="8" height="12" fill="#ff8f4b" />
          <rect x="12" y="28" width="12" height="12" fill="#4dd6a1" />
          <rect x="28" y="28" width="12" height="12" fill="#ffb454" />
          <rect x="44" y="28" width="8" height="12" fill="#4dd6a1" />
          <rect x="12" y="44" width="12" height="8" fill="#ff8f4b" />
          <rect x="28" y="44" width="12" height="8" fill="#4dd6a1" />
          <rect x="44" y="44" width="8" height="8" fill="#ffb454" />
        </svg>
      );
    case "math":
      return (
        <svg width="64" height="64" viewBox="0 0 64 64" fill="none">
          <path
            d="M18 12h28v8H28l10 12-10 12h18v8H18l12-20-12-20z"
            fill="#ffb454"
          />
        </svg>
      );
    default:
      return (
        <svg width="64" height="64" viewBox="0 0 64 64" fill="none">
          <rect x="12" y="12" width="40" height="40" rx="10" fill="#4dd6a1" />
        </svg>
      );
  }
}
