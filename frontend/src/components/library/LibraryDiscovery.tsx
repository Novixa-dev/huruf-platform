import { useState } from "react";
import { BookOpen, CalendarDays, Castle, ChevronLeft, FileStack, GraduationCap, Landmark, MapPin, UsersRound } from "lucide-react";
import { Action, Badge, LandscapeWave, MediaPanel, OrnamentalSubheading, SectionTitle, type OpenPreview } from "./LibraryUI";

const eras = [
  { title: "اليمن القديم", icon: Landmark, text: "مواد تمهيدية عن الممالك اليمنية القديمة والنقوش والمدن التاريخية." },
  { title: "العصور الإسلامية", icon: Castle, text: "مخطوطات ودراسات عن اليمن في العصور الإسلامية وتاريخ مراكزه العلمية." },
  { title: "اليمن الحديث", icon: BookOpen, text: "وثائق وصحف ودراسات تتناول المجتمع اليمني وتاريخه الحديث." },
];

const places = [
  { title: "صنعاء", x: 17.8, y: 52.8 },
  { title: "الحديدة", x: 8.7, y: 60.6 },
  { title: "عدن", x: 22.8, y: 87.3 },
  { title: "حضرموت", x: 60.2, y: 36.1 },
];

const scholars = [
  { title: "باحث في الوثائق", media: "scholar-1" },
  { title: "باحث في المخطوطات", media: "scholar-2" },
  { title: "مؤرخ للمدن اليمنية", media: "scholar-3" },
  { title: "باحث في التراث", media: "scholar-4" },
] as const;

const readingLists = [
  { title: "تاريخ اليمن", media: "cartography", icon: Landmark, text: "قائمة توضيحية لمصادر التاريخ اليمني والوثائق المرتبطة به." },
  { title: "التراث والمخطوطات", media: "manuscripts", icon: FileStack, text: "نماذج من المخطوطات ومصادر دراسة التراث اليمني." },
  { title: "الدراسات اليمنية", media: "books", icon: GraduationCap, text: "مختارات تمهيدية من الدراسات والرسائل المتعلقة باليمن." },
] as const;

const frameOutline = "M51 5H949Q967 5 972 43Q996 61 996 130v41q0 69-24 86-5 37-23 37H51q-18 0-23-37Q4 240 4 171v-41q0-69 24-87Q33 5 51 5Z";

