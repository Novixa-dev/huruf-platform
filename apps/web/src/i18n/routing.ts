import { defineRouting } from "next-intl/routing";

// Arabic has no URL prefix. English joins under /en in Phase 2.
export const routing = defineRouting({
  locales: ["ar"],
  defaultLocale: "ar",
  localePrefix: "as-needed",
});

export function directionOf(locale: string): "rtl" | "ltr" {
  return locale === "ar" ? "rtl" : "ltr";
}
