# PROJECT_SYNC.md - Lamma+ Development Status
## Last Updated: 2026-02-01

This file is the **source of truth** for syncing between Claude Chat (planning) and Claude Code (implementation).

---

## PROJECT OVERVIEW

**App:** Lamma+ (Islamic Scholar Discovery Platform)
**Stack:** Next.js 14+ / Tailwind CSS / Firebase / Vercel
**Status:** MVP Development

### Brand Colors
```
Primary Teal:    #0D7377  (buttons, links)
Deep Teal:       #1D4E5F  (dark text, accents)
Teal Light:      #E6F4F4  (selected states)
Warm Gold:       #F5B820  (featured, premium)
Gold Light:      #FEF9E7  (subtle backgrounds)
```

### Project Location
```
/Users/sansanfiles/Downloads/lamma-antigravity-package/
├── lamma-app/                 # Main Next.js application
├── Lamma-Brand-Guidelines-GATHERING-TREE.md
├── Lamma-Core-Architecture-Principles.md
├── Lamma-Region-Based-Community-Selection.md
├── lamma-antigravity-prompt.md  # Complete build spec
└── PROJECT_SYNC.md            # THIS FILE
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
| Creator Profile | DONE | `components/main/CreatorProfile.tsx` | Bio, content tabs |
| Following List | DONE | `components/main/FollowingList.tsx` | 5-follow limit |
| Premium Upgrade | DONE | `components/main/PremiumUpgrade.tsx` | Pricing cards |

### Additional Features Built
- Admin dashboard (`/admin`)
- Creator pipeline (`/admin/pipeline`)
- Sync tool (`/admin/sync`)
- Add creator form (`/admin/add-creator`)
- API routes for profile generation
- Email capture modal
- Share modal
- Firebase integration

### UI Components
- `BottomNav.tsx` - Tab navigation
- `CreatorCard.tsx` - Creator display cards
- `CreatorLinks.tsx` - External link buttons
- `Badge.tsx` - Status badges
- `Button.tsx` - shadcn/ui button
- `Logo.tsx` / `LammaLogo.tsx` - Brand logos
- `ShareModal.tsx` - Social sharing
- And more in `components/ui/`

---

## ACTIVE PRIORITIES

### Priority 1: Brand & Visual Polish - COMPLETED ✓
- [x] Logo SVGs fixed with correct brand colors (#0D7377 teal, #F5B820 gold)
- [x] Palm tree icons using correct teal (#0D7377)
- [x] tailwind.config.ts has all brand colors configured

### Priority 2: Creator Profile Completeness - COMPLETED ✓
- [x] Display ALL creator data on profile page
- [x] Social links, podcasts, books, languages displayed
- [x] "Claim this profile" CTA implemented

### Priority 3: Image Management - COMPLETED ✓
- [x] Auto-fetch missing creator images via `lib/image-fetcher.ts`
- [x] Fallback avatar system using UI Avatars service
- [x] Multiple image sources: YouTube, Knowledge Graph, Wikipedia

### Priority 4: Data & Content - COMPLETED ✓
- [x] Seed database system created
- [x] YouTube API integration
- [x] Podcast APIs connected

### Priority 5: SEO & Performance - COMPLETED ✓
- [x] Central SEO configuration (`lib/seo.ts`)
- [x] Dynamic metadata for creator pages
- [x] JSON-LD structured data (Organization, Website, Person schemas)
- [x] robots.txt created
- [x] Dynamic sitemap generation (`app/sitemap.ts`)
- [x] Next.js config optimized for performance
- [x] Image optimization with remote patterns
- [x] Security headers configured
- [x] Font display swap for FOIT prevention

### Priority 6: Production Deployment
- [x] Push to git for Vercel deployment
- [ ] Stripe integration for premium subscriptions
- [ ] Analytics integration

---

## RECENT CHANGES LOG

### 2026-02-01 (Today) - Session 2 (Continued)

#### SEO Implementation
- Created `lib/seo.ts` - Central SEO configuration with:
  - Site metadata (name, description, keywords)
  - Default metadata with Open Graph & Twitter cards
  - `generatePageMetadata()` helper for static pages
  - `generateCreatorMetadata()` for dynamic creator SEO
  - JSON-LD schema generators (Organization, Website, Person, Breadcrumb)

- Updated `app/layout.tsx` with:
  - Centralized SEO imports
  - JSON-LD structured data scripts
  - Font preloading with display swap
  - Preconnect hints for external resources

- Converted `app/creator/[slug]/page.tsx` to server component:
  - Dynamic metadata generation from Firestore
  - JSON-LD Person schema for each creator
  - Client component separation (`CreatorPageClient.tsx`)

- Created `public/robots.txt`:
  - Allow all public pages
  - Disallow /admin and /api routes
  - Sitemap reference

- Created `app/sitemap.ts`:
  - Dynamic sitemap generation
  - Includes all static pages
  - Auto-includes all creator profiles from Firestore

#### Performance Optimizations
- Updated `next.config.ts` with:
  - Image optimization (AVIF, WebP)
  - Remote patterns for YouTube, Wikipedia, Firebase, Amazon, Google
  - React strict mode enabled
  - Compression enabled
  - Package import optimization (lucide-react, radix-ui, framer-motion)
  - Security headers (XSS protection, content-type, frame-options)
  - Static asset caching headers

### 2026-02-01 (Today) - Session 2 (Earlier)
- Created data seeding system:
  - `/api/admin/seed` API endpoint
  - `scripts/seed-creators.ts` CLI script
  - Added seed buttons to admin dashboard

### 2026-02-01 (Today) - Session 1
- Fixed logo SVGs with correct brand colors
- Confirmed tailwind.config.ts has complete brand palette
- Reviewed creator profile system - fully implemented

---

## KNOWN ISSUES

1. **Creator images** - Some may still be missing (use admin seed tool)
2. **Premium flow** - Stripe integration not complete
3. **Analytics** - Not yet integrated

---

## FILE STRUCTURE (Key Files)

```
lamma-app/
├── app/
│   ├── layout.tsx            # Root layout with SEO
│   ├── page.tsx              # Landing/splash
│   ├── sitemap.ts            # Dynamic sitemap
│   ├── home/page.tsx         # Main home screen
│   ├── search/page.tsx       # Search page
│   ├── creator/[slug]/
│   │   ├── page.tsx          # Server component with dynamic SEO
│   │   └── CreatorPageClient.tsx  # Client component
│   ├── following/page.tsx    # Following list
│   ├── premium/page.tsx      # Premium upgrade
│   ├── admin/                # Admin tools
│   └── api/                  # API routes
│       └── admin/seed/route.ts  # Data seeding API
├── components/
│   ├── onboarding/           # 7 onboarding screens
│   ├── main/                 # Main app screens
│   ├── ui/                   # Reusable UI components
│   ├── creator/              # Creator profile components
│   ├── content/              # Video/podcast lists
│   └── claim/                # Profile claiming
├── lib/
│   ├── firebase.ts           # Firebase config
│   ├── seo.ts                # Central SEO configuration
│   ├── image-fetcher.ts      # Auto-fetch creator images
│   ├── youtube.ts            # YouTube API integration
│   ├── podcast.ts            # Podcast API integration
│   └── data/creators.ts      # Static creator data
├── public/
│   ├── robots.txt            # SEO robots file
│   ├── favicon.svg
│   ├── icon.svg
│   └── logo-dark.svg / logo-light.svg
├── scripts/
│   └── seed-creators.ts      # CLI seeding script
├── next.config.ts            # Performance optimizations
└── tailwind.config.ts        # Brand colors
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
- Node.js required
- Firebase project configured in `.env.local`
- Vercel deployment configured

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

---

## SYNC CHECKLIST

Before switching between Claude Chat and Claude Code:

- [x] This file is up to date
- [x] Recent changes are logged
- [x] Active priorities are current
- [x] Known issues are documented
- [ ] Git status is clean (committed or stashed)

---

*Last sync by: Claude Code*
*Last sync date: 2026-02-01*
