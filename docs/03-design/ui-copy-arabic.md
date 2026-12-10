# Arabic UI copy guide

## Voice
- **Modern Standard Arabic (فصحى معاصرة واضحة):** scholarly, welcoming, and concise. Address the
  user in standard singular imperative («ابحث»، «اقرأ»، «اقتبس»).
- **Open-access spirit:** Huruf is a free scholarly public good (`D-016`). Never use commercial
  e-commerce phrasing («سلة التسوق»، «شراء كتاب»); frame financial flows around **supporting the
  library** («دعم مشروع حروف») and **optional Pro tools** («اشتراك المزايا المتقدمة»).
- **Actionable errors:** state what happened and how to proceed («تعذّر رفع الإيصال؛ تأكد أن حجم
  الملف أقل من 5 ميجابايت»).
- **Mandatory AI disclosure:** every AI answer, summary, or explanation carries
  «مولَّد بالذكاء الاصطناعي — راجع المصدر الأصلي».

## Terminology
Follow `docs/01-product/glossary.md` strictly. Always write «حروف» inside guillemets in prose.

## Patterns
| Situation | Pattern | Example |
|---|---|---|
| Primary action | Clear imperative verb | «ابحث»، «اقرأ الآن»، «قارن بنص آخر»، «ادعم حروف» |
| Empty search | State query + helpful next step | «لا توجد نتائج مطابقة لـ "{q}". جرّب البحث بالمعنى أو تقليل المرشّحات.» |
| Free sign-in gate (`registered`) | Emphasize free access | «هذا العمل متاح مجانًا للباحثين المسجّلين. سجّل حسابك في أقل من دقيقة.» |
| View-only (`download_tier = none`) | Honest & clear | «متاح للقراءة الكاملة عبر المنصة (للعرض دون تنزيل).» |
| Receipt uploaded | Confirm + timeframe | «استلمنا إيصالك بنجاح، وسيُراجَع خلال يوم عمل.» |
| AI no-source refusal (`FR-AI-03`) | Explicit honesty (`SOW-03` §3.و) | «لم نجد في مصادر مكتبة «حروف» المتاحة نصًا يجيب عن هذا السؤال بدقة.» |

## Numbers, dates, and currency (`D-004`)
- UI controls, counters, forms, and pagination use Western digits (`0–9`). Book text preserves the
  original digits of the source edition.
- **Publication years:** «1375هـ / 1956م» (or single calendar with `هـ` / `م`).
- **Currency:** «10 دولار»، «38 ريال سعودي»، «5000 ريال يمني».
- **Volume and printed page citation:** «ج2، ص45».

## Microcopy starter set
| Key | Arabic |
|---|---|
| `brand.motto` | حروف يمانية تناثرت في بطون الكتب واجتمعت بين يديك في مكتبة رقمية شاملة |
| `search.placeholder` | ابحث في الكتب والمخطوطات والوثائق والرسائل والدوريات… |
| `search.semantic` | البحث بالمعنى |
| `search.cross_lingual` | البحث بلغة أخرى |
| `search.advanced` | بحث متقدم بشروط مركّبة |
| `facet.governorate` | المحافظة |
| `work.read` | اقرأ الكتاب |
| `work.compare` | مقارنة بنص آخر |
| `work.files` | النسخة المصوّرة (PDF) |
| `work.download` | تنزيل ({formats}) |
| `work.cite` | اقتباس وتوثيق |
| `work.share` | مشاركة برابط دائم |
| `work.print_request` | طلب نسخة مطبوعة |
| `work.catalog_export` | تصدير بيانات الفهرسة (MARC21 / BibTeX) |
| `access.public` | متاح للجميع مجانًا |
| `access.view_only` | متاح للقراءة (دون تنزيل) |
| `access.registered` | متاح للمسجّلين مجانًا |
| `access.search_only` | للبحث بمقتطفات فقط |
| `access.metadata_only` | بيانات الفهرسة فقط |
| `reader.toc` | الفهرس |
| `reader.customize` | تخصيص القراءة (الخط والعرض والألوان) |
| `reader.read_aloud` | قراءة صوتية |
| `reader.side_by_side_scan` | النص بجوار الصورة |
| `reader.favorite` | أضف إلى المفضلة |
| `reader.report_error` | الإبلاغ عن خطأ في النص |
| `cite.with_reference` | إرفاق المرجع (الكتاب والمؤلف والصفحة) |
| `cite.with_link` | إرفاق الرابط المباشر للموضع |
| `cite.plain_text` | نص مجرد بدون تنسيق |
| `support.cta` | ادعم مشروع «حروف» |
| `support.donor_wall_opt_in` | أرغب في إظهار اسمي في صفحة شكر الداعمين |
| `support.supporters_title` | صفحة شكر الداعمين |
| `pro.title` | اشتراك المزايا المتقدمة (تبقى القراءة والبحث الأساسي مجانيين دائمًا) |
| `payment.receipt` | الدفع بالإيصال (حوالة بنكية أو صرافة) |
| `payment.card_sandbox` | الدفع بالبطاقة الإلكترونية (وضع تجريبي) |
| `payment.reference` | رقم الحوالة / المرجع |
| `order.awaiting` | بانتظار التأكيد |
| `apps.download_hub` | تحميل تطبيق «حروف» للحاسب والجوال (مع القراءة دون اتصال) |
| `ai.ask.placeholder` | اسأل «حروف» سؤالًا بحثيًا… |
| `ai.disclaimer` | إجابة مولَّدة بالذكاء الاصطناعي من نصوص المكتبة مع الإحالة إلى الكتاب والصفحة. |

The `arabic-ux-reviewer` subagent reviews all new strings before merge.
