---
tags: [ai-projects, x, twitter, playbook, research, aimasteryguy]
---

# X AI Account Playbook (Top Account Teardown)

Made 30 Nov 2026 after Mujy asked: study the top AI accounts on X and copy how they post and interact, to speed-run @AIMasteryGuy. We copy **formats and habits, never their content** (copied posts earn nothing under Original Content Rewards and break X rules). Plan: [[X Creator Rewards Plan]]. Log: [[X AI Account Posting Log]].

## What was studied
- Scraped with Apify (kaitoeasyapi tweet scraper, about $0.30 total) on 30 Nov 2026.
- 1,102 original posts (no reposts) from 11 AI accounts, 1 to 30 Nov 2026: kimmonismus, AndrewCurran_, testingcatalog, minchoi, AlexFinn, ai_for_success, LinusEkenstam, PromptLLM, rowancheung, Its_lakshya_ai, godofprompt. Five more on the list returned no posts (heyBarsee, emollick, mreflow, AlphaSignalAI, slow_developer), so they were not studied.
- 150 replies from 5 of them, plus 280 of the biggest AI posts on X since 16 Nov (1,500+ likes).
- "Relative likes" = a post's likes divided by that account's usual (median) likes, so big and small accounts can be compared. Limits: a few weeks of data, one month, correlation only.

## The numbers

| Account | Followers | Posts a day | Usual likes | % with image | % with video | % quote posts |
|---|---|---|---|---|---|---|
| kimmonismus | 165k | 14 | 754 | 52 | 15 | 54 |
| AndrewCurran_ | 130k | 8.9 | 617 | 84 | 0 | 53 |
| ai_for_success | 83k | 8.8 | 55 | 28 | 29 | 46 |
| testingcatalog | 86k | 6.2 | 196 | 57 | 33 | 64 |
| LinusEkenstam | 250k | 3.9 | 41 | 37 | 37 | 56 |
| minchoi | 393k | 3.1 | 108 | 21 | 52 | 51 |
| PromptLLM | 104k | 2.6 | 411 | 43 | 8 | 16 |
| AlexFinn | 486k | 1.7 | 1,134 | 21 | 17 | 25 |

Across all 1,102 posts:
- **Links in the post kill reach:** posts with an outside link got about 0.3x their account's usual likes. Almost no one puts links in the main post.
- **Hooks:** "breaking" style openers did about 2x usual likes. "This is wild / insane" openers did about 1.9x. Questions, opinions and how-tos were about normal or below.
- **Length:** under 280 characters did better (about 1.15x) than long posts (0.85x). That suits us, since we have no Premium yet.
- **Format:** about 80% of posts carry an image or video. Plain text did fine when the line was strong. Images were steady at about 1.05x.
- **Timing (UK = UTC in winter):** best slots were about 07:00 (2.1x), 04:00, 11:00 and 14:00 to 15:00. The US evening, 16:00 to 22:00, is the busiest and does slightly below normal.

## The 10 habits we copy

1. **Volume.** The fastest growers post 6 to 14 times a day. We go from 4 to **8 posts a day**.
2. **Be first.** testingcatalog and kimmonismus win by posting news within minutes, with a short label up front ("GOOGLE:", "BREAKING:", "NEW:"). We run two news sweeps a day and lead with the label.
3. **One visual on almost every post.** We use our own clean news card (make_card.py), our own screenshots of us using a tool, or our own test clips. Never someone else's video.
4. **No links in the main post.** The source goes in a reply to our own post straight after.
5. **Short.** One idea, under 280 characters, line breaks between points.
6. **A take in the last line.** The top posts all end with an opinion or joke (testingcatalog: "I wish these models were sorted by atomic weight"). That is also what makes it count as original.
7. **Quote the official announcement.** About half of the top accounts' posts are quote posts of the company's own post with a take. We do the same by putting the official x.com post link in our post (X shows it as a quote).
8. **"We tried it" posts are the big winners.** ai_for_success's best post (45x usual) was a real test with a screen recording. minchoi's (26x) was a striking AI video with a story. Mujy or Claude test new tools whenever possible.
9. **Funny AI screenshots go viral.** PromptLLM and Its_lakshya_ai got millions of views from a screenshot of an AI's surprising or funny answer plus one line. We do one a day using real chats with Claude, Gemini or ChatGPT, never faked.
10. **Weekly mega-roundup.** rowancheung's "everything that happened in AI in 48 hours" numbered thread did 8.7x usual. We do one on Fridays.

## How they interact (replies)
- **They reply a lot under their own posts:** extra context, the source link, follow-ups and updates as the story develops.
- **They answer their own commenters with short, warm one-liners** ("yes bro", "true, but..."). This keeps threads busy, which pushes the post further.
- **They jump in early on big names' posts with a quick, witty line.** A one-line joke reply to Anthropic's CEO got 212 likes for ai_for_success. Being early and funny beats being long.
- **They reply to each other** (kimmonismus and LinusEkenstam), so mid-sized AI accounts are a friendly circle to join.
- For us (sent by hand by Mujy, never automated): reply within the first 10 to 20 minutes of a big account's post, one sharp line, add a fact or a joke, and no links.

