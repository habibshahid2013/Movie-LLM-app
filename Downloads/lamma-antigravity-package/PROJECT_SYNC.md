# PROJECT_SYNC.md - Lamma+ Development Status
## Last Updated: 2026-02-03 (Session 4)

This file is the **source of truth** for syncing between Claude Chat (planning) and Claude Code (implementation).

---

## PROJECT OVERVIEW

**App:** Lamma+ (Islamic Scholar Discovery Platform)
**Stack:** Next.js 16.1.5 / React 19 / Tailwind CSS 4 / Firebase / Vercel
**Node:** v24 (.nvmrc)
**Status:** MVP Development — deployed on Vercel

### Brand Colors
```
Primary Teal:    #0D7377  (buttons, links)
Deep Teal:       #1D4E5F  (dark text, accents)
Teal Light:      #E6F4F4  (selected states)
Warm Gold:       #F5B820  (featured, premium)
Gold Light:      #FEF9E7  (subtle backgrounds)
Gold Dark:       #D4A01A  (hover states)
```

### Project Location
```
/Users/sansanfiles/Downloads/lamma-antigravity-package/
├── lamma-app/                 # Main Next.js application
├── Lamma-Brand-Guidelines-GATHERING-TREE.md
├── Lamma-Core-Architecture-Principles.md
├── Lamma-Region-Based-Community-Selection.md
├── lamma-antigravity-prompt.md  # Complete build spec
├── PROJECT_SYNC.md            # THIS FILE
└── CLAUDE_CHAT_BRIEFING.md    # Briefing doc for Claude Chat
```

---

## CURRENT IMPLEMENTATION STATUS

### Screens Built (12 Total Required)

| Screen | Status | File Location | Notes |
|--------|--------|---------------|-------|
| Splash Screen | DONE | `components/onboarding/SplashScreen.tsx` | Auto-advance after 2.5s |
| Welcome Screen | DONE | `components/onboarding/WelcomeScreen.tsx` | Tree logo + CTA |
| Personalize Choice | DONE | `components/onboarding/PersonalizeChoice.tsx` | Two-card selection |
| Region Selection | DONE | `components/onboarding/RegionSelection.tsx` | 8 region cards |
| Country Drill-down | DONE | `components/onboarding/CountryDrilldown.tsx` | Optional, with flags |
| Interests Selection | DONE | `components/onboarding/InterestsSelection.tsx` | Topic pills |
| Suggested Creators | DONE | `components/onboarding/SuggestedCreators.tsx` | Follow buttons |
| Home Screen | DONE | `components/main/HomeScreen.tsx` | Sections + nav |
| Search Screen | DONE | `components/main/SearchScreen.tsx` | Region filters |
| Creator Profile | DONE | `app/creator/[slug]/` | **Reorganized** — see below |
| Following List | DONE | `components/main/FollowingList.tsx` | 5-follow limit |
| Premium Upgrade | DONE | `components/main/PremiumUpgrade.tsx` | Pricing cards |

### Creator Profile Architecture (Current — as of commit `a6e01df`)
```
app/creator/[slug]/
├── page.tsx                    # Server component — SEO metadata generation
└── CreatorProfileClient.tsx    # Client component — visual rendering (gold gradient)
```

### Additional Features Built
- Admin dashboard (`/admin`)
- Creator pipeline (`/admin/pipeline`)
- Sync tool (`/admin/sync`)
- Add creator form (`/admin/add-creator`)
- API routes for profile generation
- Email capture modal
- Share modal
- Firebase integration
- Vercel Analytics (`@vercel/analytics`)

### UI Components
- `BottomNav.tsx` - Tab navigation
- `CreatorCard.tsx` - Creator display cards
- `CreatorLinks.tsx` - External link buttons (with platform detection)
- `ExternalLink.tsx` - Safe external link with URL sanitization
- `Badge.tsx` - Status badges
- `Button.tsx` - shadcn/ui button
- `LammaLogo.tsx` - Brand logos (dark/light/gold-bg variants)
- `ShareModal.tsx` - Social sharing
- And more in `components/ui/`

---

## ACTIVE PRIORITIES

### Priority 1–5: COMPLETED ✓
- Brand & Visual Polish
- Creator Profile Completeness
- Image Management
- Data & Content (seeding, YouTube, Podcasts)
- SEO & Performance