export function LibraryDiscovery({ open }: { open: OpenPreview }) {
  const [era, setEra] = useState(0);
  const [place, setPlace] = useState<string>();
  return (
    <>
      <section className="library-inner library-section" id="discover-yemen" aria-labelledby="discover-yemen-title">
        <SectionTitle id="discover-yemen-title" subtitle="تجربة مستقبلية قيد التطوير">اكتشف اليمن عبر المعرفة</SectionTitle>
        <div className="discovery-frame library-surface">
          <svg className="discovery-frame-outline" viewBox="0 0 1000 300" preserveAspectRatio="none" aria-hidden="true">
            <path d={frameOutline} fill="#fcfbf8" fillOpacity=".75" stroke="#d9a74a" strokeWidth="8" vectorEffect="non-scaling-stroke" />
            <path d={frameOutline} fill="none" stroke="#fffdf3" strokeWidth="6" vectorEffect="non-scaling-stroke" />
            <path d={frameOutline} fill="none" stroke="#9bb68b" strokeWidth="3" vectorEffect="non-scaling-stroke" />
          </svg>
          <div className="discovery-map">
            <div className="yemen-map" aria-label="خريطة محافظات اليمن">
              {/* eslint-disable-next-line @next/next/no-img-element -- The vector map is sized by its viewBox. */}
              <img src="/images/yemen-governorates.svg" width="510" height="330" alt="خريطة توضيحية لليمن، مع سقطرى في رسم داخلي" />
              {places.map(({ title, x, y }) => <button type="button" key={title} style={{ left: `${x}%`, top: `${y}%` }} aria-label={title} aria-pressed={title === place} onClick={() => setPlace(title)}><MapPin size={23} /></button>)}
            </div>
            <div className="map-caption">
              {place && <output aria-live="polite">{place}</output>}
              <small>الحدود من <a href="https://www.geoboundaries.org/api/current/gbOpen/YEM/ADM1/">geoBoundaries</a> و<a href="https://www.openstreetmap.org/copyright">مساهمي OpenStreetMap</a> وWambacher، بموجب <a href="https://opendatacommons.org/licenses/odbl/1-0/">ODbL 1.0</a>.</small>
            </div>
          </div>
          <div className="timeline-panel">
            <OrnamentalSubheading>خط زمني لتاريخ اليمن</OrnamentalSubheading>
            <div className="timeline-nodes" role="group" aria-label="الفترة التاريخية">
              {eras.map(({ title, icon: Icon }, index) => <button key={title} type="button" aria-pressed={era === index} onClick={() => setEra(index)}><span><Icon size={30} aria-hidden="true" /></span>{title}</button>)}
            </div>
            <p className="sr-only" aria-live="polite">{eras[era].text}</p>
            <div className="timeline-actions">
              <Action variant="gold" icon={CalendarDays} onClick={() => open(eras[era])}>استكشف حسب الفترة</Action>
              <Action icon={MapPin} onClick={() => open({ title: place ?? "استكشف حسب المحافظة", text: place ? `استكشف مستقبلاً المواد المرتبطة بمحافظة ${place} ضمن خريطة حروف.` : "اختر موضعاً على الخريطة لعرض اسم المحافظة. ربط المواد بالمحافظات ضمن المرحلة الثانية." })}>استكشف حسب المحافظة</Action>
            </div>
          </div>
        </div>
      </section>
      <section className="library-inner library-section" id="authors" aria-labelledby="authors-title">
        <SectionTitle id="authors-title" subtitle="شخصيات أثرت في تاريخ اليمن ومعرفته وتراثه الفكري">المؤلفون والأعلام</SectionTitle>
        <div className="authors-layout">
          <div className="authors-grid">
            {scholars.map(({ title, media }) => (
              <button className="author-card" key={title} type="button" aria-label={title} onClick={() => open({ title, text: "صورة توضيحية لقسم المؤلفين والأعلام.", media })}>
                <MediaPanel media={media} /><Badge gold>عرض توضيحي</Badge>
              </button>
            ))}
          </div>
          <div className="authors-actions">
            <Action icon={UsersRound} variant="green" onClick={() => open({ title: "استكشف المؤلفين", text: "نماذج توضيحية لفهرس المؤلفين اليمنيين وربطهم بمؤلفاتهم داخل المكتبة." })}>استكشف المؤلفين</Action>
            <Action icon={BookOpen} onClick={() => open({ title: "تصفح الأعلام", text: "معاينة لقسم الأعلام اليمنيين وما يتصل بهم من أعمال ومصادر." })}>تصفّح الأعلام</Action>
          </div>
        </div>
      </section>
      <section className="library-section library-landscape" id="reading-lists" aria-labelledby="reading-lists-title">
        <div className="library-inner">
          <SectionTitle id="reading-lists-title" subtitle="مجموعات منتقاة وقوائم قراءة متخصصة في المعرفة اليمنية">المجموعات وقوائم القراءة</SectionTitle>
          <div className="reading-lists-grid">
            {readingLists.map(({ icon: Icon, ...item }) => (
              <button className="library-surface reading-list-card" key={item.title} type="button" onClick={() => open(item)}>
                <MediaPanel media={item.media} /><span className="reading-list-copy"><span><Icon size={22} /></span><strong>{item.title}</strong><span className="library-round-arrow"><ChevronLeft size={19} aria-hidden="true" /></span></span>
              </button>
            ))}
          </div>
        </div>
        <LandscapeWave />
      </section>
    </>
  );
}
