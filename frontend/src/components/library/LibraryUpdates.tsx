import { BookOpen, Download, FileText, Gift, Heart, Layers3, Megaphone, MessageCircle, MonitorSmartphone, Smartphone, RefreshCw, UsersRound } from "lucide-react";
import { Action, Badge, FeatureCard, MediaPanel, SectionTitle, type OpenPreview } from "./LibraryUI";
import { policy } from "./libraryData";

const additions = [
  { title: "الوثائق التاريخية", media: "archive", icon: FileText },
  { title: "المخطوطات النادرة", media: "manuscripts", icon: FileText },
  { title: "الكتب والبحوث", media: "books", icon: Layers3 },
] as const;

const news = [
  { title: "أخبار المكتبة", text: "عرض توضيحي لأبرز أخبار المكتبة وتحديثاتها وأنشطتها المختلفة.", media: "quill", icon: Megaphone },
  { title: "الندوات والمؤتمرات", text: "عرض توضيحي حول الندوات والمؤتمرات ذات الصلة بالمكتبة.", media: "conference", icon: UsersRound },
] as const;

const footerSections = [
  {
    title: "المكتبة",
    links: [
      { label: "المخطوطات والوثائق", href: "#collections" },
      { label: "الوثائق التاريخية", href: "#latest-additions" },
      { label: "الكتب والبحوث العلمية", href: "#reading-lists" },
      { label: "الصحف والمجلات", href: "#library-picks" },
      { label: "الندوات والمؤتمرات", href: "#library-news" },
    ],
  },
  {
    title: "عن حروف",
    links: [
      { label: "نبذة عن المكتبة", href: "#about-library" },
      { label: "رؤيتنا ورسالتنا", href: "#about-library" },
      { label: "أهدافنا", href: "#about-library" },
      { label: "شركاؤنا", href: "#partners" },
      { label: "سياسة الاستخدام", preview: policy.terms },
    ],
  },
  {
    title: "الدعم والتواصل",
    links: [
      { label: "الأسئلة الشائعة", preview: policy.faq },
      { label: "دليل الاستخدام", href: "#library-reader" },
      { label: "تواصل معنا", preview: policy.contact },
    ],
  },
];