### Priority 6: Code Quality & Link Fixes — COMPLETED (Session 4)
- [x] Fixed dead `/explore` links → now point to `/search` with query params
- [x] Search page reads `?topic=`, `?category=`, `?region=` query params on mount
- [x] Deleted unused grey card components (`components/creator/` directory)
- [x] Verified image fetcher already implemented (`lib/image-fetcher.ts` + `/api/creators/fetch-images`)
- [x] Build passes locally

### Priority 7: Production Deployment — IN PROGRESS
- [x] Vercel deployment working (both `main` and `vercel/set-up-vercel-web-analytics-in-m9kl9x` branches synced)
- [x] Vercel Analytics integrated
- [x] Creator profile design restored (gold gradient)
- [ ] Stripe integration for premium subscriptions
- [x] Run image fetcher batch check — all 71 creators already have images, no batch needed
- [x] Review and QA locally — all pages return 200, no server errors

### Priority 8: Engagement & Following System — COMPLETE (Session 5)
- [x] `hooks/useEngagement.tsx` — Track page views, profile views (already existed)
- [x] `EmailCaptureModal.tsx` — Email popup after engagement threshold (already existed)
- [x] `ActionGateModal.tsx` — Gate for Follow/Save when not logged in (already existed)
- [x] `EngagementWrapper.tsx` — Wired into app layout (already existed)
- [x] `hooks/useFollow.ts` — Firestore follow/unfollow with 5-follow free plan limit (already existed)
- [x] `app/api/subscribe/route.ts` — Save emails to Firestore `subscribers` collection (already existed)
- [x] Connect follow button to Firestore `users/{uid}/following` — Wired `useFollow` hook + `ActionGateModal` into `CreatorProfileClient.tsx`
- [x] Wire follow button into `CreatorCard.tsx` — Uses `useFollow` hook internally as fallback, with auth gate for unauthenticated users

---

## RECENT CHANGES LOG

### 2026-02-03 — Follow System Wiring (Session 5)

**Context:** Continuing from Session 4. The engagement and following system components all existed but the creator profile's follow button was using local `useState` instead of the Firestore-backed `useFollow` hook.

**Changes made:**
1. **Wired `useFollow` hook** into `CreatorProfileClient.tsx` — replaced local `useState` toggle with Firestore-backed `isFollowing(creator.id)`, `toggleFollow`, and `followLoading` state
2. **Added `ActionGateModal`** to creator profile — unauthenticated users clicking Follow see auth gate modal (sign up / sign in prompt)
3. **Follow error handling** — displays error message if follow fails (e.g., hitting 5-follow free plan limit)
4. **Disabled state** — follow button shows loading state while Firestore operation is in progress
5. **Wired `useFollow` into `CreatorCard.tsx`** — card uses `useFollow` hook internally as fallback when `isFollowing`/`onFollow` props aren't provided. Call sites that already pass these props (HomeScreen, FollowingList) continue working unchanged. Call sites that didn't (SearchScreen, WomenScholarsRow, LanguageRow, RegionSection, compare, collections) now automatically get Firestore-backed follow behavior.
6. **Added `ActionGateModal` to `CreatorCard.tsx`** — auth gate for unauthenticated follow clicks on any card
7. **Image fetcher check** — all 71 creators already have images, no batch update needed
8. **QA check** — all pages return 200 with no server errors (home, search, following, premium, creator profiles, collections, compare, search with query params)

**Files changed:**
- `app/creator/[slug]/CreatorProfileClient.tsx` — Added `useFollow` hook, `ActionGateModal`, auth-gated follow handler
- `components/ui/CreatorCard.tsx` — Added `useFollow` + `useAuth` hooks as internal fallback, `ActionGateModal`, `handleFollowAction` with auth check

**Build:** Passes locally with no errors.

### 2026-02-03 — Code Quality, Link Fixes & Cleanup (Session 4)

**Context:** Claude Chat created task docs in `~/Downloads/Update/` folder (`CLAUDE_CODE_TASKS.md` and `PROJECT_SYNC_UPDATED.md`). After auditing the codebase against these tasks, most features listed as "missing" were actually already implemented. The real issues found and fixed were:

**Issues found and fixed:**
1. **Dead `/explore` links** — Creator profile had clickable topics, categories, and regions linking to `/explore?...` but no `/explore` route exists. Fixed to `/search?...`
2. **Search page didn't read query params** — Added `useSearchParams()` + `useEffect` to `SearchScreen.tsx` so it pre-populates search term (from `?topic=`) and filters (from `?category=` and `?region=`) on mount
3. **Suspense boundary needed** — Wrapped SearchScreen in `<Suspense>` in `app/search/page.tsx` (required by Next.js for `useSearchParams`)
4. **Unused components deleted** — Removed `components/creator/` directory (5 files: `CreatorHeaderCard.tsx`, `CreatorStats.tsx`, `CreatorEmbeds.tsx`, `CreatorContent.tsx`, `index.ts`)

