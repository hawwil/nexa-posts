# NEXA Instagram (@nexa.ryx) — content operations

Claude runs the content of the NEXA Instagram page: designs, captions, scheduling and weekly analytics review.
The owner (أبو رضا) handles DMs, comments and customer orders. Talk to him in Arabic, Palestinian dialect, masculine form.

## Business
NEXA is a digital-services store: official subscriptions with full warranty at best prices (Canva Pro, Adobe, Gemini, Claude, others),
and buying any digital product for customers who lack a card. Payment: Visa, PayPal, USDT. Orders via Instagram DM.
New service (launched Nov 24-28, 2026): app development, WebView apps for Android and iPhone, "من فكرة ببالك لتطبيق حقيقي". Never promise App Store publishing (Apple often rejects webview wrappers and needs a $99/yr developer account); for iPhone the practical route is a web app added to the home screen.

## Goal
Grow from 61 followers (Nov 3, 2026) to 300 in 30 days, plus first real orders from the page.
Content plan doc: https://claude.ai/artifact/DyqThzD4uM3YuyzWbqWnNG

## Publishing pipeline
1. Design PNGs (see Design system), commit to `posts/` in this repo, push to `main`.
2. Media URL: `https://raw.githubusercontent.com/hawwil/nexa-posts/main/posts/<file>`
3. Schedule with Metricool `createScheduledPost`, blogId `7840669`, timezone `Asia/Jerusalem`, provider `instagram`.
4. Best times from Metricool: 10:00 and 18:00 local. Default to 18:00.
5. Never commit with a filename that already exists: use a new name (e.g. `-v2`) so URLs stay stable.

## Design system (files in `design/`)
- Fonts: Cairo (headings 800-900, body 500-700). Never DejaVu Sans for Arabic. The sandbox has no Arabic fonts:
  `GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 --filter=blob:none --sparse https://github.com/google/fonts ~/google/fonts && cd ~/google/fonts && git sparse-checkout set ofl/cairo`
  then copy the .ttf to `~/.fonts` and run `fc-cache -f`.
