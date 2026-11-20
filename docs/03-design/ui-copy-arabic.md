# Arabic UI copy guide

## Voice
- Use Modern Standard Arabic: clear, respectful, scholarly but friendly. Address the reader in
  the second person singular masculine or neutral form («ابحث»، «اقرأ»), the norm for UI. Avoid
  colloquialisms.
- Be short. Labels should be 1–3 words. Messages state what happened and what to do next.
- Never blame the user. Prefer «تعذّر رفع الملف، تأكد أن حجمه أقل من 5 ميجابايت» to «خطأ في
  الملف».
- AI output is always labelled: «مولَّد بالذكاء الاصطناعي — راجع المصدر».

## Terminology
Use `docs/01-product/glossary.md` exactly. One concept gets one term.

## Patterns
| Situation | Pattern | Example |
|---|---|---|
| Primary action | Imperative verb | «ابحث»، «اقرأ الآن»، «اشترِ الكتاب»، «اشترك» |
| Empty state | What and why, then a next step | «لا توجد نتائج لـ "{q}". جرّب كلمات أخرى أو أزل بعض المرشّحات.» |
| Error | What happened, then how to fix it | «انتهت صلاحية الجلسة. سجّل الدخول مرة أخرى.» |
| Success | Past tense and short | «تم رفع الإيصال. سنؤكد الطلب خلال يوم عمل.» |
| Paywall | Value first | «هذا العمل متاح للمشتركين. اشترك للوصول إلى جميع أعمال القسم.» |
| Awaiting confirmation | Reassure, then a time frame | «طلبك بانتظار التأكيد. ستصلك رسالة فور اعتماده.» |
| Confirm a destructive action | Explicit verb | «حذف الملاحظة» / «إلغاء» |

## Numbers, dates and currency (decision D-004)
- UI chrome uses Western digits (0–9) for consistency across devices and search. Book text keeps
  its original digits.
- **Publication years:** «1375هـ / 1956م». When only one is known, show it with its suffix.
- **Currency:** «5 دولار»، «19 ريال سعودي»، «1500 ريال يمني». The symbol follows the number. Use
  `Intl.NumberFormat('ar', {style:'currency'})` only when it renders as designed; otherwise format
  manually.
- **Page and volume citation:** «ج2، ص45».

## Microcopy starter set
| Key | Arabic |
|---|---|
| search.placeholder | ابحث في الكتب والمخطوطات والوثائق… |
| search.semantic | البحث بالمعنى |
| search.results | {count} نتيجة |
| work.read | اقرأ |
| work.files | الملفات المصوّرة |
| work.cite | توثيق |
| work.share | مشاركة |
| work.print_order | اطلب النسخة الورقية |
| access.public | متاح للجميع |
| access.registered | متاح للمسجّلين — سجّل مجانًا |
| access.subscribers | للمشتركين |
| access.purchase | متاح بالشراء |
| access.metadata_only | فهرسة فقط |
| reader.toc | الفهرس |
| reader.settings | إعدادات القراءة |
| reader.bookmark | أضف علامة |
| reader.report_error | أبلغ عن خطأ في النص |
| checkout.transfer | تحويل بنكي |
| checkout.upload_receipt | ارفع إيصال التحويل |
| checkout.reference | رقم الحوالة |
| order.awaiting | بانتظار التأكيد |
| order.paid | مدفوع |
| order.rejected | مرفوض — {reason} |
| support.cta | ادعم «حروف» |
| ai.ask.placeholder | اسأل «حروف» عن أي موضوع… |
| ai.disclaimer | الإجابات مولَّدة بالذكاء الاصطناعي من نصوص المكتبة، مع الإحالة إلى مصادرها. |

The `arabic-ux-reviewer` subagent reviews all new strings before merge.
