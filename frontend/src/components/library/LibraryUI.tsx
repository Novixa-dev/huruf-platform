import { ChevronLeft, type LucideIcon } from "lucide-react";
import { useId, type ReactNode } from "react";

export type Media = "manuscripts" | "documents" | "books" | "periodicals" | "about" | "conference" | "quill" | "devices" | "scholar-1" | "scholar-2" | "scholar-3" | "scholar-4" | "reader" | "landscape" | "archive" | "academic" | "cartography";
export type Preview = { title: string; text: string; media?: Media };
export type OpenPreview = (preview: Preview) => void;

function TitleLine({ reverse = false }: { reverse?: boolean }) {
  const id = useId();
  return (
    <svg className={reverse ? "title-line title-line--reverse" : "title-line"} viewBox="0 0 132 18" preserveAspectRatio="none" aria-hidden="true">
      <defs><linearGradient id={id} gradientUnits="userSpaceOnUse" x1="0" x2="120"><stop stopColor="#d79430" stopOpacity="0" /><stop offset="1" stopColor="#d79430" /></linearGradient></defs>
      <path d="M0 9h113" stroke={`url(#${id})`} strokeWidth="2" />
      <path d="m122 2 7 7-7 7-7-7Z" fill="#f9f7f1" stroke="#d48219" strokeWidth="1.8" />
      <path d="m122 6 3 3-3 3-3-3Z" fill="#d48219" />
    </svg>
  );
}

export function SectionTitle({ id, children, subtitle }: { id: string; children: ReactNode; subtitle?: ReactNode }) {
  return (
    <header className="library-heading">
      <div>
        <TitleLine reverse />
        <h2 id={id}>{children}</h2>
        <TitleLine />
      </div>
      {subtitle && <div className="library-subtitle">{subtitle}</div>}
    </header>
  );
}

export function OrnamentalSubheading({ children }: { children: ReactNode }) {
  return <div className="library-subheading"><TitleLine reverse /><h3>{children}</h3><TitleLine /></div>;
}

export function MediaPanel({ media, className = "" }: { media: Media; className?: string }) {
  return <span className={`library-media library-media--${media} ${className}`} aria-hidden="true" />;
}

export function Badge({ children, icon: Icon, gold = false }: { children: ReactNode; icon?: LucideIcon; gold?: boolean }) {
  return <span className={`library-badge${gold ? " library-badge--gold" : ""}`}>{Icon && <Icon size={21} aria-hidden="true" />}{children}</span>;
}

export function Action({ children, icon: Icon, variant = "light", onClick, href }: { children: ReactNode; icon?: LucideIcon; variant?: "light" | "green" | "gold"; onClick?: () => void; href?: string }) {
  const className = `library-action library-action--${variant}`;
  const content = <>{Icon && <Icon size={22} aria-hidden="true" />}<span>{children}</span><ChevronLeft size={19} aria-hidden="true" /></>;
  return href ? <a href={href} className={className}>{content}</a> : <button type="button" className={className} onClick={onClick}>{content}</button>;
}

export function FeatureCard({ icon: Icon, title, children }: { icon: LucideIcon; title: string; children?: ReactNode }) {
  return <article className="library-feature library-surface"><span><Icon size={30} aria-hidden="true" /></span><div><h3>{title}</h3>{children && <p>{children}</p>}</div></article>;
}

export function LandscapeWave() {
  return (
    <svg className="library-wave" viewBox="0 0 1440 120" preserveAspectRatio="none" aria-hidden="true">
      <path d="M0 23c239 153 457 35 709 43C991 77 1115 135 1440 7v113H0Z" fill="#eac472" stroke="#fff8e5" strokeWidth="3" />
      <path d="M0 44c239 125 457 27 709 22 292-18 407 94 731 13v41H0Z" fill="#83babb" stroke="#fff8e5" strokeWidth="3" />
      <path d="M0 60c239 122 457 37 709 18 292-24 407 49 731 17v25H0Z" fill="#8da66f" stroke="#fff8e5" strokeWidth="2" />
    </svg>
  );
}
