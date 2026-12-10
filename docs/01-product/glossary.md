# Glossary (English ↔ Arabic UI terms)

Use these terms consistently in code (English identifiers) and in the UI (Modern Standard Arabic).
Add new domain concepts here before introducing new UI labels.

| Concept (code) | Arabic UI term | Notes |
|---|---|---|
| Huruf | حروف — المكتبة الرقمية اليمنية | Brand; always in guillemets in running prose: «حروف» (`HORUF` in Latin mark) |
| work | عمل / مادة علمية | Generic item; show specific type label where known |
| book | كتاب | Section: «الكتب» (`books`) |
| manuscript | مخطوطة | Section: «المخطوطات» (`manuscripts`) |
| document | وثيقة تاريخية | Section: «الوثائق» (`documents`) |
| thesis | رسالة علمية | دكتوراه / ماجستير — Section: «الرسائل والبحوث العلمية» (`theses_research`) |
| research_paper / conference_paper | بحث علمي / بحث مؤتمر أو ندوة | Section: «الرسائل والبحوث العلمية» (`theses_research`) |
| periodical_issue / serial | عدد دورية / صحيفة أو مجلة | Section: «الصحف والمجلات» (`periodicals`) |
| section | قسم | The **5 library sections**: الوثائق، المخطوطات، الكتب، الرسائل والبحوث العلمية، الصحف والمجلات (D-019) |
| category | تصنيف موضوعي | Hierarchical subject tree per section |
| governorate / region (`place`) | محافظة / منطقة | Pan-Yemeni geographic classification (D-020) |
| collection | مجموعة مختارة | Thematic grouping of works |
| curated reading list | قائمة قراءة منتقاة | Editorial reading path (e.g. «مدخل إلى تاريخ اليمن») |
| personal reading list | قائمة قراءتي | User-created private or shareable list |
| favorite | المفضلة | Quick-saved works in user account |
| reading history | سجل القراءة | Private per-user history with clear/pause controls |
| person (`contributor`) | علَم / مؤلف | Roles: مؤلف، محقق، مترجم، مشرف، جامع، شارح |
| people & places dictionary | معجم الأعلام والأماكن | Phase 2 enriched biographical & geographical reference |
| publisher / institution | ناشر / جهة علمية | Publisher, university, research center, newspaper, government body |
| event | فعالية علمية (مؤتمر / ندوة) | Linked to conference and seminar papers |
| volume | جزء / مجلد | Use «الجزء» (`ج`) in citations for multi-part works |
| page (`printed_number`) | صفحة (`ص`) | Cite as «ج2، ص45» |
| table of contents | الفهرس / المحتويات | Hierarchical navigation tree |
| reader | القارئ | Customizable reading workspace |
| side-by-side comparison | المقارنة بين نصّين | Parallel dual-pane view inside the reader |
| read-aloud | القراءة الصوتية | Arabic TTS playback inside the reader |
| bookmark / stop position | علامة مرجعية / موضع التوقف | Synced across devices |
| highlight / note (`annotation`) | تظليل ملون / ملاحظة | Multi-color highlights + private research notes |
| text-error report | الإبلاغ عن خطأ في النص | Selection-anchored report sent to editors |
| citation / permalink share | اقتباس وتوثيق / رابط دائم | With or without attribution, link, or formatting |
| print-copy request | طلب نسخة مطبوعة | Request routed to owner/publisher when print stock exists |
| catalog metadata export | تصدير بيانات الفهرسة | `MARC21`, `Dublin Core`, `BibTeX`, `RIS` |
| full-text search | البحث في النصوص | Direct jump to matching pages |
| semantic search | البحث بالمعنى | Hybrid conceptual retrieval |
| cross-lingual search | البحث بلغة أخرى | Query in English/other languages → Arabic results (P2) |
| compound search | بحث متقدم بشروط مركّبة | Exact phrase, exclusion, field-scoped rules |
| saved search | عملية بحث محفوظة | Optional alert when new matching works are published |
| filter / facet | تصفية / مرشّحات | Section, category, governorate, author, publisher, year |
| access mode | نطاق الإتاحة | Free library governance (no book sales or rentals; D-016) |
| `public` | متاح للجميع | Default online reading mode |
| view-only (`allow_download = false`) | للعرض دون تنزيل | Online reading open; file download disabled |
| `registered` | متاح للمسجّلين فقط | Free sign-in required |
| `search_only` | للبحث بمقتطفات فقط | Short search snippets without full-page reading |
| `metadata_only` | للفهرسة فقط | Bibliographic record only; no text or snippets |
| `institutional` | إتاحة مؤسسية | Verified partner university/institution domain (P2) |
| multi-format download | تنزيل بصيغ متعددة | Admin-permitted formats (`PDF`, `Word`, `TXT`, `EPUB`) per tier |
| offline reading | القراءة دون اتصال | Cached in PWA/Desktop/Android app for permitted works |
| donation / financial support | دعم المشروع / مساهمة مالية | Preset or custom voluntary contribution |
| donor thank-you wall | صفحة شكر الداعمين | Opt-in public recognition page (`/supporters`) |
| Pro subscription / plan | اشتراك المزايا المتقدمة / باقة | Optional paid tier strictly for cost-bearing AI/pro quotas |
| receipt payment | الدفع بالإيصال | Bank/remittance transfer + reference and receipt upload |
| card payment (sandbox / live) | الدفع بالبطاقة الإلكترونية | Tested in Sandbox Mode; live once merchant account is set |
| awaiting confirmation | بانتظار التأكيد | Receipt submitted, pending finance verification |
| rights holder / rights record | صاحب الحق / سجل حقوق النشر | Source, permission type, attachments, and scope |
| editorial workflow | سير العمل التحريري | مسودة (`draft`) → قيد المراجعة (`in_review`) → منشور (`published`) → مؤرشف (`archived`) |
| Shamela import | استيراد «المكتبة الشاملة» | Shamela v4 SQLite (`.db`) and v3 Access (`.bok`) + PDF linking |
| Ask Huruf | اسأل حروف | Citation-grounded AI research assistant |
| AI disclosure | مولَّد بالذكاء الاصطناعي — راجع المصدر | Mandatory label on all AI summaries/explanations/answers |
| partner portal | بوابة الجهات المشاركة | `/portal` for partner institutions to upload works for review (P2) |
| HBIF | صيغة حروف لتبادل الكتب | Internal JSON interchange schema between `huruf_tools` and Laravel |
