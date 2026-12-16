import { useState } from "react";
import { CalendarDays, ChevronDown, ChevronLeft, FileSearch, Layers3, MapPin, Search, SlidersHorizontal, UserRound } from "lucide-react";
import { Badge, FeatureCard, MediaPanel, SectionTitle, type OpenPreview } from "./LibraryUI";
import { searchWorks } from "./libraryData";

const facets = [
  { key: "category", label: "القسم", icon: Layers3 },
  { key: "author", label: "المؤلف", icon: UserRound },
  { key: "region", label: "المحافظة", icon: MapPin },
  { key: "year", label: "السنة", icon: CalendarDays },
] as const;

type Facet = (typeof facets)[number]["key"];
const defaults: Record<Facet, string> = { category: "", author: "", region: "", year: "" };

function normalizeSearch(value: string) {
  return value.replace(/[\u0640\u064b-\u065f\u0670]/g, "").replace(/[أإآ]/g, "ا").replace(/ى/g, "ي").trim().toLocaleLowerCase("ar");
}

export function LibrarySearch({ open }: { open: OpenPreview }) {
  const [query, setQuery] = useState("");
  const [filters, setFilters] = useState(defaults);
  const words = normalizeSearch(query).split(/\s+/).filter(Boolean);
  const filtering = words.length > 0 || Object.values(filters).some(Boolean);
  const results = searchWorks.filter((work) => {
    const corpus = normalizeSearch(`${work.title} ${work.text} ${work.keywords}`);
    return words.every((word) => corpus.includes(word)) &&
      facets.every(({ key }) => !filters[key] || filters[key] === work[key]);
  });

  return (
    <section className="library-section library-search-section" id="library-search-preview" aria-labelledby="library-search-title">
      <div className="library-inner">
        <SectionTitle id="library-search-title" subtitle="اعثر على مصادر المعرفة بدقة وسهولة">البحث في المعرفة اليمنية</SectionTitle>
        <div className="library-search-layout">
          <MediaPanel media="quill" className="search-scene" />
          <div className="library-surface demo-search" role="search" aria-label="البحث في المواد التوضيحية">
            <label className="demo-search-input">
              <Search size={25} aria-hidden="true" />
              <input type="search" aria-label="ابحث في كتب ووثائق المعرفة اليمنية" placeholder="ابحث في كتب ووثائق المعرفة اليمنية..." value={query} onChange={(event) => setQuery(event.target.value)} />
            </label>
            <div className="search-facets">
              {facets.map(({ key, label, icon: Icon }) => (
                <label key={key}>
                  <Icon size={19} aria-hidden="true" />
                  <select aria-label={label} value={filters[key]} onChange={(event) => setFilters({ ...filters, [key]: event.target.value })}>
                    <option value="">{label}</option>
                    {[...new Set(searchWorks.map((work) => work[key]))].map((value) => <option key={value} value={value}>{value}</option>)}
                  </select>
                  <ChevronDown size={16} aria-hidden="true" />
                </label>
              ))}
            </div>
            <div className="search-matches" aria-live="polite">
              {results.length ? results.slice(0, filtering ? undefined : 2).map((work) => (
                <button key={work.id} type="button" className="search-result" onClick={() => open(work)}>
                  <MediaPanel media={work.media} />
                  <span className="search-result-copy"><strong>{work.title}</strong><Badge gold>عرض توضيحي</Badge><span>{work.text}</span></span>
                  <span className="library-round-arrow"><ChevronLeft size={17} aria-hidden="true" /></span>
                </button>
              )) : <p className="library-empty">لا توجد نتائج مطابقة. <button type="button" onClick={() => { setQuery(""); setFilters(defaults); }}>مسح عوامل البحث</button></p>}
            </div>
          </div>
          <div className="library-features">
            <FeatureCard title="البحث داخل النصوص" icon={FileSearch}>العثور على الكلمات والعبارات ضمن محتوى الكتب والوثائق.</FeatureCard>
            <FeatureCard title="البحث بالمعنى" icon={Layers3}>اكتشاف المحتوى ذي الصلة باستخدام المعاني والمرادفات.</FeatureCard>
            <FeatureCard title="البحث المتقدم" icon={SlidersHorizontal}>تحديد معايير دقيقة للنتائج مثل القسم، والمحافظة، والسنة، ونوع المادة.</FeatureCard>
          </div>
        </div>
      </div>
    </section>
  );
}