## What we do NOT copy
- **"Bookmark this", "like and repost" lines.** X's rewards rules ban asking for engagement.
- **Unverified rumours as fact.** The biggest posts this month were rumours, and that's risky. If we post a rumour, we name who said it, say clearly it's not confirmed, and keep it rare.
- **Reposting other people's videos or images, or rewording their posts.** It earns nothing and gets accounts removed from the program.
- **Hype words in every post.** "Wild" works sometimes, but used every time it reads like AI slop. Mujy's style rule (no corporate or AI-sounding wording) still applies.

## Update 30 Nov 2026: 30 posts a day (Mujy's decision)
- The posting task now runs 6 times a day (06:00, 09:00, 12:00, 15:00, 18:00, 21:00) and schedules 5 posts each run, about 35 minutes apart, from about 06:30 to 23:50.
- Daily mix: 12 news with a take, 5 quote posts, 4 tool tips, 3 real funny or surprising AI answers, 4 opinions, plus "we tried it" posts whenever there's a real test.
- Quality guard: when there isn't enough real material, post fewer rather than pad. No near-duplicates, since X treats them as spam.
- That's double the busiest account studied (kimmonismus, about 14 a day). Watch the nightly numbers: if views per post fall hard or followers drop, scale back.
- The "Daily shape" below is the old 8-a-day version, kept for reference.

## Daily shape (from 1 Dec 2026, replaced by 30 a day above)
- Morning sweep, about 06:30: posts at 07:00, 08:30, 11:00 and 14:00
- Afternoon sweep, about 14:30: posts at 15:30, 17:30, 19:30 and 21:00
- Mix per day: 3 news with a take (with card), 1 quote post of an official announcement, 1 tool tip or tool stack, 1 funny or surprising AI screenshot (real), 1 opinion, 1 "we tried it" when there's a real test (otherwise another news post). Friday: the roundup thread replaces one slot.
- Each news post gets a self-reply with the source link.
- Nightly: Mujy sends 15 to 20 replies from the check-in list, and answers comments on our posts.

## Daily lessons (auto-updated 2027-01-01)
Note 1 Jan: X account still locked (since 29 Dec), 0 posts, 0 replies, no own data; lessons only extended with the 1 Jan thread scan (150 rows). Earlier note 31 Dec: locked, no own data. Post lessons unchanged from 28 Dec. One reply item added from the 31 Dec scan of 3 threads (147 rows).
Our account: 28 Dec, 7 main posts, 0 likes on all 4 readable, no views returned, followers 5 (flat), only 2 hand-sent replies found (0 likes). Numbers are tiny, so post lessons are weak. Reply evidence is the 28 Dec scan of 5 threads (150 rows) plus earlier scans.

### Posts: do more / do less
- Do more: one-line AI-video how-to with a real clip at 12:00 and 18:00; the only like on 27 Dec (18:01) and best views earlier (24, 52). 28 Dec 18:01 got 0, so treat as unproven.
- Do more: plain "Honestly, ..." opinion with one concrete action; the only other likes so far (25 Dec).
- Do more: vary openers (question, number, how-to, worry); "NAME: fact. My take:" got 0 likes in 30+ posts.
- Do more: voice what the crowd already feels (fatigue, limits, refusals, who is shouting at chatbots).
- Do less: "Hot take:" openers, max 1 a day; 26 Dec uses got 0 likes.
- Do less: long posts (500+ characters) above 1 a day; 27 Dec 14:32 and 19:30 got 2 and 1 views.
- Do less: news posts above 3 a day and two posts on one theme in a day.
- Do less: "comment it" or question closers on carousel replies ("which cut will you try first? comment it", 28 Dec 14:01); engagement bait and 0 replies.

### Replies: do more / do less
- Do more: 5 to 15 words, one joke or one firm side, starting with a concrete noun or number ("Spent $2k on AI slop LMAO", 1,413 likes, 614 followers, 8 min in).
- Do more: dry joke about the product or story ("rip 40gb of xcode storage", 370 likes; "i stay polite just in case", 9 likes); sarcastic reading of the news ("Not bro spending 2K...", 765 likes).
- Do more: be inside 15 minutes of a 1,000+ like post; 6 of the top 10 on 28 Dec landed in that window.
- Do more: a firm 20 to 50 word stance only when you hold a clear side (2,090 likes for a blunt challenge, 184 for a copyright explanation); never invent experience.
- Do more: send the drafted text or tick what was sent; 0 of 68 drafts matched 28 Dec, and the 2 sent replies were not on any list.
- Do less: balanced "X, but Y" analysis of 25 to 45 words, "I'd love to see...", "Exactly.", "The real test is..."; 0 likes on every sent reply since 24 Dec.
- Do more: on a 20k-like post, the top replies were 8 and 17 words, posted 8 to 9 min in, from accounts of 1.7k and 3.3k followers (72 and 57 likes); 26 to 34 word replies got 4 to 5 likes (31 Dec).
- Do more: 3 to 12 word agreement or one dry line in the first 1 to 3 minutes of a big post ("was literally just thinking this", 49 likes; a 65-follower account got 37 likes at 2 min, 1 Jan).
- Do less: "Everyone I know..." or any claimed experience in drafts; questions (1 to 14 likes), links, bursts of 10 replies in 20 minutes, insults at people.
