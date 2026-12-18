import { ChevronDown, LayoutGrid, Search, SlidersHorizontal } from "lucide-react";
import { useState, type FormEvent } from "react";
import { collections, type Category } from "./collections";
import { StatsRibbon } from "./StatsRibbon";

const archPath = "M358 410V331C358 239 416 153 537 124 566 60 667 23 813 25c125 2 215 28 269-24 55 52 144 26 270 24 145-2 247 35 275 99 122 29 180 115 180 207v79";

function HeroArtwork() {
  return (
    <div className="hero-artwork" aria-hidden="true">
      <svg className="hero-geometry" viewBox="0 0 2172 724" preserveAspectRatio="none">
        <defs>
          <pattern id="arabesque" width="44" height="44" patternUnits="userSpaceOnUse">
            <path d="M22 0 27 14 44 22 27 29 22 44 16 29 0 22 16 14Z M0 0l11 11m33-11L33 11M0 44l11-11m33 11L33 33" fill="none" stroke="#bd9857" strokeWidth=".7" />
          </pattern>
          <radialGradient id="arch-cream">
            <stop stopColor="#fffdf9" />
            <stop offset="1" stopColor="#f4efe4" />
          </radialGradient>
          <linearGradient id="arch-stroke" x2="0" y2="1">
            <stop stopColor="#fff8e2" />
            <stop offset=".25" stopColor="#d4af37" />
            <stop offset="1" stopColor="#d4af37" stopOpacity="0" />
          </linearGradient>
        </defs>
        <path d="M390 0h1392v128H390z" fill="url(#arabesque)" opacity=".11" />
        <path d={archPath} fill="url(#arch-cream)" fillOpacity=".12" stroke="url(#arch-stroke)" strokeWidth="10" opacity=".53" />
        <path d={archPath} fill="none" stroke="#6c8567" strokeWidth="3" opacity=".34" />
        <path d="M1150 724c362-6 774-131 1022-239v19c-272 124-663 223-1022 220Z" fill="#dfb458" opacity=".24" />
        <path d="M1240 718c368-49 677-145 932-226v-17c-273 91-648 205-932 243Z" fill="#7e9a7a" opacity=".26" />
      </svg>
    </div>
  );
}

export function Ornament({ className }: { className?: string }) {
  return (
    <svg aria-hidden="true" className={className} viewBox="0 0 286 18" preserveAspectRatio="none" fill="none">
      <defs><linearGradient id={className} gradientUnits="userSpaceOnUse" x1="0" x2="286"><stop stopColor="#d9890d" stopOpacity="0" /><stop offset=".5" stopColor="#d9890d" /><stop offset="1" stopColor="#d9890d" stopOpacity="0" /></linearGradient></defs>
      <path d="M0 9h286" stroke={`url(#${className})`} strokeWidth="1.5" />
      <path d="m143 1 8 8-8 8-8-8Zm-11 4 4 4-4 4-4-4Zm22 0 4 4-4 4-4-4Z" fill="#faf8f4" stroke="#ca820e" strokeWidth="1.5" />
      <path d="m143 5 4 4-4 4-4-4Z" fill="#dc9b31" />
    </svg>
  );
}

export function HeroArch({ category, onCategory, onSearch }: {
  category: Category;
  onCategory: (category: Category) => void;
  onSearch: (query: string, exclude: string) => void;
}) {
  const [query, setQuery] = useState("");
  const [exclude, setExclude] = useState("");
  const [advanced, setAdvanced] = useState(false);
  const allCategoriesLabel = "كل الأنواع";
  const categoryLabel = collections.find((item) => item.id === category)?.title ?? allCategoriesLabel;

  const submit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    onSearch(query, advanced ? exclude : "");
  };

  return (
    <section className="hero relative isolate" aria-labelledby="hero-title">
      <HeroArtwork />
      <div className="hero-content relative z-20">
        <div className="hero-badge">أول بنك معلومات إلكتروني متكامل للتراث والوثائق اليمنية</div>
        <h1 id="hero-title"><span>حروف</span><span className="hero-title-divider" aria-hidden="true" /> البنك المعرفي للتراث والوثائق اليمنية</h1>
        <Ornament className="hero-ornament" />
        <p className="hero-poem">تراثٌ في بطونِ الكُتُب.. واجتمعَت بين يديك</p>
        <p className="hero-description">أكثر من 700,000 صفحة موثقة ومفهرسة علمياً من نفائس المخطوطات، الوثائق التاريخية، الكتب النادرة، الصحف اليمنية، والرسائل الأكاديمية — بالشراكة مع الجامعات ومراكز البحوث اليمنية.</p>

        <form className="search-form" role="search" onSubmit={submit}>
          <div className="search-box">
            <label className="category-select">
              <LayoutGrid size={19} aria-hidden="true" />
              <span className="sr-only">نوع المحتوى</span>
              <span className="category-label" aria-hidden="true">{categoryLabel}</span>
              <select value={category} onChange={(event) => onCategory(event.target.value as Category)}>
                <option value="all">{allCategoriesLabel}</option>
                {collections.map((item) => <option key={item.id} value={item.id}>{item.title}</option>)}
              </select>
              <ChevronDown size={15} aria-hidden="true" />
            </label>
            <div className="search-input">
              <button type="submit" aria-label="بحث"><Search size={22} /></button>
              <input id="library-search" type="search" aria-label="ابحث في المكتبة" value={query} onChange={(event) => setQuery(event.target.value)} placeholder="ابحث بالعنوان، المؤلف، أو الكلمات المفتاحية في الكنز التاريخي..." />
            </div>
            <button className="advanced-button" type="button" aria-expanded={advanced} aria-controls="advanced-search" onClick={() => setAdvanced(!advanced)}>
              <SlidersHorizontal size={21} aria-hidden="true" />
              <span>بحث متقدم</span>
            </button>
          </div>
          <div className="advanced-panel" id="advanced-search" hidden={!advanced}>
            <label htmlFor="exclude-term">استبعد كلمة</label>
            <input id="exclude-term" value={exclude} onChange={(event) => setExclude(event.target.value)} />
            <button type="submit">عرض النتائج</button>
          </div>
        </form>
        <div className="filters" aria-label="تصفية المحتوى">
          {collections.filter((item) => item.id !== "research").map((item) => (
            <button key={item.id} type="button" aria-pressed={category === item.id} onClick={() => onCategory(category === item.id ? "all" : item.id)}>
              <item.filterIcon size={17} aria-hidden="true" />
              <span>{item.filter}</span>
            </button>
          ))}
        </div>
        <StatsRibbon />
      </div>
    </section>
  );
}
