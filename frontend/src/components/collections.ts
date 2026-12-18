import { BookOpen, CalendarDays, FileText, GraduationCap, Layers3, Newspaper, ScrollText } from "lucide-react";

export const collections = [
  {
    id: "manuscripts",
    title: "المخطوطات",
    filter: "المخطوطات النادرة (245 ألف)",
    description: "مخطوطات يمنية أصلية في مختلف العلوم والمعارف.",
    subjects: "العلوم الشرعية، واللغة والأدب، والعلوم الإنسانية والتطبيقية",
    icon: BookOpen,
    filterIcon: BookOpen,
    image: "manuscripts",
  },
  {
    id: "documents",
    title: "الوثائق",
    filter: "الوثائق التاريخية (180 ألف)",
    description: "وثائق رسمية وإدارية وتاريخية ذات قيمة معرفية وتراثية.",
    subjects: "الوثائق الشخصية والحكومية والسياسية والتعليمية والإدارية",
    icon: FileText,
    filterIcon: ScrollText,
    image: "documents",
  },
  {
    id: "books",
    title: "الكتب",
    filter: "الكتب والبحوث (120 ألف)",
    description: "كتب علمية ومعرفية في شتى المجالات والتخصصات.",
    subjects: "الكتب والرسائل الأكاديمية والبحوث العلمية",
    icon: Layers3,
    filterIcon: Layers3,
    image: "books",
  },
  {
    id: "research",
    title: "الرسائل والبحوث العلمية",
    filter: "الرسائل والبحوث العلمية",
    description: "رسائل جامعية وبحوث محكمة تتناول موضوعات يمنية متنوعة.",
    subjects: "رسائل الدكتوراه والماجستير وبحوث الندوات والمؤتمرات",
    icon: GraduationCap,
    filterIcon: GraduationCap,
    image: "research",
  },
  {
    id: "periodicals",
    title: "الصحف والمجلات",
    filter: "الصحف والمجلات (90 ألف)",
    description: "صحف ومجلات يمنية قديمة تعكس الحياة الفكرية والاجتماعية.",
    subjects: "الصحف اليومية والمجلات العلمية والثقافية والأدبية",
    icon: Newspaper,
    filterIcon: Newspaper,
    image: "periodicals",
  },
  {
    id: "events",
    title: "الندوات والمؤتمرات",
    filter: "الندوات والمؤتمرات",
    description: "أبحاث وأوراق عمل من الندوات والمؤتمرات",
    subjects: "لقاءات وفعاليات المؤسسات والمراكز البحثية اليمنية",
    icon: CalendarDays,
    filterIcon: CalendarDays,
    image: "books",
  },
] as const;

export type Collection = (typeof collections)[number];
export type CollectionId = Collection["id"];
export type Category = "all" | CollectionId;
