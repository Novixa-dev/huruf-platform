import { useState } from "react";
import { BookOpen, Eye, GraduationCap, Layers3, LibraryBig, Microscope, Target } from "lucide-react";
import type { Collection } from "../collections";
import { KnowledgeCards } from "../KnowledgeCards";
import { Action, Badge, LandscapeWave, MediaPanel, SectionTitle, type OpenPreview } from "./LibraryUI";
import { works } from "./libraryData";

const values = [
  { title: "رؤيتنا", text: "مرجع رقمي رائد للمعرفة اليمنية.", icon: Eye },
  { title: "رسالتنا", text: "جمع وتنظيم وإتاحة التراث والمعرفة اليمنية رقمياً.", icon: Layers3 },
  { title: "أهدافنا", text: "حفظ التراث، وتسهيل الوصول إلى المعرفة اليمنية، ودعم البحث والدراسة.", icon: Target },
];

const partners = [
  { title: "الجامعات", icon: GraduationCap },
  { title: "دور النشر", icon: BookOpen },
  { title: "المكتبات", icon: LibraryBig },
  { title: "مراكز البحوث", icon: Microscope },
];

export function LibraryAbout() {
  return (
    <>
      <section className="library-inner library-about" id="about-library" aria-labelledby="about-library-title">
        <div className="about-copy">
          <SectionTitle id="about-library-title">عن مكتبة حروف</SectionTitle>
          <p className="about-intro">مكتبة رقمية يمنية متخصصة في جمع المعرفة اليمنية وتنظيمها وإتاحتها بصورة رقمية موثوقة، لتكون مرجعاً غنياً للباحثين والمهتمين بالتراث والثقافة والتاريخ اليمني.</p>
          <div className="about-values">
            {values.map(({ title, text, icon: Icon }) => (
              <article className="library-surface" key={title}>
                <h3><span><Icon size={29} aria-hidden="true" /></span>{title}</h3>
                <p>{text}</p>
              </article>
            ))}
          </div>
        </div>
        <MediaPanel className="about-photo" media="about" />
      </section>
      <section className="library-inner library-section" id="partners" aria-labelledby="partners-title">
        <SectionTitle id="partners-title">شركاؤنا في حفظ المعرفة</SectionTitle>
        <ul className="library-partners">
          {partners.map(({ title, icon: Icon }) => <li key={title} className="library-surface"><Icon size={41} strokeWidth={1.45} aria-hidden="true" />{title}</li>)}
        </ul>
      </section>
    </>
  );
}

const tabs = [
  { title: "الكل" },
  { title: "الكتب", icon: works[1].icon },
  { title: "المخطوطات", icon: works[0].icon },
  { title: "الوثائق", icon: works[2].icon },
];

export function LibraryBrowse({ items, onOpenCollection, onReset }: {
  items: readonly Collection[];
  onOpenCollection: (item: Collection) => void;
  onReset: () => void;
}) {
  return (
    <section className="library-inner library-section" id="collections" aria-labelledby="collections-title">
      <SectionTitle id="collections-title" subtitle="تجميعات منظمة وموثوقة وفق معايير الجودة العالمية">استكشف أوعية المعرفة اليمنية</SectionTitle>
      <KnowledgeCards items={items} onOpen={onOpenCollection} onReset={onReset} />
    </section>
  );
}

export function LibraryPicks({ open }: { open: OpenPreview }) {
  const [tab, setTab] = useState("الكل");
  const visibleWorks = tab === "الكل" ? works : works.filter((work) => work.category === tab);

  return (
    <section className="library-section library-landscape" id="library-picks" aria-labelledby="library-picks-title">
      <div className="library-inner">
        <SectionTitle id="library-picks-title">مختارات من المكتبة</SectionTitle>
        <div className="picks-toolbar">
          <div className="picks-tabs" role="group" aria-label="أقسام المختارات">
            {tabs.map(({ title, icon: Icon }) => <button key={title} type="button" aria-pressed={tab === title} onClick={() => setTab(title)}>{Icon && <Icon size={20} aria-hidden="true" />}{title}</button>)}
          </div>
          <Action onClick={() => setTab("الكل")}>عرض الكل</Action>
        </div>
        <div className="library-picks-grid" aria-live="polite">
          {visibleWorks.map((work) => (
            <article key={work.id} className="library-surface pick-card">
              <MediaPanel media={work.media} />
              <div className="pick-copy">
                <Badge icon={work.icon}>{work.tag}</Badge>
                <h3>{work.title}</h3>
                <p>{work.text}</p>
                <Action onClick={() => open(work)}>استكشاف</Action>
              </div>
            </article>
          ))}
        </div>
      </div>
      <LandscapeWave />
    </section>
  );
}
