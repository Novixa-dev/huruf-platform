import { useTranslations } from "next-intl";
import { cn } from "@/lib/utils";

const SECTIONS = [
  { key: "documents", style: "bg-documents-soft text-documents" },
  { key: "manuscripts", style: "bg-manuscripts-soft text-manuscripts" },
  { key: "books", style: "bg-books-soft text-books" },
  { key: "theses_research", style: "bg-theses-soft text-theses" },
  { key: "periodicals", style: "bg-periodicals-soft text-periodicals" },
] as const;

export function SectionTiles() {
  const t = useTranslations("sections");

  return (
    <ul className="grid gap-4 sm:grid-cols-2 lg:grid-cols-5">
      {SECTIONS.map(({ key, style }) => (
        <li key={key} className={cn("rounded-card px-5 py-6 text-center font-semibold", style)}>
          {t(key)}
        </li>
      ))}
    </ul>
  );
}
