# ADR-0013: Multi-platform client apps from one web codebase (PWA, Tauri Desktop, and Android APK + P2 stores)

- **Status:** Accepted
- **Date:** 2026-11-27
- **Deciders:** Client (Dr. Mohammed), Novixa (Abdulrahman, Ahmed), Claude (architect subagent)
- **Related:** FR-APP-01, FR-APP-02, ADR-0003

## Context
In `NVX-HRF-2026-SOW-03` §3.ح and §7, the agreed application deliverables were expanded beyond an
installable PWA and Phase 2 store listings to include:
1. an installable **Progressive Web App (PWA)** for mobile and desktop directly from the website;
2. a **Desktop application (Windows and macOS)** downloadable directly from the Huruf website;
3. an **Android application (APK)** downloadable directly from the Huruf website;
4. professional app settings including **offline reading for permitted works**, automatic sync of
   bookmarks, highlights, notes, and reading progress when connectivity returns, and **local
   offline storage management** (view usage, evict cached works, clear cache on sign-out);
5. **Apple App Store and Google Play Store** builds in Phase 2 (under developer accounts paid and
   owned by the client), explicitly **without building separate native codebases per OS** (`SOW-03`
   §7: «برمجة تطبيقات أصلية منفصلة لكل نظام تشغيل؛ والتطبيقات المذكورة تُبنى من المنصة نفسها»).

## Options considered
1. **Separate native apps (Swift, Kotlin, Electron/C#):** far outside budget and timeline, and
   explicitly excluded in `SOW-03` §7.
2. **Electron for desktop + Capacitor for mobile:** works, but Electron bundles Chromium (~100+ MB
   installer) and uses significant RAM for a text-heavy research reader.
3. **PWA core + Tauri v2 for Windows/macOS desktop + Capacitor (or TWA) for Android APK & Phase 2
   iOS/Android store builds:** reuses 100% of the Next.js RTL UI and IndexedDB/OPFS offline storage
   engine, produces tiny signed Windows (`.msi`/`.exe`) and macOS (`.dmg`) installers (<15 MB) via
   GitHub Actions matrix runners, and produces both a direct-download signed Android `.apk` and
   Phase 2 Play Store `.aab` / App Store `.ipa` bundles.

## Decision
Adopt Option 3:
- **Shared offline engine in `apps/web`:** Service Worker + IndexedDB/Cache Storage caches app
  shell assets and stores downloaded pages/metadata of works whose effective `AccessResolver`
  policy grants `allow_offline` (or `allow_download`), with a queued mutation outbox for progress
  and annotations that syncs on reconnect, plus a dedicated Storage Manager screen in settings.
- **Desktop wrapper (`Tauri v2`):** thin Rust shell loading the production Huruf web app (with deep
  links, native window chrome, RTL titlebar support, and auto-update manifest), built in CI for
  Windows and macOS and published to `/apps` for direct download.
- **Mobile wrapper (`Capacitor`):** wraps the same responsive web app to produce a signed direct
  download Android `.apk` on `/apps`, and the Phase 2 Google Play (`.aab`) and Apple App Store
  (iOS) submissions once the client's store accounts (`M-14`) are provisioned.

## Consequences
- **Positive:** fulfills desktop, Android direct-download, offline sync, and store requirements
  from a single Arabic RTL UI without duplicating business logic or reader rendering.
- **Negative or risks:** iOS App Store review requires meaningful mobile polish (offline library,
  native share sheet, push notifications, clean account deletion flow — all already planned in
  Huruf). Code-signing certificates for macOS/iOS require the client's Apple Developer account in
  Phase 2 (`M-14`).
- **Follow-ups:** expose `/apps` download page and offline storage manager UI in Phase 2 (`S10`).
