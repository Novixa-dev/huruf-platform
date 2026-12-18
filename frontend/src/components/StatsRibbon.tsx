import { Files, Landmark, Layers3, UsersRound } from "lucide-react";

const stats = [
  { value: "700,000+", label: "صفحة موثقة ومفهرسة", icon: Files },
  { value: "425,000+", label: "مخطوطة ووثيقة تاريخية", icon: Layers3 },
  { value: "34 شريكاً", label: "جامعات ومراكز بحوث وطنية", icon: Landmark },
  { value: "2,000,000", label: "صفحة طلبت حتى 2026م", note: "(أكثر من 3 تيرابايت)", icon: UsersRound },
];

const outline = "M46 3h970q19 0 24 13 9 2 11 11l13 18-13 18q-2 9-11 11-5 13-24 13H46q-19 0-24-13-9-2-11-11L0 45l11-18q2-9 11-11Q27 3 46 3Z";

export function StatsRibbon() {
  return (
    <section className="stats-section" id="statistics" aria-labelledby="statistics-title">
      <h2 id="statistics-title" className="sr-only">حروف بالأرقام</h2>
      <div className="stats-ribbon">
        <svg className="stats-frame" viewBox="-3 0 1070 90" preserveAspectRatio="none" aria-hidden="true">
          <defs>
            <linearGradient id="ribbon-gold" x2="0" y2="1">
              <stop stopColor="#ffe5a3" />
              <stop offset="1" stopColor="#e6a039" />
            </linearGradient>
          </defs>
          <path d={outline} fill="#fffdf9" fillOpacity=".96" stroke="#fffdf9" strokeWidth="7" vectorEffect="non-scaling-stroke" />
          <path d={outline} fill="none" stroke="url(#ribbon-gold)" strokeWidth="2" vectorEffect="non-scaling-stroke" />
        </svg>
        <dl className="stats-grid">
          {stats.map(({ value, label, note, icon: Icon }) => (
            <div className="stat" key={value}>
              <Icon size={36} strokeWidth={1.45} aria-hidden="true" />
              <div>
                <dt><bdi>{value}</bdi></dt>
                <dd>{label}{note && <small>{note}</small>}</dd>
              </div>
            </div>
          ))}
        </dl>
      </div>
    </section>
  );
}