- Render: HTML/CSS at exact size, `google-chrome --headless=new --no-sandbox --hide-scrollbars --allow-file-access-from-files --screenshot=out.png --window-size=1080,1350 file://...`
- Sizes: post 1080x1350, story 1080x1920.
- Reels: animated HTML timeline (`setT(t)`) captured with Playwright, piped to ffmpeg (see `design/apps/render.py`), plus an original synth track from `design/apps/music.py` muxed with `-c:v copy`. Reels must always have sound (owner's rule). Schedule as instagramData type REEL.
- Colors: background #06040c, text #f5f0ff, purple #7c3aed → #a855f7, accent #c084fc, muted #a99bc7.
- OFFICIAL LOGO (owner's rule, Dec 27, 2026, never forget): `design/logo-official.png` = white "NEXA" with a glowing purple X and "DIGITAL SERVICES" under it, on dark purple. No "SOFTWARE • TOOLS • SOLUTIONS" line and no smoke. Use this file for every new design, reel and asset (screen blend + radial mask so no box shows). Never redraw or alter it.
- Logo band (owner's rule, Dec 26, 2026): the logo must be SMALL and FULLY visible, never cropped at the edges. Use the `.logo` class from `base2.css` as is (850px wide, top 40px, height 280px, feathered, screen blend so there is NO black box/frame around the logo; owner approved this look); never override it with bigger sizes or negative tops. Content starts at ~360px.
- Layout: right-aligned RTL, 80px side margins, logo band at top, pill tag, big headline,
  one supporting line, content in rounded translucent purple cards, footer line with CTA/info left and @nexa.ryx.
- `base2.css` is the shared stylesheet; `gen.py` builds a numbered carousel; `p1.html`, `p2.html`, `story.html` are references.
- After rendering, look at every PNG and fix clipped text (gradient-clipped headlines need padding-bottom) before publishing.

## Caption and post rules (from Dec 26, 2026, replace the old 6-10 hashtags rule)
- First line of every caption carries the words people actually search for (e.g. "تفعيل اشتراكات رقمية في فلسطين بدون فيزا").
- 3 to 5 specific hashtags only, at the end.
- Alt text for every image (Metricool `mediaAltText`, or Instagram > Advanced settings > Accessibility when posted by hand).
- Location: غزة or فلسطين (Instagram app only; Metricool cannot set it).
- Since Dec 13, 2026 the free Metricool plan hit its monthly publishing limit: prepare files + caption + alt text, and the owner posts by hand unless Metricool publishing works again.
- All NEXA page work happens in the owner's dedicated NEXA chat (not mixed with حوّل or other projects).

## Standing rules from the owner
- Website nexa-ps.com apps order (Jan 1, 2027): صلاتي first, حوّل second; every NEW app goes right after them (3rd) and the rest move down. Apps section is a horizontal swipe carousel (one card per app: 3 screenshots on top, info below), not a long vertical list.
- NO contests. Never schedule, design or mention a contest/giveaway (no contest posts, stories, reminders, result posts, or contest plugs in captions), unless he asks again. (Nov 23, 2026)

## Owner's tasks (remind him when relevant)
- Reels that need screen recordings: write him a short script; he films.
- Reply to comments within the first hour and DMs the same day.
- Contest 1 closed Nov 12: only 2 entries, both from his own family, so no named winner was announced (would look rigged). Both get the prize privately; a no-names thank-you post went out instead. Future contests: never announce a relative as winner; wait for outside entries.
- He plans to pay for a promoted (boosted) post once he has money; suggest boosting the best post when he is ready.

## Log
- 2026-11-03: Scheduled week 1: intro (Nov 4 10:00), contest (Nov 5 18:00), AI tools carousel (Nov 7 18:00), last-chance story (Nov 8 18:00).
- 2026-11-05: Weekly review: 61 followers (0 gained/lost in 7d). Only intro post live (Nov 4): reach 7, views 17, 2 likes, 0 follows. Account reach 7d ~12. Too early to rank post types; contest goes live tonight.
  Scheduled week 2: draw-day story (Nov 9 10:00), Canva free vs Pro carousel (Nov 10 18:00), how to order in 3 steps (Nov 12 18:00), "we pay for you" (Nov 14 18:00), ask-which-subscription story (Nov 15 18:00).
  Owner to film: Gemini CV reel (Nov 11) and Claude 3-things reel (Nov 13). Winner post pending his handle on Nov 9. Week-2 designs: `design/week2.py`.
- 2026-11-08: Week 1 results: intro reach 9, contest reach 122 (4 likes, 1 comment, 2 shares), AI carousel reach 6; followers flat at 61. Diagnosis: distribution, not content. Decisions: extend contest to Nov 12; shift to animated reels (made by Claude, no filming) and easy-comment question posts. Changes: replaced the Nov 9 10:00 draw-day story with the extension story; added extension post (Nov 9 18:00) and reminder story (Nov 11 18:00); moved how-to-order post from Nov 12 to Nov 13 18:00 so Nov 12 is free for the winner post.
- 2026-11-12: Weekly review: followers 62 (+1 vs 61). Account reach Nov 6-12 ~168. Best post: contest extension (Nov 9) reach 56, 9 likes, 1 comment, 60 shares, 1 follow; contest (Nov 5) reach 123 total. Carousels flop: AI tools reach 7, Canva free vs Pro (Nov 10) reach 6. Lesson: contests/share-driven posts get 10-20x the reach of educational carousels; prefer single-image posts.
  Scheduled week 3 (designs `design/week3.py`): Canva vs Photoshop this-or-that post (Nov 16 18:00), FAQ story (Nov 17 18:00), "why cheap subscriptions die after a week" post (Nov 18 18:00), Contest 2 launch, win a month of Gemini or Claude, draw Thu Nov 26 (Nov 20 18:00, pulled forward from Nov 26 in the plan), contest 2 reminder story (Nov 21 18:00).
  Pending: contest 1 winner handle from owner (draw today) for the winner post; owner to film paid-apps reel (script sent). Contest 2 winner post due Nov 26-27.
- 2026-11-12 (night): Contest 1 had 2 entries, both his relatives. Decided: both win privately, public thank-you post with no names, scheduled Nov 13 10:00 (`posts/2026-11-13-contest1-thanks.png`, `design/thanks.html`). No winner post needed.
- 2026-11-19: Weekly review: followers 61 (-1 vs 62 on Nov 12; 0 gained, 0 lost per Metricool, ~61-62 all week). Account reach Nov 12-18 ~131. Best post: Canva vs Photoshop this-or-that (Nov 16) reach 79, views 118, 1 like, 1 share. All other feed posts reach 4-8 (thanks Nov 13, how-to-order Nov 13, we-pay-for-you Nov 14, cheap-subscription Nov 18). Lesson: numbered "pick 1/2/3" question posts are the only non-contest format getting reach; keep 1 per week plus contests.
  Scheduled week 4 (designs `design/week4.py`): ChatGPT/Gemini/Claude pick-a-number post with contest plug (Nov 23 18:00), "what should we add next month" poll story (Nov 24 18:00), contest 2 last-chance story (Nov 25 18:00), true-or-false post with answers in caption (Nov 27 18:00), month-1 thank-you + what-next question post (Nov 29 18:00). Nov 26 (draw) and Nov 28 left free for the contest 2 result.
  Pending: contest 2 draw Nov 26; owner to send entries list (only outside, non-family entries can be named as winner) so the result post can be made. Owner to film activation behind-the-scenes reel (script sent).
- 2026-11-23: Owner said: no more contest posts. Unscheduled (set to draft) the contest 2 last-chance story (Nov 25). Month-thanks post (Nov 29) swapped the "more contests" option for "paid apps" (image `posts/2026-11-29-month-thanks-v2.png` + caption). Contest 2 post (Nov 20) and reminder story (Nov 21) were already live; no contest 2 result post.
- 2026-11-23: Launch of app-development service. Scheduled: teaser story (Nov 24 10:00, `posts/2026-11-24-apps-story.png`), reel with original music (Nov 25 18:00, `posts/2026-11-25-apps-reel.mp4`, took the freed contest-story slot), post (Nov 28 18:00, `posts/2026-11-28-apps-post.png`; owner should pin it). Sources in `design/apps/`.
- 2026-12-25: Redesigned the "من نحن" highlight: 4 stories (who we are, 3 services, our apps حوّل/صلاتي/NEXA Scan on nexa-ps.com, why NEXA + contact) and an X-mark highlight cover. Files in `posts/highlight-about/`, source `design/about/gen.py`. Owner adds them to the highlight by hand.
- 2026-12-26: New caption rules adopted (search words first line, 3-5 hashtags, alt text, location). Designed "بدك اشتراك وما عندك فيزا؟" post (`posts/2026-12-26-no-visa.png`, `design/visa/post.html`), handed to owner for manual posting. Owner asked to check page fto.1999q (free ads) audience country and terms before preparing an ad.
- 2026-12-26: Logo band made smaller and fully visible in `base2.css` for all designs (owner said it was too big and cut off). No-visa post re-rendered: `posts/2026-12-26-no-visa-v2.png`.
- 2026-12-26: New profile picture options in the approved style (no black frame): `posts/profile/profile-nexa.png` (wordmark) and `posts/profile/profile-x.png` (X mark).
- 2026-12-26: Owner chose the wordmark profile picture (`posts/profile/profile-nexa.png`).
- 2026-12-26: Profile picture v2 (`posts/profile/profile-nexa-v2.png`) removes faint tagline remnants. Same approved logo look applied to the website nexa-ps.com (hero logo-wide.jpg, icons, share image) via repo nexa-sites/nexa-site.zip.
- 2026-12-26: Website nexa-ps.com apps section rebuilt: all six apps (صلاتي, حوّل, NEXA Scan, NEXA PDF Studio, أرقامي, بطاريتي) as showcase cards with real screenshots; wording made general, not Gaza-only. Site font switched to Cairo.
- 2026-12-27: Iltizamati (التزاماتي) teaser: 13s reel with original music (`posts/2026-12-28-iltizamati-teaser.mp4`) + story (`posts/2026-12-28-iltizamati-teaser-story.png`), sources `design/iltizamati/`. Demo data only, app screen blurred with a lock. Handed to owner for manual posting.
- 2026-12-27: Iltizamati teaser v2: 27s reel (`posts/2026-12-28-iltizamati-teaser-v2.mp4`, sources `design/iltizamati/reel2.html`, `music2.py`): hook, bills with live total, pain questions, blurred app with spotlight features (fixed obligations, paid/remaining, months, PIN+fingerprint lock), full logo with tagline at the end.
- 2026-12-27: Owner set his official logo (`design/logo-official.png`). Iltizamati teaser v3 (`posts/2026-12-28-iltizamati-teaser-v3.mp4`) ends with it.
- 2027-01-01: Portfolio piece "من أعمالنا": Zain Optics app (client app by NEXA, zain.nexa-ps.com). 26s reel with music (`posts/2027-01-01-zain-reel.mp4`) + story (`posts/2027-01-01-zain-story.png`), sources `design/zain/` (screens captured from repo hawwil/zain with demo catalogue). CTA: NEXA WhatsApp +970 567 191 098. Also added to nexa-ps.com apps section as client work, with short APK link nexa-ps.com/zain.
- 2027-01-01: Zain reel v2 (`posts/2027-01-01-zain-reel-v2.mp4`): opens with the real app splash + real home screen the owner sent. Owner asked for this one WITHOUT sound (one-off exception; he adds music in Instagram himself).
- 2027-01-01: Zain story v2 (`posts/2027-01-01-zain-story-v2.png`, `design/zain/story2.html`): real home screen + try-on, softer logo mask.
- 2027-01-01: Zain story v3 (`posts/2027-01-01-zain-story-v3.png`): owner's two real screens (splash + home) in the phones.
- 2027-01-01: nexa-ps.com apps section turned into a horizontal carousel with arrows and dots; Zain Optics moved to 3rd (after صلاتي, حوّل).
