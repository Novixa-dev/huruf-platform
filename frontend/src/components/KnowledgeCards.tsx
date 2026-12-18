import type { Collection } from "./collections";

export function KnowledgeCards({ items, onOpen, onReset }: {
  items: readonly Collection[];
  onOpen: (item: Collection) => void;
  onReset: () => void;
}) {
  if (items.length === 0) {
    return (
      <div className="empty-collections" role="status">
        <p>لا توجد مجموعات مطابقة للبحث.</p>
        <button type="button" onClick={onReset}>عرض كل المجموعات</button>
      </div>
    );
  }

  return (
    <div className="knowledge-cards">
      {items.map(({ icon: Icon, ...item }) => (
        <button className="knowledge-card" key={item.id} type="button" onClick={() => onOpen({ ...item, icon: Icon })}>
          <span className={`card-image card-image--${item.image}`} aria-hidden="true" />
          <span className="card-icon"><Icon size={25} strokeWidth={1.8} aria-hidden="true" /></span>
          <span className="card-copy"><strong>{item.title}</strong><span>{item.description}</span></span>
        </button>
      ))}
    </div>
  );
}
