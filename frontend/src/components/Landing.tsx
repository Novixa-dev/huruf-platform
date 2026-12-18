"use client";

import { useEffect, useRef, useState } from "react";
import { X } from "lucide-react";
import { collections, type Category, type Collection } from "./collections";
import { HeroArch } from "./HeroArch";
import { LibraryAbout, LibraryBrowse, LibraryPicks } from "./library/LibraryBrowse";
import { LibrarySearch } from "./library/LibrarySearch";
import { LibraryReader } from "./library/LibraryReader";
import { LibraryDiscovery } from "./library/LibraryDiscovery";
import { LibraryFooter, LibraryUpdates } from "./library/LibraryUpdates";
import { MediaPanel, type Preview } from "./library/LibraryUI";
import { Navbar, type Panel } from "./Navbar";

const panels = {
  notifications: { title: "الإشعارات", text: "لا توجد إشعارات جديدة." },
  english: { title: "About Huruf", text: "Huruf is the Yemeni Digital Library, a resource for discovering Yemeni manuscripts, archives, books, and periodicals." },
  login: { title: "دخول الباحثين", text: "خدمة تسجيل الدخول غير متاحة حاليًا." },
};

function normalize(text: string) {
  return text.toLowerCase().replace(/[\u0640\u064b-\u065f\u0670]/g, "").replace(/[أإآ]/g, "ا").replace(/ى/g, "ي").trim();
}

export function Landing() {
  const [category, setCategory] = useState<Category>("all");
  const [includeDocuments, setIncludeDocuments] = useState(false);
  const [search, setSearch] = useState({ query: "", exclude: "" });
  const [modal, setModal] = useState<Panel | Collection | Preview>();
  const dialog = useRef<HTMLDialogElement>(null);
  const library = useRef<HTMLDivElement>(null);
  const isCollection = typeof modal === "object" && "description" in modal;
  const preview = typeof modal === "object" && "text" in modal ? modal : undefined;
  const isEnglish = modal === "english";

  useEffect(() => {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches || !("IntersectionObserver" in window)) return;

    const observer = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        entry.target.classList.add("section-entered");
        observer.unobserve(entry.target);
      }
    }, { rootMargin: "0px 0px -20px", threshold: 0.05 });

    library.current?.querySelectorAll(":scope > section").forEach((section) => observer.observe(section));

    return () => observer.disconnect();
  }, []);

  const items = [collections[1], collections[0], ...collections.slice(2)].filter((item) => {
    const matchesCategory = category === "all" || item.id === category || (includeDocuments && item.id === "documents");
    const hasSearch = Boolean(search.query || search.exclude);
    const searchable = normalize(`${item.title} ${item.filter} ${item.description} ${item.subjects}`);
    const matchesSearch = searchable.includes(search.query) && (!search.exclude || !searchable.includes(search.exclude));
    return matchesCategory && matchesSearch && (item.id !== "events" || category === "events" || hasSearch);
  });

  function selectCategory(value: Category, showDocuments = false) {
    setCategory(value);
    setIncludeDocuments(showDocuments);
    setSearch({ query: "", exclude: "" });
  }

  function open(value: Panel | Collection | Preview) {
    setModal(value);
    dialog.current?.showModal();
  }

  return (
    <div id="home">
      <Navbar onCategory={selectCategory} onPanel={open} />
      <main className="landing-main">
        <HeroArch category={category} onCategory={(value) => {
          setCategory(value);
          setIncludeDocuments(false);
        }} onSearch={(query, exclude) => {
          setSearch({ query: normalize(query), exclude: normalize(exclude) });
          document.getElementById("collections")?.scrollIntoView({ block: "start" });
        }} />
        <div className="library-body" ref={library}>
          <LibraryAbout />
          <LibraryBrowse items={items} onOpenCollection={open} onReset={() => selectCategory("all")} />
          <LibrarySearch open={open} />
          <LibraryPicks open={open} />
          <LibraryReader open={open} />
          <LibraryDiscovery open={open} />
          <LibraryUpdates open={open} />
        </div>
      </main>
      <LibraryFooter open={open} />
      <dialog ref={dialog} className="landing-dialog" aria-labelledby="panel-title" lang={isEnglish ? "en" : "ar"} dir={isEnglish ? "ltr" : "rtl"} onClick={(event) => {
        if (event.target === event.currentTarget) dialog.current?.close();
      }}>
        <div>
          <form method="dialog"><button aria-label={isEnglish ? "Close" : "إغلاق"}><X size={22} /></button></form>
          <h2 id="panel-title">{typeof modal === "object" ? modal.title : modal && panels[modal].title}</h2>
          {preview?.media && <MediaPanel media={preview.media} className="dialog-media" />}
          <p>{isCollection ? modal.description : preview ? preview.text : typeof modal === "string" && panels[modal].text}</p>
          {isCollection && <p>{modal.subjects}</p>}
        </div>
      </dialog>
    </div>
  );
}
