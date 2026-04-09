# Workspace

## Overview

pnpm workspace monorepo for EAMCET Prep Portal — a comprehensive exam preparation platform with 10-agent modular architecture.

## Stack

- **Monorepo tool**: pnpm workspaces
- **Node.js version**: 24
- **Package manager**: pnpm
- **TypeScript version**: 5.9
- **API framework**: Express 5
- **Frontend**: React + Vite + shadcn/ui + Tailwind CSS
- **Database**: Supabase (PostgreSQL)
- **AI**: Pluggable provider (OpenAI / Gemini) via `AI_PROVIDER` env var; default OpenAI gpt-4o-mini
- **Auth**: Supabase Auth (email/password)
- **Routing**: wouter (frontend), Express Router (backend)
- **API codegen**: Orval (from OpenAPI spec)
- **Build**: esbuild (API server), Vite (frontend)

## Architecture — 10 Agent System

1. **Test Engine Agent** — Mock, subject, topic, custom test modes with question selection
2. **Credit Agent** — 3-tier freemium (Free: 2 tests, Practice: 5 tests, Pro: 30 tests/month)
3. **Analytics Agent** — Trends, subject/topic breakdown, speed, accuracy, improvement tracking
4. **AI Explanation Agent** — Gemini-powered step-by-step solutions for wrong answers
5. **Exam Pattern Agent** — EAMCET-weighted question generation from exam_patterns table
6. **PYQ Tracking Agent** — Year appearances and frequency tracking in golden_questions
7. **Session Agent** — Draft save/restore, session creation, detailed reports with comparison
8. **Profile Agent** — Student profile management
9. **Question Bank Agent** — 1100 questions (500 Math, 300 Physics, 300 Chemistry) with CRUD; includes PYQs from AP/TS EAMCET 2015–2024
10. **Institution Agent** — B2B college support with access codes, admin dashboards, member management

## Database Tables (Supabase)

- `golden_questions` — Question bank with subject, topic, difficulty, options, year_appearances
- `student_sessions` — Test sessions with responses, scores, analytics
- `student_profiles` — Student info (college, state, target exam year)
- `draft_sessions` — Auto-saved test progress
- `student_credits` — Freemium plan tracking (plan_type, tests_total, tests_used, expiry)
- `exam_patterns` — EAMCET exam weightage per subject/topic
- `institutions` — B2B college entities with access codes
- `institution_members` — Student-institution membership (roles: admin, faculty, student)
- `payment_orders` — Razorpay payment tracking (order_id, payment_id, signature, status)

## Backend Routes

- `GET /api/questions` — All questions
- `GET /api/questions/mock` — Balanced mock test (5 per subject, ordered: Math→Physics→Chemistry)
- `GET /api/questions/subject/:subject` — Subject-filtered questions
- `GET /api/questions/topic/:topic` — Topic-filtered questions
- `POST /api/questions/custom` — Custom filtered test
- `GET /api/questions/subjects` — Subject/topic catalog
- `GET /api/questions/stats` — Question bank statistics
- `POST /api/sessions` — Create session (auth required, server-enforced student_id)
- `GET /api/sessions/:sessionId` — Session report with enriched responses (auth required)
- `GET /api/sessions/student/:id/analytics` — Full analytics (auth required, owner only)
- `GET /api/credits` — Check user's credit/plan status (auth required)
- `POST /api/credits/init` — Initialize free plan (auth required)
- `POST /api/credits/use` — Consume a test credit (auth required)
- `GET /api/patterns/:examType` — Exam pattern data
- `GET /api/patterns/:examType/generate` — Generate weighted test
- `POST /api/patterns/` — Create/update pattern (auth required)
- `POST /api/institutions` — Create institution (auth required)
- `POST /api/institutions/join` — Join via access code (auth required)
- `GET /api/institutions/my` — User's memberships (auth required)
- `GET /api/institutions/:id/results` — Admin aggregate results (auth required)
- `GET /api/institutions/:id/members` — Admin member list (auth required)
- `POST /api/explain` — AI explanation via Gemini
- `GET/PUT/DELETE /api/sessions/draft` — Draft management (auth required)
- `POST /api/payments/create-order` — Create Razorpay order (auth required)
- `POST /api/payments/verify` — Verify payment & upgrade credits (auth required)
- `GET /api/payments/history` — User's payment history (auth required)

## Frontend Pages

