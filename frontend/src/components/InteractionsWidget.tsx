import { Check, Share2 } from "lucide-react";

const interactions = [
  { title: "90-Narul-Contract-Facluge", status: "متاح" },
  { title: "مخطوطات الحركة الثقافية والتراثية في اليمن", status: "موثق" },
  { title: "تتبع التراجم العلمية والرحلات", status: "معتمد" },
  { title: "551 Royal Seal 551", status: "موثق" },
];

export function InteractionsWidget() {
  return (
    <section id="interactions" className="interactions-section section-shell" aria-labelledby="interactions-title">
      <h2 id="interactions-title" className="section-title"><Share2 size={24} aria-hidden="true" /> خريطة تفاعلات حروف <bdi>v2</bdi></h2>
      <ul className="interaction-grid">
        {interactions.map(({ title, status }) => (
          <li key={title}>
            <label>
              <span className="interaction-tick">
                <input type="checkbox" defaultChecked />
                <Check size={13} aria-hidden="true" />
              </span>
              <bdi>{title}</bdi>
              <span className="interaction-status">{status}<Check size={12} aria-hidden="true" /></span>
            </label>
          </li>
        ))}
      </ul>
    </section>
  );
}
