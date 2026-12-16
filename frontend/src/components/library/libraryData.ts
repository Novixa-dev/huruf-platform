import { BookOpen, FileText, Layers3, Newspaper, type LucideIcon } from "lucide-react";
import type { Media, Preview } from "./LibraryUI";

export type Work = Preview & {
  id: string;
  media: Media;
  category: string;
  tag: string;
  icon: LucideIcon;
  author: string;
  region: string;
  year: string;
  keywords: string;
};

export const works: Work[] = [
  { id: "history", title: "مختارات في تاريخ اليمن", text: "مخطوط يضم نصوصاً تاريخية تتناول أحداثاً وجوانب من تاريخ اليمن.", media: "manuscripts", category: "المخطوطات", tag: "مخطوط", icon: BookOpen, author: "غير منسوب", region: "صنعاء", year: "قبل 1900", keywords: "تاريخ مخطوطة سيرة أحداث مخطوط التاريخ اليمني" },
  { id: "culture", title: "كتاب في التراث اليمني", text: "دراسة في جوانب من التراث الثقافي والعلمي لليمن.", media: "books", category: "الكتب", tag: "كتاب", icon: Layers3, author: "فريق المكتبة", region: "تعز", year: "بعد 1900", keywords: "ثقافة علوم حضارة بحث دراسات" },
  { id: "documents", title: "نماذج من الوثائق اليمنية", text: "نماذج من وثائق تاريخية وإدارية تعكس جوانب من الحياة في اليمن.", media: "documents", category: "الوثائق", tag: "وثيقة", icon: FileText, author: "غير منسوب", region: "عدن", year: "قبل 1900", keywords: "تاريخ أرشيف مراسلات إدارة وثيقة" },
  { id: "newspapers", title: "مختارات من الصحافة اليمنية", text: "مواد صحفية من أعداد قديمة تسلط الضوء على قضايا يمنية متنوعة.", media: "periodicals", category: "الصحف والمجلات", tag: "صحيفة", icon: Newspaper, author: "فريق المكتبة", region: "عدن", year: "بعد 1900", keywords: "أخبار جرائد مجلة جريدة صحافة" },
];

export const searchWorks: Work[] = [
  { ...works[0], id: "historical-manuscript", title: "مخطوط في التاريخ اليمني", text: "مخطوط تاريخي يتناول أحداثاً من تاريخ اليمن في مختلف مراحله." },
  { ...works[1], id: "language-study", title: "رسالة في علوم اللغة", text: "رسالة علمية في مباحث اللغة العربية وبيان بعض مسائلها.", category: "الرسائل والبحوث العلمية", media: "academic", keywords: "لغة لغويات أدب عربية نحو بحث رسالة" },
  ...works,
];

export const policy = {
  support: { title: "ادعم حروف", text: "يمكنك المساهمة باقتراح مصادر يمنية، أو إتاحة مواد للفهرسة بعد التحقق من حقوقها. خيارات الدعم المالي غير متاحة في هذه الواجهة." },
  contact: { title: "تواصل معنا", text: "تُخصّص قناة التواصل لاستفسارات المكتبة، وإبلاغ المحررين عن أخطاء الفهرسة، واقتراح مواد جديدة. بيانات التواصل غير منشورة في هذه الواجهة." },
  privacy: { title: "سياسة الخصوصية", text: "يعمل هذا العرض التوضيحي ببيانات نموذجية. تعمل خيارات البحث والقراءة داخل المتصفح." },
  terms: { title: "شروط الاستخدام", text: "يخضع استخدام المحتوى لحقوق أصحابه وسياسة إتاحة العمل. الصور والعناوين المعلّمة كعرض توضيحي مخصّصة لمعاينة الواجهة." },
  faq: { title: "الأسئلة الشائعة", text: "يمكن تصفح الأقسام والمختارات والبحث في المواد التوضيحية. يُعرض القارئ الرقمي وتخصيصه في قسم تجربة القراءة." },
};
