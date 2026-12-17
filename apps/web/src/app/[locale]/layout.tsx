import type { Metadata } from "next";
import { hasLocale, NextIntlClientProvider } from "next-intl";
import { getTranslations, setRequestLocale } from "next-intl/server";
import { Amiri, IBM_Plex_Sans_Arabic } from "next/font/google";
import { notFound } from "next/navigation";
import { Providers } from "@/components/providers";
import { directionOf, routing } from "@/i18n/routing";
import "../globals.css";

const plexArabic = IBM_Plex_Sans_Arabic({
  subsets: ["arabic", "latin"],
  weight: ["400", "500", "600", "700"],
  variable: "--font-plex-arabic",
  display: "swap",
});

const amiri = Amiri({
  subsets: ["arabic", "latin"],
  weight: ["400", "700"],
  variable: "--font-amiri",
  display: "swap",
});

export function generateStaticParams() {
  return routing.locales.map((locale) => ({ locale }));
}

export async function generateMetadata({ params }: LayoutProps<"/[locale]">): Promise<Metadata> {
  const { locale } = await params;
  const t = await getTranslations({ locale, namespace: "brand" });
  const title = `${t("name")} — ${t("tagline")}`;

  return {
    metadataBase: new URL(process.env.NEXT_PUBLIC_SITE_URL ?? "http://huruf.test:3000"),
    title: { default: title, template: `%s — ${t("name")}` },
    description: t("motto"),
    openGraph: { title, description: t("motto"), siteName: t("name"), locale, type: "website" },
  };
}

export default async function LocaleLayout({ children, params }: LayoutProps<"/[locale]">) {
  const { locale } = await params;
  if (!hasLocale(routing.locales, locale)) notFound();
  setRequestLocale(locale);

  const t = await getTranslations("nav");
  const dir = directionOf(locale);

  return (
    <html lang={locale} dir={dir} className={`${plexArabic.variable} ${amiri.variable}`}>
      <body>
        <a
          href="#main"
          className="sr-only rounded-control bg-accent text-surface focus:not-sr-only focus:absolute focus:start-4 focus:top-4 focus:px-4 focus:py-2"
        >
          {t("skip")}
        </a>
        <NextIntlClientProvider>
          <Providers dir={dir}>{children}</Providers>
        </NextIntlClientProvider>
      </body>
    </html>
  );
}