**What was already working (contrary to task doc expectations):**
- Social links bar — already rendered via `<CreatorLinks>` component
- YouTube section — already has About tab summary + Videos tab with recent videos grid
- Podcast section — already renders with image, episode count, listen button
- Books section — already renders with thumbnails, descriptions, preview links
- eBooks, Audiobooks, Courses tabs — all already implemented
- Image fetcher — `lib/image-fetcher.ts` and `/api/creators/fetch-images/route.ts` already existed

**Files changed:**
- `app/creator/[slug]/CreatorProfileClient.tsx` — `/explore` → `/search` links
- `components/main/SearchScreen.tsx` — Added query param reading
- `app/search/page.tsx` — Added Suspense boundary

**Files deleted:**
- `components/creator/CreatorHeaderCard.tsx`
- `components/creator/CreatorStats.tsx`
- `components/creator/CreatorEmbeds.tsx`
- `components/creator/CreatorContent.tsx`
- `components/creator/index.ts`

**Build:** Passes locally with no errors.

### 2026-02-03 — Creator Profile Reorganization (Session 3)

**Context:** The creator profile had a major design regression. Commit `de54fd9` introduced a shadcn/ui Card-based redesign that made the profile look washed out with grey overlays. The user wanted the original gold gradient design from commit `cc35b14` restored — but properly organized, not just copy-pasted.

**Issues encountered and fixed:**
1. **Design regression** — Reverted from grey card layout back to teal-to-gold gradient
2. **TypeScript errors** — `TierBadge` only accepted 3 tiers but type had 4 (`community` was added)
3. **VerificationLevelBadge** — didn't handle `'none'` value, would crash
4. **Vercel deploying wrong branch** — was building from `vercel/set-up-vercel-web-analytics-in-m9kl9x` instead of `main`
5. **Node version mismatch** — `engines` field in package.json forced Node 20 when Vercel had Node 24
6. **Non-existent packages in optimizePackageImports** — `@radix-ui/react-icons` and `framer-motion` not installed
7. **Missing `@vercel/analytics`** — was imported but not installed

**Final solution (commit `a6e01df`):**
- `page.tsx` — Server component for SEO metadata (fetches from Firestore, generates Open Graph/Twitter cards)
- `CreatorProfileClient.tsx` — Client component with the gold gradient design, all type issues fixed
- Both branches synced to same commit
- Build passes locally and on Vercel

**See `CLAUDE_CHAT_BRIEFING.md` for full technical details.**

### 2026-02-01 — SEO & Performance (Session 2)
- Created `lib/seo.ts`, `app/sitemap.ts`, `public/robots.txt`
- Updated `next.config.ts` with image optimization, security headers, caching
- Created data seeding system

### 2026-02-01 — Brand Polish (Session 1)
- Fixed logo SVGs with correct brand colors
- Confirmed tailwind.config.ts has complete brand palette

---

## KNOWN ISSUES

1. **Creator images** — Some profiles may show fallback avatar (first-letter gradient) instead of actual photo. Image fetcher exists at `/api/creators/fetch-images` — needs batch run on production to populate missing avatars.
2. **Premium flow** — Stripe integration not complete
3. ~~**`components/creator/` directory**~~ — **RESOLVED (Session 4)**: Old grey card components deleted.
4. **Vercel branch situation** — Both `main` and `vercel/set-up-vercel-web-analytics-in-m9kl9x` must stay synced. Any push to `main` should also be pushed to the Vercel branch.
5. ~~**Following system**~~ — **RESOLVED (Session 5)**: Follow button on creator profile and all CreatorCards now use Firestore-backed `useFollow` hook with auth gate for unauthenticated users.
6. ~~**Engagement tracking**~~ — **RESOLVED (Session 4/5)**: `EngagementWrapper` already wired into app layout with page view tracking, session timing, and email capture modal.

---

## FILE STRUCTURE (Key Files)

