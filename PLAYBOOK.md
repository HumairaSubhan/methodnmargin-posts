# Method & Margin: daily Instagram playbook

Shop: https://www.etsy.com/shop/MethodNMargins · Instagram: @methodnmargin
Metricool brand id (blogId): 7266413 · timezone Asia/Riyadh

## FREE PLAN LIMIT — read first
Metricool is on the **Free plan: max 20 published posts per calendar month** (an Instagram post and a Pinterest pin count as 2). Posts over the limit fail with "You have reached your Metricool account limit". So:
- **Fixed monthly calendar (20 per month):**
  - Pinterest pins on days **1, 3, 5, 7, 9, 11, 13, 15, 18, 21, 24, 27** at **12:30** Asia/Riyadh (12 pins)
  - Instagram posts on days **2, 6, 10, 14, 17, 20, 23, 28** at **10:00** (12:00 on Sat/Sun) (8 posts)
- Each slot gets its OWN image (do not post the same image on both networks). Never schedule a 21st post in a month: count that month's scheduled + published posts in Metricool getScheduledPosts first.
- If the owner later upgrades Metricool to a paid plan, he will say so; only then go back to more posts.

## Routine (what the scheduled run does)
1. `git pull`. Read this file and `LOG.md`.
2. Look at the calendar slots in the **next 10 days**. Check Metricool getScheduledPosts for that range. Create only the slots that are missing (usually 2–5 per run). If nothing is missing, stop and say so.
3. For each missing slot: one product only, alternate products (look at the previous slot in LOG.md), a feature/hook not used in the last 15 posts, a different layout from the last 7. Write `tools/batch_YYYY-MM-DD.py` (`from lib import *`, copy the style of `tools/batch_2026-11-26b.py`), render to `posts/YYYY-MM-DD-<product>-<slug>.jpg`.
4. Look at every rendered image (Read it): no overlaps, no cut-off or wrapped headline, no empty gaps, nothing repeated inside an image, every claim true (facts below).
5. Commit + push (`git -c push.negotiate=true push`). Image URL = `https://raw.githubusercontent.com/HumairaSubhan/methodnmargin-posts/main/posts/<file>.jpg`.
6. Schedule with Metricool `createScheduledPost` (instagram: type POST, caption rules below; pinterest: rules below), autoPublish true, at the slot time.
7. Add a line per post to `LOG.md`, commit, push.

## Pinterest (drives Etsy clicks; links are clickable there)
- Pins (only on the pin days of the calendar above) use network "pinterest" and pinterestData: boardId = **"1072560536196882359"** (the board "ADHD Budgeting."), pinTitle (≤ 100 chars, keyword-rich, e.g. "ADHD Paycheck Planner: know what's safe to spend until payday"), pinLink = https://www.etsy.com/shop/MethodNMargins, pinNewFormat true; text = 1–2 plain sentences with keywords (no hashtags); mediaAltText describing the image.
- If Metricool says that board id is invalid, send boardId "ADHD Budgeting" once: the error lists the boards; use the id of the ADHD Budgeting board. Never pin ADHD posts to the "Small Business ..." boards.
- Log pins in LOG.md with their Metricool id.

