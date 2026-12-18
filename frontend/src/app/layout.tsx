import type { Metadata } from "next";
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

export const metadata: Metadata = {
  title: "حروف | المكتبة الرقمية اليمنية",
  description: "البنك المعرفي للتراث والوثائق اليمنية.",
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="ar" dir="rtl" className={`${tajawal.variable} ${amiri.variable} ${cairo.variable}`}>
      <body>{children}</body>
    </html>
  );
}