```
lamma-app/
├── app/
│   ├── layout.tsx            # Root layout with SEO + Vercel Analytics
│   ├── page.tsx              # Landing/splash
│   ├── sitemap.ts            # Dynamic sitemap from Firestore
│   ├── home/page.tsx         # Main home screen
│   ├── search/page.tsx       # Search page
│   ├── creator/[slug]/
│   │   ├── page.tsx          # Server component — SEO metadata
│   │   └── CreatorProfileClient.tsx  # Client component — gold gradient UI
│   ├── following/page.tsx    # Following list
│   ├── premium/page.tsx      # Premium upgrade
│   ├── admin/                # Admin tools
│   └── api/                  # API routes
│       └── admin/seed/route.ts  # Data seeding API
├── components/
│   ├── onboarding/           # 7 onboarding screens
│   ├── main/                 # Main app screens
│   ├── ui/                   # Reusable UI components
│   │   ├── CreatorLinks.tsx  # Social link badges (platform detection)
│   │   ├── ExternalLink.tsx  # Safe external links
│   │   └── button.tsx        # shadcn/ui button
│   ├── content/              # Video/podcast lists
│   ├── claim/                # Profile claiming
│   └── LammaLogo.tsx         # Brand logo component
├── hooks/
│   └── useCreators.ts        # Firestore hooks (useCreatorBySlug, useCreators, etc.)
├── contexts/
│   └── AuthContext.tsx        # Firebase auth context
├── lib/
│   ├── firebase.ts           # Firebase config
│   ├── seo.ts                # Central SEO configuration
│   ├── types/creator.ts      # Creator type definitions
│   ├── utils/links.ts        # URL sanitization, platform detection
│   ├── image-fetcher.ts      # Auto-fetch creator images
│   ├── youtube.ts            # YouTube API integration
│   └── podcast.ts            # Podcast API integration
├── public/
│   ├── robots.txt            # SEO robots file
│   ├── palm-teal.svg         # Brand palm tree icon (teal)
│   ├── palm-brown.svg        # Brand palm tree icon (brown)
│   ├── favicon.svg
│   └── icon.svg
├── scripts/
│   └── seed-creators.ts      # CLI seeding script
├── .nvmrc                    # Node 24
├── next.config.ts            # Performance optimizations
├── tailwind.config.ts        # Brand colors
└── package.json              # Dependencies (no engines field)
```

---

## CONTEXT FOR CLAUDE CODE

When starting a session, read this file first to understand:
1. What's already built (don't rebuild existing features)
2. Current priorities (what to work on)
3. Recent changes (what just happened)
4. Known issues (what needs fixing)

### Quick Commands
```bash
cd /Users/sansanfiles/Downloads/lamma-antigravity-package/lamma-app
npm run dev          # Start dev server (port 3000)
npm run build        # Production build
npm run lint         # Run linter
```

### Environment
- Node.js 24 (see .nvmrc)
- Firebase project configured in `.env.local`
- Vercel deployment configured (pushes to both `main` and `vercel/set-up-vercel-web-analytics-in-m9kl9x`)

### Git Push Checklist
When pushing changes:
```bash
git push origin main
git push origin main:vercel/set-up-vercel-web-analytics-in-m9kl9x
```

---

## HANDOFF NOTES

### From Claude Chat to Claude Code:
```
Read PROJECT_SYNC.md in the repo root first. It has:
- Current status of all features
- Active priorities
- Recent changes
- Known issues

Then work on: [SPECIFIC TASK HERE]
```

### From Claude Code to Claude Chat:
After implementation, update this file with:
1. What was changed (files, features)
2. Any new issues discovered
3. What's ready for next steps

---

## DOCUMENTATION REFERENCES

| Document | Purpose |
|----------|---------|
| `lamma-antigravity-prompt.md` | Complete build specification |
| `Lamma-Brand-Guidelines-GATHERING-TREE.md` | Brand identity, colors, logo usage |
| `Lamma-Core-Architecture-Principles.md` | Technical architecture |
| `Lamma-Region-Based-Community-Selection.md` | Region/country data structure |
| `CLAUDE_CHAT_BRIEFING.md` | Technical briefing on profile issues for Claude Chat |

---

## SYNC CHECKLIST

Before switching between Claude Chat and Claude Code:

- [x] This file is up to date
- [x] Recent changes are logged
- [x] Active priorities are current
- [x] Known issues are documented
- [x] Git status is clean (committed and pushed)

---

*Last sync by: Claude Code (Session 5)*
*Last sync date: 2026-02-03*
*Next action: Stripe integration for premium subscriptions, then production deploy and final QA*
