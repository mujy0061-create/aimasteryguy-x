---
tags: [ai-projects, income, x, twitter, plan, automation]
---

# X Creator Rewards Plan

Started 30 Nov 2026. Mujy's goal: post and interact on X (Twitter), get into X's creator payouts to make money, and automate as much as possible with Claude. Research done the same day from X's own Help Center pages (read in the browser) plus third-party guides (marked as such). Related: [[AI Income Ideas Viability Report]], [[leospierz Content Engine]], [[My Skool Community Plan]], [[AVB Social Growth Playbook]].

## 1. The big change: Creator Revenue Sharing is gone

- X's help page says Creator Revenue Sharing **ended on 7 Sep 2026**. New sign-ups closed 7 Aug 2026.
- The replacement is the **Original Content Rewards Program**. You apply in Creator Studio, then X reviews you. Meeting the numbers does not guarantee a place.
- Most blog guides online still show the old rules (5M impressions). Ignore them.

## 2. Original Content Rewards: the rules (from help.x.com, read 30 Nov 2026)

To apply you need all of these:
- Based in a supported country. **United Kingdom is supported.**
- 18 or over
- Account in good standing, Personal or Business account
- Active X Premium, Premium+ or Premium Business (or a Plus, Premium, Super or Ultra plan on The X Subscription). Check the current UK price in the app before paying.
- **500,000 Home Timeline impressions from verified users in the last 90 days.** Impressions on replies do not count.
- **500 verified followers**
- Actively posting original content

How you get paid:
- Paid on "qualified impressions": unique views from Premium users on the Home Timeline, with at least half the post on screen
- Paid every two weeks. Stripe payout account plus Stripe ID check.
- X does not publish a rate. One creator reported about $1.23 per 1,000 verified impressions (third-party, single data point, not confirmed).
- If rejected: one appeal, then you can reapply after 42 days.

What does **not** count as original (no payout for it):
- Copied content, including clips downloaded from X or other platforms and reuploaded
- Minimally changed content (a word or two changed, a filter, speed change, a text overlay)
- Aggregated content (compilations without your own take)
- Reposting other people's content from other platforms
- Commentary, analysis and your own take on news **does** count

You get removed if you:
- Use bots or tools to fake likes, follows, views, comments or shares
- Keep asking people to like, reply, follow, bookmark or repost ("engagement bait")
- Tamper with the payout system or algorithm

## 3. What we can and cannot automate (X Automation Rules, updated Apr 2026)

Allowed:
- Scheduling and posting our own posts and threads through the official API or an API tool (Blotato supports X)
- Auto-replying only to people who opted in (they mentioned us or took an action on a post that said it would trigger a reply), one reply per interaction, with an easy opt-out
- Auto DMs only to people who messaged us first

Not allowed (risk of suspension or losing payouts):
- Scripting the X website (browser bots). X says this can mean a **permanent ban**. So Claude must not drive X in a browser to post, reply, like or follow.
- Automated replies to strangers based on keywords
- **AI reply bots without prior written approval from X**
- Automated likes, follows or hide replies
- Automatically posting about trending topics
- Duplicate or near-duplicate posts, or several accounts doing the same thing

