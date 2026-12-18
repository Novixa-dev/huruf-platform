import type { Metadata, Viewport } from "next";
import { Amiri, Cairo, Tajawal } from "next/font/google";
import "./globals.css";
import "./library.css";
import "./motion.css";

const tajawal = Tajawal({
  weight: ["400", "500", "700", "800"],
  subsets: ["arabic", "latin"],
  display: "swap",
  variable: "--font-tajawal",
});

const amiri = Amiri({
  weight: ["400", "700"],
  subsets: ["arabic"],
  display: "swap",
  variable: "--font-amiri",
});

const cairo = Cairo({
  weight: ["400", "500", "700", "800"],
  subsets: ["arabic", "latin"],
  display: "swap",
  variable: "--font-cairo",
});

const title = "حروف | المكتبة الرقمية اليمنية";
const description = "البنك المعرفي للتراث والوثائق اليمنية.";

export const metadata: Metadata = {
  metadataBase: new URL(process.env.NEXT_PUBLIC_SITE_URL ?? "https://huruf-platform.novixa.dev"),
  title,
  description,
  openGraph: {
    type: "website",
    locale: "ar_YE",
    siteName: "حروف",
    title,
    description,
    images: [{ url: "/images/huruf-hero.webp", alt: title }],
  },
  twitter: { card: "summary_large_image", title, description, images: ["/images/huruf-hero.webp"] },
};

export const viewport: Viewport = { themeColor: "#1E4620" };

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="ar" dir="rtl" className={`${tajawal.variable} ${amiri.variable} ${cairo.variable}`}>
      <body>{children}</body>
    </html>
  );
}
