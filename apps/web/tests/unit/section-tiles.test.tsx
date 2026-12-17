import { render, screen } from "@testing-library/react";
import { NextIntlClientProvider } from "next-intl";
import { expect, it } from "vitest";
import { SectionTiles } from "@/components/section-tiles";
import { directionOf } from "@/i18n/routing";
import messages from "@/messages/ar.json";

it("lists the five library sections in brochure order", () => {
  render(
    <NextIntlClientProvider locale="ar" messages={messages}>
      <SectionTiles />
    </NextIntlClientProvider>,
  );

  expect(screen.getAllByRole("listitem").map((tile) => tile.textContent)).toEqual([
    "الوثائق",
    "المخطوطات",
    "الكتب",
    "الرسائل والبحوث العلمية",
    "الصحف والمجلات",
  ]);
});

it("reads Arabic right to left and English left to right", () => {
  expect(directionOf("ar")).toBe("rtl");
  expect(directionOf("en")).toBe("ltr");
});