Third-party reports (not checked on X's site): since Feb 2026 the API blocks replies on self-serve tiers unless the other person mentioned or quoted us first, and the API is now pay-per-use (roughly $0.015 per post created).

**So "fully automated" is not possible without breaking X's rules.** Replies are where most growth on X comes from, and they have to be typed and sent by a person. The safe setup: Claude does about 80% of the work (research, writing, scheduling, reply drafts, analytics) and Mujy spends 20 to 30 minutes a day sending replies and approving posts.

## 4. Niche (Decided by Mujy, 30 Nov 2026)

**A new account posting AI news, AI updates and AI tools: everything AI, to build a large, growing audience.**

Why it can work:
- AI and tech audiences on X are heavy Premium users, and those are the only views that pay
- There's always something new to post about, every day
- It feeds [[My Skool Community Plan]] and Send Lokation's AI work later

The risk, and how we handle it:
- Plain news posts ("X released Y, link") count as **aggregated content**, which earns nothing, and the niche is crowded with accounts doing exactly that.
- So every post must add our own take: what it means, who it's for, is it worth using, and a test where possible. X says commentary and analysis on news **counts as original**.
- Our edge: we actually use the tools (Seedance, Higgsfield, ElevenLabs, Claude, Remotion). "We tested it, here's the result" beats "here's the news".
- No reposting other people's demo videos. Make our own clip or screenshot, or quote-post the original with our take.

## 5. Content pillars and weekly mix

Pillars:
1. **Breaking AI news with a take:** the update, then 2 to 4 lines on why it matters. Speed matters, so post within hours.
2. **Tested it:** we try a new tool or model and post our own result (clip, screenshot, before/after) and an honest verdict.
3. **Tool lists and how-tos:** "5 AI tools for X", prompts, step-by-step workflows. These get bookmarked and shared.
4. **Weekly roundup:** a Friday thread or Article, "This week in AI", with our ranking of what actually matters.
5. **Opinions:** short, clear takes on where AI is heading. These start conversations in the replies.

Per week:
- 2 to 4 posts a day (mostly pillars 1 and 5)
- 3 "tested it" posts with our own visuals
- 1 to 2 tool-list or how-to threads
- 1 Friday roundup thread or Article
- Daily: 20 to 30 thoughtful replies on big AI accounts' posts (sent by Mujy by hand). Replies don't count toward the 500k, but that's how new followers find us early.
- No "like and repost if..." lines. It breaks the program rules.

Example post shapes (no em dashes, plain words):
- "[Tool] just dropped [feature]. We tried it for 20 mins. Good: ... Bad: ... Worth it if you ..."
- "Everyone's talking about [news]. What it actually means for normal users: ..."
- "5 free AI tools that replaced paid apps for us this month: ..."

## 6. The automation system (what Claude runs)

1. **News sweep (scheduled task, twice a day):** Claude checks AI news sources (company blogs and changelogs from OpenAI, Anthropic, Google, Meta, xAI, ByteDance and others, Hugging Face, Product Hunt, Reddit AI subs, top AI accounts on X) and writes a short ranked brief to the vault: what's new, why it matters, how fresh it is. Every claim links to its source so we never post something false.
2. **Drafts:** Claude writes the day's posts in the account's voice with a real take on each item, plus a weekly roundup thread on Fridays. Saved as a draft list.
2b. **Tested it:** for big tool releases, Claude suggests a quick test Mujy can run (or runs it itself where we have the tool, e.g. Seedance, ElevenLabs, Claude) and drafts the result post.
3. **Approve and schedule:** Mujy approves or edits, then Claude schedules them through Blotato (X account needs connecting first). Each post is approved by a person, which also keeps us clear of the trending-topics rule.
4. **Reply list:** Claude gives a list of 20 to 30 fresh posts from target accounts with a suggested angle for each. Mujy writes and sends the replies himself in the X app.
5. **Weekly review:** Claude pulls post analytics (Blotato or screenshots), logs them in a posting log, and says what to do more of, as in [[leospierz Learning Log]].
6. **Progress tracker:** verified followers and the 90-day verified impressions number from Creator Studio, checked weekly. Apply the day both targets are met.

### Set up 30 Nov 2026 (Mujy: "auto approve for now, I'll check in every night")
- Scheduled task **X AI news: daily posts (auto)**, about 07:35 daily: news sweep, 4 posts written and auto-scheduled on X through Blotato for 08:30, 12:30, 17:30 and 20:30 UK. Friday includes a "This week in AI" thread. Until X is connected to Blotato it only saves drafts to [[X AI Account Posting Log]].
- Scheduled task **X AI news: nightly check-in and reply list**, about 21:15 daily: status and numbers for the day's posts, plus 15 to 20 ready-to-send replies in `X Nightly Check-ins/`. Weekly review on Sundays.
- Auto-sending replies was **not** set up. X bans automated replies to strangers and AI reply bots without X's written approval (permanent ban risk and loss of payouts). Mujy sends the replies himself from the nightly list. Option for later: apply to X through the developer portal for AI reply bot approval.
- Both tasks run in Auto mode and only while the Claude app is open. If the app is closed, they run the next time it opens.

## 7. Timeline

- **Week 1:** pick handle (new account or Mujy's own), buy Premium, set bio and pinned post, connect X to Blotato, build the draft and reply workflow.
- **Weeks 2 to 8:** post daily, reply daily, one thread a week. Target 500 verified followers.
- **Weeks 8 to 13:** push for 500k verified impressions in a rolling 90 days. Apply in Creator Studio as soon as eligible.
- **After approval:** keep posting. Payouts every two weeks.

Realistic note: 500k verified impressions in 90 days is hard for a new account. Most of the value early on will be audience for the Skool and Send Lokation, not the payout itself.

## 8. Decisions needed from Mujy

- Decided 30 Nov 2026: new account, AI news, updates and tools
- Handle and name for the account
- Faceless brand, or Mujy's face on some posts?
- OK to pay for X Premium (price in app)?
- Connect X to Blotato (Mujy does the login himself)

## Sources

- X Help Center, Creator Revenue Sharing: https://help.x.com/en/using-x/creator-revenue-sharing
- X Help Center, Original Content Rewards: https://help.x.com/en/using-x/original-content-rewards
- X Help Center, Automation rules: https://help.x.com/en/rules-and-policies/x-automation
- Third-party: https://www.sirency.com/blog/x-original-content-rewards , https://fireply.ai/blog/x-api-reply-restriction-2026 , https://opentweet.io/blog/twitter-automation-rules-2026