## Hard rules
- **One product per image. Never put both planners in one image, never compare them.**
- Shop link `etsy.com/shop/MethodNMargins` printed on every image (use `cta()`), caption says "Link in bio".
- Only real features (lists below). No prices (they change with sales). No "works on phone" claim for the Paycheck Planner.
- 1080×1350 canvas (rendered at 2×), brand line "METHOD & MARGIN" at top, big Lora headline (≤ 2 lines, roughly ≤ 22 characters per line at 96px), Poppins for everything else, high contrast, large text.
- Each post a different layout/hook from the last 15 in `LOG.md`; reuse a feature only after 10+ days and then with a new angle. Mix formats: bold hook + mockup, relatable quote, "3 things", myth vs fact, before/after (text only, no fake data), checklist, single feature close-up, question post.
- Paycheck Planner = navy `NV` + gold `GOLD` + cream `CRM`. Budget Planner = green `G`/`GD` + cream `BG` + lime `LIME` (clay `CL` accent ok).
- Captions: 2–4 short lines, hook first, one emoji max per line, "🛒 Link in bio", 5–7 hashtags (#adhd #adhdadults + topic tags). Ask a question or "comment X" sometimes for engagement.

## Product facts — ADHD Paycheck Planner (assets/paycheck/)
Offline single-file app in the browser, pay once, no account, no subscription, data stays on device, free demo in listing.
Home: "Left to spend" until payday with daily amount and days-to-payday ring; "What should I do right now?" = 3 next steps ("Just do these 3"); Focus / Full view; Log spending; Add bill.
Pages: Paycheck (where every dollar of this paycheck goes), Bills (per paycheck, still to cover, mark paid), Plan (spending plan per category), Insights, Monthly review, Savings & goals (jars), Debts, Net worth, Tools.
Tools/features: Can I afford this?, Cool-off list (wait before you buy, then decide), Spending log, Catch up, Import bank CSV, Undo + History, themes (emerald, graphite, ocean, rose, sapphire, dark modes), number styles.
Sample data: paycheck $610, set aside $385, spending plan $190, left to spend $225.00, $37.50 a day, payday Dec 11.
Good shots: e-hero, e-now, e-cooloff(-c), s-afford, s-catchup, p-bills, p-plan, p-paycheck, p-spending, p-goals, d-home, d-paycheck, d-goals, d-debts, d-worth, d-insights, t-* themes.

## Product facts — ADHD Budget Planner (assets/budget/)
Offline, pay once, no account, no subscription, works offline, data stays on device, free demo in listing.
Safe to spend today (everyday envelope money left ÷ days left; spend less today, tomorrow gets more); Focus view + Customize Today; envelope budget (everyday vs planned, leftovers roll over, move money); plan next month early; set aside first (bills, subscriptions, sinking funds, goals, debt payments); money not given a job; "I spent…" quick log; spending search; bank CSV import; spreadsheet import; Can I afford this?; cool-off list (48 hours); gentle overspending help; bills calendar (calendar/list, autopay); subscriptions (monthly + yearly, renewal dates); sinking funds; savings goals; debts (APR, payoff month, update from statement); no-spend day streaks ("a missed day never erases the ones before it"); weekly check-in (~2 min, 4 steps); 7 themes + dark mode, text size, easier-to-read font, higher contrast, hide amounts, calm animations, currency & date formats; backup & restore; undo & recent changes.
NOT in the app (never claim): charts/insights, CSV/PDF export, reminders/notifications, calendar export, voice logging, automatic backup.
Sample data: safe to spend $46.93, money in $4,200, set aside $1,781.99, in envelopes $1,010.
Good shots: e-hero, e-envelopes, e-setaside, e-goal, e-debt, e-sub1/2, e-fund1/2, s-afford, s-cooloff, s-logspend, s-checkin, s-recovery, s-usedup, p-today, p-focus, p-budget, p-bills, p-habits, p-th-* themes, d-today, d-bills, d-budget.

## Etsy listing links (put the right one in every caption + Pinterest pinLink)
- Goal Planner 2027: https://www.etsy.com/listing/4632940962/adhd-goal-planner-2027-digital-habit
- Debt Payoff Tracker: https://www.etsy.com/listing/4630424586/adhd-debt-payoff-tracker-app-snowball
- Pricing App (Etsy Pricing Calculator): https://www.etsy.com/listing/4593765609/product-pricing-app-for-small-business
- Budget Planner: https://www.etsy.com/listing/4623156731/adhd-budget-planner-app-safe-to-spend
- Paycheck Planner: https://www.etsy.com/listing/4618516549/adhd-paycheck-budget-planner-app-for
Boards: ADHD products -> 1072560536196882359; Pricing App -> 1072560536196828564 (Small Business Finance & Spreadsheets).

## Product facts — ADHD Goal Planner 2027 (assets/goal/) · palette cream #F1EADF, ink #1C1C1C, blue #2456E0, red accent #D23A2E
Offline single HTML file, no account, free demo, YouTube tutorial. Up to 3 goals at a time (extras on a Someday list, "Make it a goal"). Goal types: habit, number, money, milestone. "Stop…" goals get a start-goal suggestion. Word of the year. If–then plan, 2-minute version, first tiny step. Today: one tiny step per goal, Mark done, 2-min, Add money / Add 1, Log progress (L). No streaks: "22 of the last 30 days", totals never reset, missed days fixable from calendar. Make it smaller, pause a goal, finish date at current pace. 2-minute weekly review (3 questions + next week's tiny steps). Fresh start any day (keep/smaller/pause/swap). Check-ins mid-January and early February. My year, rewards & badges, printables, backups. iPhone/iPad NOT recommended (use computer or Android) — never claim iPhone.
Sample: Maya, word "Steady", Eat fruit with lunch 22/30, $860 of $2,000 emergency fund (43%), 5 of 12 books.

## Product facts — ADHD Debt Payoff Tracker (assets/debt/) · palette slate #27344F, teal #8CCFC2 / #2F7D74
Offline single file, pay once, no subscription, no account, no bank login, works on computer and phone browsers (Add to Home Screen). Debt-free date on Home, interest clock (cost today, days/weeks/months to go), "What should I do right now?" up to 3 steps, Focus/Full, Log payment (N), search Ctrl+K, undo, hide amounts. Debts: types incl. card, student, car, medical, BNPL; APR, minimum (fixed or card style), due day, credit limit, mine/partner/joint. Payoff plan methods: Avalanche, Snowball, Quick-win hybrid, Cash flow, Credit score, My order; "Which method suits me?"; monthly budget slider; strategy race; saved vs minimums. Payments, statement import (CSV/XLSX template), What if lab, progress/rewards/celebrations, calendar & reminders (in-app), tools, themes, backups.
Sample: Maya, Dec 2028 debt free, $1,850/month, Snowball, 23% paid off, first debt gone Dec 2026 (Laptop), saved vs minimums $11,667.52.

## Product facts — Pricing App v2 / "Etsy Pricing Calculator" (assets/pricing/) · palette dark #0F2230, teal #14A39A, cream #F5F0E6, gold #E3B65A
Offline single HTML file, no login, no subscription, no spreadsheet needed. True cost per unit (materials, packaging, labor, overhead, shipping of supplies, units per batch, wastage). Where do you sell? one tap: Etsy, Etsy + Offsite Ads, Shopify, Amazon Handmade, Custom (fees vary by country; check). Target margin or markup. Shipping: none / buyer pays / free. Results: recommended price, margin meter vs goal, profit per unit, markup, break-even price, break-even discount, units to cover monthly costs, wholesale price/profit, "How we got here". Price comparison table + chart, batch cost builder, price simulator, saved products (avg/best/lowest margin, search, sort, duplicate), CSV/JSON export, print/PDF report, 5 themes light+dark. Designed for desktop; adapts to tablet/phone. Not a tax tool.
Sample: Vanilla Soy Candle, true cost $9.80, recommended $20.95, 40% target, break-even $11.33.

## Current daily plan (owner, 11 Dec 2026 — overrides the handoff)
- 2 reels a day: 12:00 and 19:00 Riyadh → IG Reel + TikTok + YouTube Short + Pinterest video pin (TikTok needs tiktokData.title; mark commercialContentOwnBrand true).
- Images: 2 a day IG + Pinterest, 3 a day Pinterest only.
- Reel style the owner approved: light cream backgrounds with soft circles (like the image posts), app inside a laptop, camera zooms, cursor clicks/typing, pop-out number cards, Epidemic Sound SFX set v2 + jazz piano beat (see LOG "SFX v2"). Renderer tools/reels/reel3.py, mixer tools/reels/mix2.py. Every caption carries the product's Etsy listing link.


## Reel music (owner, 11 Dec 2026)
Use the Piano Beat loop (Epidemic 18544e4f-944e-41fc-82f0-f9c3ffbf39eb), kept LOW (-21 dB in mix3.py). The jazz loop was rejected as "too weird". Re-download every track for every new video.


## Style v2 (owner, 14 Dec 2026) — use from now on
- Pinterest-only pins: 1000x1500, rotate the 3 looks (poster / polaroid / editorial) from the owner's Etsy listing images. tools/lib2.py.
- Instagram image slots: 5-slide carousels (bold hook with SWIPE sticker → one step per slide → product slide with "link in bio"). Pinterest copy of that slot = a 2:3 pin in one of the 3 looks.
- Every slide/pin still carries etsy.com/shop/MethodNMargins.
- Reels: no bass "impact" hit at the start or the end (owner hates it).

## Reels v3 (owner, 14 Dec 2026) — REPLACES the 2-reels/day rule
- ONE reel per day, 12:00 Riyadh (2 pm PKT), IG Reel + TikTok + YouTube Short + Pinterest video.
- Format: high-quality animated explainer like "5 ADHD money habits" (tools/reels/explainer3.py): top progress bar, "// x of n" label + chip, kinetic headline words (Poppins Black + DM Serif italic accent), animated cards with REAL app sample numbers, alternating pastel backgrounds, navy hook + outro, no avatar.
- Voiceover: owner makes it in ElevenLabs (male "Aeon – Calm Professional Narrator"). We write the script first, then time the animation to his file.
- Sound: voice on top; SFX -16 dB extra, music -34 dB and ducked (tools/reels/mix6.py). No bass impacts.

## Brand name (owner, 24 Dec 2026)
Write the brand as **Method & Margins** (with s) on every image and reel. Shop URL stays etsy.com/shop/MethodNMargins. Real app screenshots may still show "METHOD & MARGIN" in the app UI; leave those as they are.
