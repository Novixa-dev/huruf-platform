import { Bell, Menu, Search } from "lucide-react";
import { useState } from "react";
import type { Category } from "./collections";

export type Panel = "notifications" | "english" | "login";

const links = [
  { label: "المكتبة الرقمية", category: "all" },
  { label: "المخطوطات والوثائق", category: "manuscripts" },
  { label: "الصحف والمجلات", category: "periodicals" },
  { label: "خريطة التفاعلات", href: "#discover-yemen" },
  { label: "الندوات والمؤتمرات", category: "events" },
] as const;

function NavbarArtwork({ className, viewBox }: { className: string; viewBox: string }) {
  return (
    <svg viewBox={viewBox} className={className} aria-hidden="true">
      <image href="/images/navbar-art.png" width="1676" height="74" />
    </svg>
  );
}

export function Navbar({
  onCategory,
  onPanel,
}: {
  onCategory: (category: Category, includeDocuments?: boolean) => void;
  onPanel: (panel: Panel) => void;
}) {
  const [menuOpen, setMenuOpen] = useState(false);

  const focusSearch = () => {
    document.getElementById("library-search")?.focus();
  };

  return (
    <header className="topbar relative z-30">
      <a className="brand" href="#home" aria-label="حروف، المكتبة الرقمية اليمنية">
        <NavbarArtwork className="brand-mark" viewBox="1486 8 152 57" />
      </a>

      <button className="mobile-menu" type="button" aria-label="القائمة" aria-expanded={menuOpen} aria-controls="primary-nav" onClick={() => setMenuOpen(!menuOpen)}>
        <Menu size={24} />
      </button>
      <nav className="primary-nav" id="primary-nav" aria-label="القائمة الرئيسية" data-open={menuOpen}>
        <a href="#home" className="nav-active" aria-current="page" onClick={() => setMenuOpen(false)}><span>الرئيسية</span></a>
        {links.map((item) => "href" in item ? (
          <a key={item.label} href={item.href} onClick={() => setMenuOpen(false)}><span>{item.label}</span></a>
        ) : (
          <a key={item.label} href="#collections" onClick={() => {
            onCategory(item.category, item.category === "manuscripts");
            setMenuOpen(false);
          }}><span>{item.label}</span></a>
        ))}
      </nav>

      <div className="utility">
        <svg className="header-wave" viewBox="-20 0 152 70" preserveAspectRatio="none" aria-hidden="true">
          <defs>
            <linearGradient id="navbar-gold" x2="0%" y2="100%">
              <stop stopColor="#f1ce97" />
              <stop offset="1" stopColor="#f4c474" />
            </linearGradient>
          </defs>
          <path d="M-20 0H132C111 5 96 16 76 39S37 70 4 70H-20Z" fill="url(#navbar-gold)" />
          <path d="M-20 0H124C103 6 88 18 69 39S32 69 0 69H-20Z" fill="#fff5de" />
          <path d="M-20 0H119C98 6 82 19 64 39S30 67.5 0 67.5H-20Z" fill="#5c7d4f" />
        </svg>
        <div className="utility-tools">
          <button className="utility-icon" type="button" onClick={focusSearch} aria-label="انتقل إلى البحث"><Search size={24} strokeWidth={1.8} /></button>
          <button className="utility-icon notification" type="button" onClick={() => onPanel("notifications")} aria-label="الإشعارات"><Bell size={24} strokeWidth={1.8} /><i /></button>
        </div>
        <div className="utility-actions">
          <div className="languages" role="group" aria-label="اللغة">
            <button type="button" lang="ar" aria-current="true" onClick={() => document.getElementById("home")?.scrollIntoView()}>عربي</button>
            <span aria-hidden="true" />
            <button type="button" lang="en" onClick={() => onPanel("english")}>EN</button>
          </div>
          <button type="button" className="research-login" aria-label="دخول الباحثين" onClick={() => onPanel("login")}>
            <svg viewBox="0 0 24 24" width="23" height="23" fill="none" stroke="currentColor" strokeWidth="1.65" strokeLinejoin="round" aria-hidden="true">
              <circle cx="12" cy="7.25" r="4.65" />
              <path d="M3.4 21v-.8c0-4.3 3.9-7.4 8.6-7.4s8.6 3.1 8.6 7.4v.8Z" />
            </svg>
            <span>دخول الباحثين</span>
          </button>
        </div>
      </div>
    </header>
  );
}
