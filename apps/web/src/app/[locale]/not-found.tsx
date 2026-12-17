import Link from "next/link";
import { useTranslations } from "next-intl";

export default function NotFound() {
  const t = useTranslations("errors");

  return (
    <main id="main" className="mx-auto max-w-page px-4 py-24 text-center">
      <h1 className="text-[32px] leading-[1.35] font-bold">{t("not_found_title")}</h1>
      <p className="mt-4 text-muted">{t("not_found_detail")}</p>
      <Link
        href="/"
        className="mt-8 inline-block rounded-control bg-accent px-5 py-2.5 font-medium text-surface"
      >
        {t("back_home")}
      </Link>
    </main>
  );
}
