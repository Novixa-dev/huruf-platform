import { useRef, useState } from "react";
import { BookOpen, Bot, ChevronDown, ChevronLeft, ChevronRight, Highlighter, List, Maximize, MessageSquare, Minus, Plus, Quote, Share2, Type } from "lucide-react";
import { Action, FeatureCard, MediaPanel, SectionTitle, type OpenPreview } from "./LibraryUI";

const chapters = [{ title: "المقدمة", page: 14 }, { title: "الباب الأول", page: 32 }, { title: "الباب الثاني", page: 88 }, { title: "الباب الثالث", page: 149 }];
const chapterTexts = [
  "مقدمة توضيحية عن فهرسة المخطوطات وإتاحة المعرفة اليمنية للباحثين.",
  "نموذج لباب يتناول حفظ المصادر القديمة وترتيبها.",
  "نموذج لباب يتناول وصف المخطوطات ودراسة مادتها.",
  "نموذج لباب يتناول توثيق المصادر والاستفادة منها في البحث.",
];

export function LibraryReader({ open }: { open: OpenPreview }) {
  const reader = useRef<HTMLDivElement>(null);
  const [zoom, setZoom] = useState(100);
  const [page, setPage] = useState(14);
  const [highlight, setHighlight] = useState(true);
  const [notes, setNotes] = useState(false);
  const [note, setNote] = useState("");
  const [notice, setNotice] = useState("");
  const chapterIndex = chapters.reduce((active, item, index) => page >= item.page ? index : active, 0);
  const chapter = chapters[chapterIndex];

  async function copy(text: string, message: string) {
    try {
      await navigator.clipboard.writeText(text);
      setNotice(message);
    } catch {
      setNotice("تعذّر النسخ إلى الحافظة في هذا المتصفح.");
    }
  }

  return (
    <section className="library-section reader-section" id="library-reader" aria-labelledby="library-reader-title">
      <div className="library-inner">
        <SectionTitle id="library-reader-title" subtitle="قارئ رقمي متطور لقراءة المخطوطات والكتب والوثائق بجودة عالية">تجربة قراءة تليق بالباحث</SectionTitle>
        <div className="reader-layout">
          <div className="library-features">
            <FeatureCard title="تخصيص القراءة" icon={Type}>ضبط حجم الخط، ونمط العرض، ودرجة السطوع لراحة أفضل.</FeatureCard>
            <FeatureCard title="الملاحظات والتظليل" icon={Highlighter}>إضافة الملاحظات الشخصية وتظليل النصوص المهمة وتنظيمها.</FeatureCard>
            <FeatureCard title="الاقتباس والمشاركة" icon={Share2}>نسخ الاقتباسات الموثقة ومشاركتها بسهولة.</FeatureCard>
            <Action variant="green" icon={BookOpen} onClick={() => open({ title: "تعرف على القارئ", text: "استخدم فهرس المحتوى للتنقل، وأزرار التكبير لتغيير طريقة العرض، وأدوات التظليل والاقتباس في شريط الأدوات." })}>تعرف على القارئ</Action>
          </div>
          <div className="reader-frame library-surface" ref={reader} aria-label="عرض القارئ التوضيحي">
            <div className="reader-toolbar">
              <div className="reader-pagination">
                <BookOpen className="reader-book-mark" size={24} aria-hidden="true" />
                <div className="reader-tool-group" dir="ltr">
                  <button type="button" aria-label="الصفحة السابقة" disabled={page <= 1} onClick={() => setPage(page - 1)}><ChevronLeft size={17} /></button>
                  <output aria-label="رقم الصفحة">{page} / 236</output>
                  <button type="button" aria-label="الصفحة التالية" disabled={page >= 236} onClick={() => setPage(page + 1)}><ChevronRight size={17} /></button>
                </div>
              </div>
              <div className="reader-tool-group" dir="ltr">
                <button type="button" aria-label="تصغير" disabled={zoom <= 75} onClick={() => setZoom(zoom - 25)}><Minus size={17} /></button>
                <output aria-label="نسبة التكبير">{zoom}%</output>
                <button type="button" aria-label="تكبير" disabled={zoom >= 200} onClick={() => setZoom(zoom + 25)}><Plus size={17} /></button>
              </div>
              <div className="reader-tool-group">
                <button type="button" aria-label="الملاحظات" aria-pressed={notes} onClick={() => setNotes(!notes)}><MessageSquare size={18} /></button>
                <button type="button" aria-label="التظليل" aria-pressed={highlight} onClick={() => setHighlight(!highlight)}><Highlighter size={19} /></button>
                <button type="button" aria-label="نسخ اقتباس" onClick={() => void copy(`${chapterTexts[chapterIndex]} (حروف، ص ${page})`, "نُسخ الاقتباس.")}><Quote size={18} /></button>
                <button type="button" aria-label="نسخ رابط القارئ" onClick={() => void copy(new URL("#library-reader", window.location.href).href, "نُسخ رابط القارئ.")}><Share2 size={18} /></button>
                <button type="button" aria-label="ملء الشاشة" onClick={() => {
                  const request = document.fullscreenElement ? document.exitFullscreen() : reader.current?.requestFullscreen();
                  void request?.catch(() => setNotice("تعذّر فتح وضع ملء الشاشة."));
                }}><Maximize size={18} /></button>
              </div>
            </div>
            <div className="reader-body">
              <aside className="reader-toc">
                <h3><List size={17} aria-hidden="true" /> فهرس المحتوى</h3>
                {chapters.map((item, index) => <button key={item.title} type="button" aria-current={item === chapter ? "true" : undefined} onClick={() => setPage(item.page)}>{item.title}{index === 0 ? <BookOpen size={16} aria-hidden="true" /> : <ChevronDown size={15} aria-hidden="true" />}</button>)}
              </aside>
              <div className="reader-viewport" role="region" tabIndex={0} aria-label="صفحة المخطوط التوضيحية">
                <div className="reader-sheet" style={{ width: `${zoom}%` }}>
                  {chapterIndex === 0 ? <div className="reader-folio"><MediaPanel media="reader" />{highlight && <span className="reader-highlight" aria-hidden="true" />}</div> : <article><h3>{chapter.title}</h3>{highlight ? <mark>{chapterTexts[chapterIndex]}</mark> : <p>{chapterTexts[chapterIndex]}</p>}<small>عرض توضيحي · صفحة {page}</small></article>}
                </div>
              </div>
            </div>
            {notes && <label className="reader-notes">ملاحظاتك<textarea rows={2} value={note} onChange={(event) => setNote(event.target.value)} placeholder="أضف ملاحظة لهذه القراءة" /></label>}
            {notice && <p className="reader-notice" role="status">{notice}</p>}
          </div>
        </div>
        <aside className="ask-huruf library-surface">
          <h3><Bot size={42} aria-hidden="true" />اسأل حروف</h3>
          <p>مساعد معرفي ذكي للإجابة عن أسئلتك حول محتوى المكتبة الرقمية اليمنية، واستكشاف الكتب والوثائق ذات الصلة.</p>
        </aside>
      </div>
    </section>
  );
}