export function LibraryUpdates({ open }: { open: OpenPreview }) {
  return (
    <>
      <section className="library-inner library-section" id="latest-additions" aria-labelledby="latest-additions-title">
        <SectionTitle id="latest-additions-title" subtitle="محتوى جديد ومتنوع يُثري مكتبة التراث والوثائق اليمنية">آخر الإضافات إلى المكتبة</SectionTitle>
        <div className="latest-grid">
          {additions.map(({ title, media, icon }) => (
            <article className="library-surface latest-card" key={title}>
              <div className="latest-copy"><Badge icon={icon}>{title}</Badge><h3>عرض توضيحي</h3><p>عرض توضيحي لمحتوى من مقتنيات المكتبة الرقمية.</p><Action onClick={() => open({ title, media, text: "عرض توضيحي لمحتوى من مقتنيات المكتبة الرقمية." })}>عرض المحتوى</Action></div>
              <MediaPanel media={media} />
            </article>
          ))}
        </div>
      </section>
      <section className="library-inner library-section" id="library-news" aria-labelledby="library-news-title">
        <div className="news-heading">
          <SectionTitle id="library-news-title" subtitle="آخر المستجدات والأنشطة المرتبطة بالمكتبة الرقمية">أخبار حروف والفعاليات</SectionTitle>
          <Action onClick={() => open({ title: "أخبار حروف والفعاليات", text: news.map((item) => `${item.title}: ${item.text}`).join("\n\n") })}>عرض الكل</Action>
        </div>
        <div className="news-grid">
          {news.map(({ icon: Icon, ...item }) => (
            <button className="library-surface news-card" key={item.title} type="button" onClick={() => open(item)}>
              <MediaPanel media={item.media} />
              <span className="news-copy"><strong><Icon size={27} aria-hidden="true" />{item.title}</strong><span>{item.text}</span></span>
            </button>
          ))}
        </div>
      </section>
      <section className="library-section devices-section" id="library-devices" aria-labelledby="library-devices-title">
        <div className="library-inner devices-layout">
          <div className="devices-copy">
            <SectionTitle id="library-devices-title" subtitle="تجربة معرفية مرنة تتيح لك الوصول إلى محتوى المكتبة في كل وقت ومكان">مكتبة حروف معك أينما كنت</SectionTitle>
            <div className="devices-features">
              <FeatureCard icon={MonitorSmartphone} title="التصفح من أي جهاز" />
              <FeatureCard icon={RefreshCw} title="مزامنة القراءة">للأعمال المسموح بها</FeatureCard>
              <FeatureCard icon={Download} title="القراءة دون اتصال">للأعمال المسموح بها</FeatureCard>
            </div>
            <Badge icon={Smartphone}>التطبيقات • المرحلة الثانية</Badge>
          </div>
          <MediaPanel media="devices" className="devices-photo" />
        </div>
      </section>
      <section className="library-inner library-section" id="contribute" aria-labelledby="contribute-title">
        <div className="library-surface contribute-banner">
          <MediaPanel media="landscape" className="contribute-landscape" />
          <MediaPanel media="quill" className="contribute-books" />
          <SectionTitle id="contribute-title" subtitle="كن جزءاً من جهود حفظ وإتاحة المعرفة اليمنية للأجيال القادمة.">ساهم في حفظ التراث اليمني</SectionTitle>
          <div className="contribute-actions">
            <Badge icon={Gift}>المحتوى متاح مجاناً</Badge>
            <Action variant="green" icon={Heart} onClick={() => open(policy.support)}>ادعم حروف</Action>
            <Action icon={MessageCircle} onClick={() => open(policy.contact)}>تواصل معنا</Action>
          </div>
        </div>
      </section>
    </>
  );
}

export function LibraryFooter({ open }: { open: OpenPreview }) {
  return (
    <footer className="huruf-footer">
      <svg className="footer-edge" viewBox="0 0 1440 52" preserveAspectRatio="none" aria-hidden="true"><path d="M0 37C102-9 203 9 342 12h1098v40H0Z" fill="#d9ac5b" /><path d="M0 47C103-3 212 12 342 14h1098v38H0Z" fill="#476c46" /><path d="M0 51C106 3 216 14 342 14h1098v38H0Z" fill="#214925" /></svg>
      <div className="library-inner footer-layout">
        <a href="#home" className="footer-brand" aria-label="حروف، العودة للرئيسية">
          <svg viewBox="0 0 68 66" aria-hidden="true" fill="none" stroke="#ebc67d" strokeWidth="2.6" strokeLinejoin="round">
            <path d="M16 12 23 59c12-10 24-14 40-14L54 8C37 7 25 6 16 12Z" />
            <path d="m11 18-6 2 7 40c5-2 12-2 17 1 8-6 20-10 31-10l-2-6M17 45c10-8 24-12 42-10M24 53c10-6 22-9 37-9" />
          </svg>
          <span><strong>حروف</strong><small>المكتبة الرقمية اليمنية</small></span>
        </a>
        {footerSections.map(({ title, links }) => (
          <nav key={title} aria-label={title}><h2>{title}</h2><ul>
            {links.map((link) => <li key={link.label}>{link.href ? <a href={link.href}>{link.label}</a> : <button type="button" onClick={() => link.preview && open(link.preview)}>{link.label}</button>}</li>)}
          </ul></nav>
        ))}
        <div className="footer-policies">
          <Badge icon={BookOpen}>المحتوى متاح مجاناً</Badge>
          <div><button type="button" onClick={() => open(policy.privacy)}>سياسة الخصوصية</button><button type="button" onClick={() => open(policy.terms)}>شروط الاستخدام</button></div>
        </div>
      </div>
    </footer>
  );
}
