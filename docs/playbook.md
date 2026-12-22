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

## Daily lessons (auto-updated 2026-12-22)
Our account: 22 Dec, 9 posts, 13 views so far, 0 likes, followers 2, no reply of ours found (0 of 66 drafts ticked). Reply evidence is the 22 Dec scan of 5 big threads (200 rows) plus earlier scans. All our numbers are single digits, so treat post lessons as weak.

### Posts: do more / do less
- Do more: short "how to ... in an AI video, one line does it" posts; 6 and 3 views on 22 Dec vs 1 to 2 for news posts (tiny numbers).
- Do more: one long Premium post a day at most; the long 21 Dec constitution post reached 7 views, the best of that day, so long is not hurting.
- Do more: vary openers (question, number, how-to, worry); news posts that all start "NAME: fact. My take:" got 0 likes in 18 posts.
- Do more: voice what the crowd already feels (fatigue, limits, refusals); top replies on 18 to 22 Dec were shared feelings.
- Do less: more than 4 news posts a day; the 3 news posts on 22 Dec averaged 1.3 views.
- Do less: more than 2 "Hot take:" or "Unpopular opinion:" posts a day (13 Dec posting log).
- Do less: two posts on the same theme within a day (OpenAI was 4 of 6 posts on 21 Dec).
- Do less: padding; the account averages about 2 views a post, so fewer, sharper posts beat volume.

### Replies: do more / do less
- Do more: 6 to 18 words; median 14 words in the top 10 text replies on 22 Dec, and 8 of 10 were 26 words or fewer.
- Do more: be early; 5 of the top 10 landed within 5 minutes, 8 of 10 within 24. List only posts 10 minutes old or less (only 3 of 66 drafts on 22 Dec met that).
- Do more: a cheeky guess at the motive ("insiders went long before anthropic published this?", 272 likes, 3 min).
- Do more: a one-line joke from the post's own subject ("psychic: i see a very large AI bill in your future", 104 likes, from a 23-follower account).
- Do more: say what everyone half-feels ("Delete this. AI may use this tweet for training data", 137 likes, 2 min).
- Do less: explaining or "the useful test is..." replies of 20 to 30 words; none of the top 10 were explainers.
- Do less: invented personal details (18 Dec draft); breaks the no-invented-experiences rule.
- Do less: links, bare praise, "welcome to the future" lines, and lists of posts over 30 minutes old (median 66 minutes on 22 Dec).
