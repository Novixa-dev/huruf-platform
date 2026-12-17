import type { Metadata } from "next";
import { getTranslations, setRequestLocale } from "next-intl/server";
import { SectionTiles } from "@/components/section-tiles";

export const metadata: Metadata = { alternates: { canonical: "/" } };

export default async function HomePage({ params }: PageProps<"/[locale]">) {
  const { locale } = await params;
  setRequestLocale(locale);
  const t = await getTranslations();

  return (
    <main id="main" className="mx-auto max-w-page px-4 py-16 sm:px-6 sm:py-24">
      <header className="mx-auto max-w-3xl text-center">
        <p className="font-reading text-6xl leading-tight font-bold text-accent">
          {t("brand.name")}
        </p>
        <p className="mt-2 text-muted">{t("brand.tagline")}</p>
        <h1 className="mt-8 font-reading text-3xl leading-normal font-bold text-balance sm:text-[42px] sm:leading-[1.4]">
          {t("brand.motto")}
        </h1>
        <p className="mt-6 text-muted">{t("home.preparing")}</p>
      </header>

      <section aria-labelledby="sections" className="mt-16">
        <h2 id="sections" className="mb-6 text-center text-2xl font-semibold">
          {t("home.sections")}
        </h2>
        <SectionTiles />
      </section>
    </main>
  );
}