- `/` — Landing page
- `/sign-in`, `/sign-up` — Authentication
- `/complete-profile` — Profile setup
- `/dashboard` — Main hub with stats, credits, analytics preview
- `/tests` — Test mode selection (mock, subject, topic, custom)
- `/mock-test` — Test taking page with countdown timer, question navigator, subject-ordered questions (Math→Physics→Chemistry), auto-submit on timer expiry
- `/report/:sessionId` — Detailed report with collapsible AI explanation dropdowns for wrong answers
- `/analytics` — Full analytics dashboard with trends, breakdowns
- `/pricing` — Plan comparison and Razorpay payment checkout
- `/institution` — Join college / register college / admin dashboard (create institution form, access code display, member list, aggregate stats)

## AI Usage

- **Provider abstraction** — `artifacts/api-server/src/lib/ai-provider.ts` supports OpenAI and Gemini. Switch by setting `AI_PROVIDER` env var ("openai" or "gemini"). Override model with `AI_MODEL`.
- **AI Explanations** — Step-by-step solutions for wrong answers, cached per question in `golden_questions.ai_explanation`. Once cached, no AI call needed.
- **Question Generation** — `scripts/generate_questions_gemini.py` (manual, one-time batch)
- **Pre-generate Explanations** — `scripts/pregenerate_explanations.py` warms the cache for all questions. Also supports provider switching via `AI_PROVIDER`.
- **Analytics** — Pure code (arithmetic: averages, percentages, comparisons). No AI involved.

## Key Commands

- `pnpm run typecheck` — full typecheck across all packages
- `pnpm run build` — typecheck + build all packages
- `pnpm --filter @workspace/api-spec run codegen` — regenerate API hooks
- `pnpm --filter @workspace/api-server run dev` — run API server locally
- `pnpm --filter @workspace/eamcet-portal run dev` — run frontend locally
- `python3 scripts/pregenerate_explanations.py` — pre-generate all AI explanations (run once)

## Environment Variables

- `SUPABASE_URL` — Supabase project URL
- `SUPABASE_KEY` — Supabase anon key
- `AI_PROVIDER` — "openai" or "gemini" (default: openai)
- `OPEN_API_KEY` — OpenAI API key (when AI_PROVIDER=openai)
- `GEMINI_API_KEY` — Google Gemini API key (when AI_PROVIDER=gemini)
- `AI_MODEL` — Override AI model name (optional)
- `SESSION_SECRET` — Express session secret
- `RAZORPAY_KEY_ID` — Razorpay Key ID (test: rzp_test_*, live: rzp_live_*)
- `RAZORPAY_KEY_SECRET` — Razorpay Key Secret

## Security

### Authentication & Authorization
- ALL question endpoints (including browse and mock) require `requireAuth` middleware
- All session/analytics/credit routes require `requireAuth` middleware
- AI explanation endpoint requires authentication (prevents unauthenticated cost abuse)
- Session creation enforces `student_id = req.userId` server-side
- Session read routes verify ownership (403 for non-owner)
- Institution admin routes verify admin/faculty role
- Test mode access enforced server-side: Free=mock only, Practice=mock+subject, Pro=all modes

### Server-side Answer Verification
- Session submission re-verifies `is_correct` server-side against `golden_questions.correct_answer`
- Client-reported `total_score` is overridden with server-calculated score
- Browse endpoint (`GET /api/questions`) strips correct answers entirely

### Rate Limiting (`middlewares/rateLimiter.ts`)
- Global: 120 req/min per IP
- AI explanations: 15 req/min per user
- Question endpoints: 30 req/min per user

### Input Validation (`middlewares/validate.ts`)
- Schema validation on all POST bodies (sessions, explain, institutions, profile, drafts, custom questions)
- Individual response validation (question_id type, selected_option 1-4, is_correct boolean)
- String sanitization: HTML tag stripping, length limits on all text inputs
- Institution codes sanitized to alphanumeric + hyphens only
- Numeric inputs clamped to safe ranges (e.g. per_subject max 20, count max 100)

### Security Headers
- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: DENY`
- `X-XSS-Protection: 1; mode=block`
- `Referrer-Policy: strict-origin-when-cross-origin`
- `X-Powered-By` header removed
- Request body size limited to 1MB

### Data Protection
- `ai_explanation` stripped from all question responses (only served via `/api/explain`)
- `correct_answer` stripped from browse endpoint (test endpoints keep it for client grading)
- Credits tracked server-side; cannot be manipulated from frontend
- Frontend locks restricted mode cards with visual indicators (lock icon, "Upgrade to Unlock")

### Custom Test Builder
- Pro users can build custom tests with multi-select subjects, topics, difficulty levels, and question count
- Max 25 questions per subject, 75 total
- URL params: `mode=custom&subjects=Math,Physics&topics=...&difficulties=Easy,Hard&count=20`
- Backend enforces per-subject limit server-side

### Pricing Page
- Publicly accessible (no auth required) at `/pricing`
- Shows 3-tier plan comparison with Razorpay checkout integration
