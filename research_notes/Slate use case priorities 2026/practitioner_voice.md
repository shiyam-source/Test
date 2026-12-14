# Practitioner voice 2026: what SEOs, content marketers, growth marketers and agency owners say is hardest (AI search, SEO, content)

> **Read this first: how the evidence was gathered and where it falls short.** The search tool refuses reddit.com outright ("domain not accessible to our user agent"). This session's network blocks direct fetches of reddit.com, old.reddit.com and hn.algolia.com, and it also blocked fetches of the secondary sites I tried (vikomarketing.com, wunderlandmedia.com). As a result, **no Reddit, Hacker News, LinkedIn or X thread was read first-hand.** Every finding below comes from search-engine summaries of pages that report practitioner talk. These are mainly RedCurate's weekly r/SEO digests, Search Engine Roundtable's daily forum recaps, practitioner-community surveys (SEOFOMO, Search Engine Journal's State of SEO, CMI), Indie Hackers posts, and trade press that quotes Reddit threads. Quotes are short fragments that appeared in those summaries. Treat them as reported, not verified against the original thread. The frequency estimates are qualitative (how many independent sources raised a theme across ~30 searches). They are not post counts. Wherever a source is a vendor, I say so.

## Q1. In 2026, what are the most common "how do I…" and "I'm stuck on…" questions about GEO/AEO, SEO and content in practitioner communities?

### Takeaway
The questions that keep coming back are: (1) "What actually moves AI visibility? I've tried everything and can't attribute anything." (2) "Why did my traffic drop when my rankings didn't?" or "Why did traffic fall 50% with no clear cause?" (3) "Do llms.txt or schema matter?" (4) "How do I get my SaaS recommended by ChatGPT?" Underneath all four is a measurement and attribution problem rather than a tactics problem. The clearest pattern practitioners report is that third-party mentions beat on-site tweaks.

### Cited Findings
**GEO/AEO: "what is actually working?"**
- An r/SEO post titled "Six months into GEO work and I still can't figure out what's actually moving the needle" was widely shared. A secondary write-up reports 86 comments and a score of 66, and says it shows that practitioners six months into GEO "can't reliably identify what's actually moving the needle." — [Viko Marketing summary](https://vikomarketing.com/en/posts/geo-seo-was-wirklich-funktioniert-2026/) (secondary; comment counts unverified)
- In that thread, the poster tested FAQ sections, content depth, citations and reviews across several clients and got inconsistent results. Their only clear pattern was that third-party mentions outperformed on-site factors, and even that attribution stayed uncertain. — [RedCurate r/SEO digest, Mar 2026](https://redcurate.com/digest/seo-mar-2026-GThMmq)
- One commentary argues that the usual SEO method (change one thing, wait, confirm the cause) "doesn't work well for GEO right now". It notes that Search Console gives fairly precise organic data while GEO has nothing comparable. — [Viko Marketing](https://vikomarketing.com/en/posts/geo-seo-was-wirklich-funktioniert-2026/)
- The "is GEO just SEO?" debate is unresolved, even among analysts. An eMarketer analyst says both "the biggest misconception is that good GEO is good SEO" and that "GEO is 100% different from SEO" is also wrong. — [eMarketer FAQ on GEO/AEO, 2026](https://www.emarketer.com/content/faq-on-geo-aeo--where-ai-search-seo-overlap-2026)

**Technical myths: llms.txt and schema**
- Secondary write-ups describe Reddit SEO/GEO opinion on llms.txt as split into roughly four camps, from "scam" to "just SEO fundamentals". One line is quoted repeatedly: if nobody mentions you anywhere, schema and llms.txt "probably aren't your first problem." — [PowerfulCombo, "What the SEO & GEO Reddit communities really think" (2026)](https://powerfulcombo.com/blog/is-llms-txt-worth-it/); [LinkSwarm, "What Reddit says about getting cited by AI in 2026"](https://linkswarm.ai/blog/reddit-ai-visibility-2026/) (both vendor blogs summarizing Reddit)
- The data these threads cite (second-hand): Ahrefs found 97% of llms.txt files across 137,210 domains received zero requests in a month. SE Ranking found no significant correlation between llms.txt and AI citations. Ahrefs found no measurable change in AI citations across 1,885 pages after adding schema. — [Seresa](https://seresa.io/blog/ai-data-readiness/getting-cited-by-ai-what-actually-works-and-why-llms-txt-doesnt) (secondary)
- A skeptical piece notes that some agencies promise "double-digit citation rates within 60 days". It also cites SE Ranking's finding that removing llms.txt from a prediction model *improved* accuracy. — [Wunderland Media, "GEO: snake oil?"](https://wunderlandmedia.com/geo-is-the-new-snake-oil)

**SEO: traffic and volatility**
- February 2026 r/SEO: many sites reported January volatility with 50%+ traffic drops "with no clear cause". — [RedCurate r/SEO Feb 2026 digests](https://redcurate.com/digest/seo-feb-2026-yrON8g) / [second Feb digest](https://redcurate.com/digest/seo-feb-2026-ZCbt1G)
- May 2026 r/SEO: talk centred on the May core update, including one site that fell from 50k to 18k daily sessions. — [RedCurate r/SEO May 2026](https://redcurate.com/digest/seo-may-2026-BDwhf_)
- September 2026 r/SEO: Google's crackdown on programmatic and scaled low-value content, with John Mueller warning that sites can lose Google's trust. Also reported: publisher traffic declines of 30–37% as AI answers absorb clicks, and Cloudflare's default blocking of "mixed-use" crawlers from Sept 15, 2026. — [RedCurate r/SEO Sep 2026](https://redcurate.com/digest/seo-sep-2026-Dy0Hyw) / [second Sep digest](https://redcurate.com/digest/seo-sep-2026-oOPWtw)
- Another September digest reports CTR "collapse" from 0.7–1.5%, with AI Overviews cannibalizing informational traffic. — [RedCurate r/SEO Sep 2026](https://redcurate.com/digest/seo-sep-2026-_Wc5sI)
- June 2026: practitioners warned that AI-built React sites can fail to get indexed because Googlebot struggles with client-side rendering. This is a new "vibe-coded site" problem. — [RedCurate r/SEO Jun 2026](https://redcurate.com/digest/seo-jun-2026-ZBhUib)
- March 2026: a popular thread argued that backlinks are still the real ranking driver, despite the industry's focus on E-E-A-T and helpful content. — [RedCurate r/SEO Mar 2026](https://redcurate.com/digest/seo-mar-2026-HLtUCU)
- Forum chatter about Google's new AI Mode / AI Overviews click and CTR data in Search Console is split. A LinkedIn chart covering ~10 sites showed an average AI CTR of 0.15%. Other SEOs posted "My CTR from AI is 3x that of organic", and one agency said smaller clients see 2–4%. — [Search Engine Roundtable, Dec 2026](https://www.seroundtable.com/google-ai-mode-ai-overview-ctr-42658.html); [SER recap Dec 2, 2026](https://www.seroundtable.com/recap-12-02-2026-42659.html)

**Founders and SaaS: "how do I get recommended by ChatGPT?"**
- Indie Hackers founders keep asking how to get mentioned in ChatGPT and Perplexity. Reported anecdotes include chatgpt.com and claude.ai appearing as referrers after a directory listing, and a commenter recommending a Wikidata entry because "a lot of LLMs pull structured data from it." — [Indie Hackers thread](https://www.indiehackers.com/post/getting-mentioned-in-chatgpt-perplexity-and-google-sge-as-a-saas-9e3e0191a5) (the title mentions "SGE", so the thread probably dates from 2024; flag as older); [Indie Hackers guide](https://www.indiehackers.com/post/the-ultimate-guide-to-ai-search-optimization-how-to-get-your-saas-cited-by-chatgpt-claude-and-perplexity-aagaCFaK0jXf24CKmmbl)

**Survey-level confirmation**
- Search Engine Journal State of SEO 2026 (371 SEOs, 52 countries): 26.4% lack stakeholder support and 19.7% cite collaboration problems. — [SEJ State of SEO 2026 (Scribd copy)](https://www.scribd.com/document/924988324/The-state-of-SEO-2026)
- 65% of marketers named AI-driven search changes their single biggest challenge for the year (small sample, 100+ respondents). — [GoodFirms 2026](https://www.goodfirms.co/resources/seo-statistics-ai-search-rankings-zero-click-trends)
- Tool costs are also a complaint. r/SEO discussed Semrush's 43% price rise on starter packages ($139 to $199). — [RedCurate r/SEO Feb 2026](https://redcurate.com/digest/seo-feb-2026-yrON8g)

### Inferences
**Theme clusters, with estimated recurrence and who is saying it.** Recurrence is judged by how many independent sources across ~30 searches surfaced the theme, not by post counts.

| # | Theme (practitioner phrasing, paraphrased) | Recurrence | Who says it (role / company type) |
|---|---|---|---|
| 1 | "Traffic is down but rankings aren't, or it's down 50% with no cause. How do I explain this?" | **Very high**: every r/SEO digest month (Feb, May, Sep), SER, SEJ, survey data | In-house SEOs at publishers and content-led B2B; agency SEOs reporting to clients |
| 2 | "I can't tell what moves AI visibility, so I can't attribute anything" | **High**: viral r/SEO thread, analyst commentary, podcast, multiple blogs | Agency SEOs running GEO across several clients; consultants |
| 3 | "Leadership or clients want us in ChatGPT, and/or want AI content, now" | **High** (but mostly agency/vendor-framed evidence, see Q2) | Agency owners/heads, in-house marketing leads, junior SEOs under management pressure |
| 4 | "I'm doing 2 jobs with no extra support" | **High in surveys** (CMI: 91% / 76%, see Q2) | Content marketers, B2B in-house teams |
| 5 | "Are the AI visibility numbers real? Are tools worth the price?" | **Medium-high** (SparkToro study, podcast, SEJ, Semrush price thread) | Consultants, analytics-minded SEOs, budget owners |
| 6 | "AI content got us penalized / deindexed, or reads as slop" | **Medium-high** (manual-action thread, 220-site deindex study, Sep crackdown, CMW 2026) | Junior SEOs, agency heads, content leads |
| 7 | "I can't get dev time to ship fixes" | **Medium** (surveys: 59% struggle with dev capacity) | Technical SEOs, ecommerce/D2C SEO teams |
| 8 | "Do llms.txt or schema matter?" | **Medium** (recurring Reddit debate) | Technical SEOs, developers, founders |
| 9 | "Reddit marketing for AI citations: worth it, ethical, will I get banned?" | **Medium** (AdExchanger, mod bans, IH norms) | Growth marketers, SaaS and D2C founders, "Reddit marketing" agencies |
| 10 | "My automation pipeline silently broke or produced generic output" | **Low-medium** (mostly agency/vendor posts) | Growth/ops marketers, small agencies using n8n/Make |

- The highest-pain items (1–3) share one root cause: practitioners have no trusted, causal way to connect actions to AI-visibility or business outcomes. Tactic questions (schema, llms.txt, FAQ blocks) tend to collapse into "it's off-site mentions, but I can't prove it."
- Founders (r/SaaS, r/startups, Indie Hackers) ask a narrower, more practical question ("how do I get named for '[category] for [use case]'") than in-house SEOs, whose question is "how do I report this upward."

### Gaps
- **No first-hand access to Reddit, HN, LinkedIn or X.** I could not count posts, read comment threads, or sample r/bigseo, r/TechSEO, r/content_marketing, r/marketing, r/DigitalMarketing, r/agency, r/SaaS or r/startups. RedCurate digests appear to exist only for r/SEO (plus r/buildinpublic). No digests turned up for the other subreddits ([RedCurate](https://redcurate.com/)).
- RedCurate digests are machine-generated and not always reliable. One April 2026 digest claims Google "announced retirement of traditional desktop search results on April 22, 2026," which I could not verify and which looks wrong or misread ([RedCurate Apr 2026](https://redcurate.com/digest/seo-apr-2026-sve9tT)). Treat digest-level claims as leads, not facts.
- No 2026 material came back from Superpath Slack, Traffic Think Tank, Online Geniuses or MarketingProfs forums. These are gated communities and not indexed.
- No Hacker News thread on GEO or AI visibility tools surfaced in search. A GEO guide notes only that a Reddit thread plus an HN discussion "carried the skeptical view" in a July 2026 snapshot ([GEO Playbooks](https://geoplaybooks.com/geo-for/ai-startups/)), and I could not open it.

## Q2. What do practitioners say about leadership asking "why aren't we in ChatGPT?", proving value as traffic falls, explaining AI search to executives, doing more with less, getting dev resources, AI content quality, Reddit marketing and earning citations?

### Takeaway
The pressure comes from above (CEO screenshots, client demands to switch to AI writers) faster than measurement can answer it. Practitioners are moving toward conversion and visibility-share reporting plus Google's new AI reports. Meanwhile they absorb shrinking teams (91% expected to do more without support), chronic dev scarcity (59%), scaled-AI-content penalties pushed by management, and a Reddit channel that bans anything that looks like brand astroturfing.

### Cited Findings
**"Why aren't we in ChatGPT?" and executive pressure**
- An agency video titled "My Boss Is Asking: Why Aren't We Showing Up in ChatGPT?" says the presenter had heard that same opening line "in nearly every sales conversation" over recent weeks. — [YouTube](https://www.youtube.com/watch?v=47li2UgZZUY) (agency/vendor; anecdotal)
- An agency post is built around a CEO sending a screenshot of ChatGPT recommending the biggest competitor by name. Its advice: run a fixed set of prompts, logged out, every month, and report the result alongside rankings, since that is "the only number" that currently answers the question. — [Wunderland Media](https://wunderlandmedia.com/boss-screenshotted-chatgpt-recommending-competitor-now-what) (agency)
- A suggested first step is to check whether ChatGPT knows the company at all. — [Practical Ecommerce](https://www.practicalecommerce.com/does-chatgpt-know-your-company)
- The pressure also flows from clients to agencies. One r/SEO thread has an agency head dealing with a client who wants to switch from the agreed human writers to AI content. — [RedCurate r/SEO Mar 2026](https://redcurate.com/digest/seo-mar-2026-GThMmq)
- SEOFOMO's 2026 technical SEO survey notes a silver lining: stakeholder interest in AI has helped some teams win buy-in or resources. — [SEOFOMO State of Technical SEO 2026](https://hub.seofomo.co/surveys/seofomo-technical-seo-survey/)

**Proving value as traffic falls**
- Practitioner advice for leadership decks: read position, impressions and clicks page by page. Stable position with flat clicks points to AI Overviews absorbing clicks. Falling position and clicks point to quality or technical problems. — [SearchMaxxed (2026)](https://www.searchmaxxed.com/research/ai-overviews-traffic-drop)
- The reporting tools now cited are Search Console's generative AI performance report and GA4's AI Assistant channel. GA4 excludes AI Overviews, which stay in organic. — [Digital Hothouse](https://www.digitalhothouse.co.nz/blog/how-to-measure-and-prove-seo-roi/)
- Google now reports clicks and CTR for AI Mode and AI Overviews in Search Console, and SEOs immediately disagreed on what "good" looks like (0.15% vs 2–4% vs "3x organic"). — [Search Engine Roundtable](https://www.seroundtable.com/google-ai-mode-ai-overview-ctr-42658.html)
- The "fewer visits, better visits" narrative relies on anecdotes such as an r/SEO poster down 15% in traffic but up 25% in conversions, which the source itself labels anecdotal. — [Noah Digital](https://noahdigital.ca/blog/why-your-seo-traffic-is-down-but-impressions-are-up-understanding-ai-overviews) (secondary)
- Seer data circulating in forums: organic CTR falls 65% when an AI Overview is present and you are not cited, and 49% even when you are cited. — [SER recap Dec 2, 2026](https://www.seroundtable.com/recap-12-02-2026-42659.html)
- A Search with Candour episode, "Debunking AI Search Myths: Measurement, 'Direct' Traffic, and Location Signals", tackles executive-facing misreadings. It covers why AI visibility metrics are modelled estimates and why spikes in "direct" traffic are not automatically AI traffic. — [Search with Candour (Apple Podcasts)](https://podcasts.apple.com/ca/podcast/search-with-candour/id1456880812) (release date unclear: 3 or 42 days before search)

**Doing more with less**
- CMI 2026 Career & Salary Outlook: 91% of marketers are expected to do more without additional support. 76% do the work of more than one job, and nearly 60% call their workload overwhelming. Only 11% of organizations have replaced workers with AI. Instead, layoffs, attrition and slow hiring shrink teams (a "ghost workforce"). — [CMI career outlook 2026](https://contentmarketinginstitute.com/career-salary-outlook/content-marketing-salary-outlook); [CMI press release](https://contentmarketinginstitute.com/press-room/ghost-workforce-2026-marketing-careers-job-market)
- Superpath's content-marketing salary report (2025, older): 13% had been laid off (16% the year before). Superpath suspects generative AI and AI Overviews "shook companies' confidence in content as a key driver" of go-to-market. — [Superpath salary report](https://www.superpath.co/blog/content-marketing-salary-report) (2025; flag as older)

**Getting dev resources**
- 59% of technical SEOs still struggle with developer capacity. — [SEOFOMO 2026](https://hub.seofomo.co/surveys/seofomo-technical-seo-survey/)
- Ecommerce SEO teams say they have the strategy but not the engineering capacity to ship SEO and AI search work quickly enough. — [SEOFOMO Ecommerce SEO & AI Search survey 2026](https://hub.seofomo.co/surveys/ecommerce-seo-survey/)

**AI content quality**
- r/SEO thread headline: "Forced by management to publish scaled AI content -> Got a Manual Action" (a junior SEO). — RedCurate r/SEO 2026 digests ([Aug](https://redcurate.com/digest/seo-aug-2026-UNv00u), [May](https://redcurate.com/digest/seo-may-2026-yh8HSD), [Sep](https://redcurate.com/digest/seo-sep-2026-_Wc5sI); the summary did not say which of these)
- r/SEO, May 2026: research tracking 220+ sites that use AI content platforms reports "mass deindexing patterns". — [RedCurate r/SEO May 2026](https://redcurate.com/digest/seo-may-2026-yh8HSD)
- Content Marketing World 2026 takeaways: teams generate content faster than ever, but "it still takes a lot of work to make it sound like your brand", and editing and QC remain the main worries. — [Markup.ai CMW 2026 recap](https://markup.ai/blog/content-marketing-world-2026/) (vendor)
- LinkedIn reportedly added a "Seems like AI slop" reporting button on July 30, 2026. — [LoudScale](https://loudscale.com/guides/content-marketing-trends-2026/) (unverified secondary)

**Reddit marketing**
- AdExchanger (Apr 2026): brands increasingly astroturf Reddit to get picked up by AI chatbots. One subreddit banned brand activity after peptide companies flooded it, and Reddit pushed back on vendors claiming they can drive AI citations by posting there. — [AdExchanger daily roundup, Apr 6, 2026](https://www.adexchanger.com/daily-news-roundup/thursday-04062026/)
- Moderators ban accounts they perceive as brand accounts, and shadowbans are common. — [Integrated Social](https://integrated.social/blog/reddit-geo-spam-black-hat-ai-search-2026/) (vendor)
- Firms are reported to deploy AI agents that mass-publish Reddit content to win AI citations. Some subreddits (e.g., r/indieheads) responded with verification requirements and permanent bans. — [Arfadia, five astroturfing cases](https://www.arfadia.com/blog/reddit-astroturfing-cases-brands/) (agency)
- The community norm founders repeat: take part under your real name, answer honestly, and disclose that you built the product. — [Indie Hackers guide](https://www.indiehackers.com/post/the-ultimate-guide-to-ai-search-optimization-how-to-get-your-saas-cited-by-chatgpt-claude-and-perplexity-aagaCFaK0jXf24CKmmbl)

**Earning citations**
- The one consistent practitioner pattern is that third-party mentions beat on-site changes. — [RedCurate r/SEO Mar 2026](https://redcurate.com/digest/seo-mar-2026-GThMmq)
- Founder-facing guides converge on the same steps: build 10–25 buyer prompts from sales calls ("best [category] for [use case]", "[competitor] alternatives"), get listed on directories, review sites and comparison articles, keep the one-line description consistent across the web, and make sure CDN or bot protection doesn't block OpenAI's crawler. — [CiteGaps](https://citegaps.com/blog/get-saas-recommended-by-chatgpt); [WhatTheBotSaid](https://whatthebotsaid.com/guides/get-recommended-by-chatgpt) (vendors)
- One of those guides cites an Ahrefs study (Dec 2025, 750 prompts) finding "best X" listicles made up 43.8% of page types ChatGPT cited. — [CiteGaps](https://citegaps.com/blog/get-saas-recommended-by-chatgpt) / [WhatTheBotSaid](https://whatthebotsaid.com/guides/get-recommended-by-chatgpt) (second-hand; the summary did not say which guide)

**Agency economics**
- Vendor pages repeat a figure of ~38% average annual SEO agency client churn (Focus Digital 2026), with slow adaptation to AI search named as a leading driver. They also claim 27% of agencies have been asked to cut prices because of AI efficiency. I could not find the original survey for either. — [QuickSEO SMB SEO stats 2026](https://quickseo.ai/blog/smb-seo-statistics-2026-75-benchmarks-on-budgets-roi-time-to-result-churn-geo); [RankInAIOverview](https://www.rankinaioverview.com/blog/seo-agencies-losing-clients-ai-search) (unverified)

### Inferences
- Leadership pressure is mostly *triggered by a screenshot or an anecdote* (a CEO or client asks ChatGPT). Practitioners lack an equally concrete, repeatable artifact to send back. The "fixed prompt set, run monthly" practice is their improvised answer.
- The "do more with less" squeeze and the "AI content penalty" stories belong together. Management uses AI to cover headcount gaps, and practitioners (often junior) carry the risk when scaled output gets penalized or deindexed.
- Dev scarcity is a long-standing pain that AI search has *not* fixed, though AI interest occasionally unlocks budget. The gap is execution capacity, not strategy.
- On Reddit, practitioners are split. Growth teams see it as the top citation lever, while communities and moderators punish anything that smells automated. That makes "an agent that posts on Reddit for you" a high-risk proposition.

### Gaps
- I found no first-hand LinkedIn or X posts in which in-house leads describe "explaining AI search to the exec team". The evidence here is agency- and vendor-framed. The YouTube and Wunderland examples come from people selling GEO services.
- No direct practitioner quotes on getting dev resources specifically for AI search work (e.g., SSR fixes, crawler access) beyond survey percentages.
- The agency churn and pricing-pressure figures (38%, 27%) have no traceable primary source.

## Q3. What do practitioners say about AI visibility tools (trust in the numbers, price, "just a dashboard") and about AI agents/automations (n8n, Make, Claude, ChatGPT): what worked, what broke, what they gave up on?

### Takeaway
Trust in AI-visibility numbers is low and getting lower. SparkToro showed that AI answers almost never repeat the same brand list, and practitioners now call position-style "AI rank" metrics baloney. The criticism is that tools measure *visibility* without showing *recommendation* or business impact, at a time when tool prices are rising. On automation, the common story is "it works for volume, then silently breaks or produces forgettable output." The fixes that work are first-party inputs, quality gates and human publish approval.

### Cited Findings
**Trust in AI-visibility numbers**
- SparkToro and Gumshoe (Jan 2026): the chance that ChatGPT or Google AI returns the same brand list in two runs of the same prompt is under 1 in 100. Order varies even more. — [Search Engine Journal](https://www.searchenginejournal.com/ai-recommendations-change-with-nearly-every-query-sparktoro/566242/); [MediaPost](https://www.mediapost.com/publications/article/412364/ai-brand-recommendations-chaotic-inconsistent.html)
- Rand Fishkin called ranking-position claims from AI trackers "full of baloney". He urged marketers to stop paying for AI tracking products that lack stats-backed, publicly reviewable research, and suggested *share of responses mentioning the brand* as the more reliable metric. Caveats: the study was not peer-reviewed and was run with Gumshoe, which sells tracking. — [Communicate Online](https://communicateonline.me/news/ai-brand-recommendations-vary-marketers-warned-on-tracking-tools/); [Search Engine Journal](https://www.searchenginejournal.com/ai-recommendations-change-with-nearly-every-query-sparktoro/566242/)
- A vendor analysis (Jul 2026) claims one follow-up question wipes out 62% of AI brand picks, which argues for measuring "persistent" visibility. — [RanketAI](https://www.ranketai.com/en/blog/deep-dive-ai-recommendation-volatility-2026-07-08) (vendor)
- "AI visibility is not a recommendation": tracking visibility doesn't show whether AI recommends the company as a suitable choice, and there is a risk of reporting "more AI visibility" as the headline outcome. — [Search Engine Journal](https://www.searchenginejournal.com/is-geo-visibility-delivering-business-value-or-are-we-measuring-the-wrong-outcome/594064/)
- A practitioner podcast stresses that AI visibility metrics are *modelled estimates*, not exact counts. — [Search with Candour](https://podcasts.apple.com/ca/podcast/search-with-candour/id1456880812)
- SEOs see Google's own AI Mode / AI Overviews numbers in Search Console as the first "real" data, yet they still disagree on how to read them. — [Search Engine Roundtable](https://www.seroundtable.com/google-ai-mode-ai-overview-ctr-42658.html)

**Price and product scope**
- Tool costs are rising. r/SEO discussed Semrush's starter price going from $139 to $199 (+43%). — [RedCurate r/SEO Feb 2026](https://redcurate.com/digest/seo-feb-2026-yrON8g)
- Entry pricing for add-ons: Semrush's AI Visibility Toolkit costs $99/month, and Peec AI is positioned as the budget entry point. — [Semrush best AI visibility tools (vendor)](https://www.semrush.com/blog/best-ai-visibility-tools/)
- Profound is described as "almost exclusively positioned for AEO", without keyword research or rank tracking. That is a "separate dashboard" critique, made by a competitor. G2 reviewers praise its analytics, but some say setup could be easier. — [Surfer on Profound](https://surferseo.com/blog/profound) (competitor); [G2 Profound vs Writesonic](https://www.g2.com/compare/profound-vs-writesonic)

**Agents and automations: what broke**
- An agency write-up on n8n content automation found that a step can fail while the workflow keeps running and publishes bad output ("silent failures"). Its early drafts were "accurate but forgettable". What fixed it was feeding the agent first-party material (call notes, customer quotes) and scripted QC for banned words, keyword placement, length and broken links. — [88hours, "What n8n does well and where it fails"](https://88hours.io/ai-content-automation-n8n/) (agency)
- A public n8n "hourly SEO articles" template documents its own breakages. RSS links returned 404s when source URLs changed, and v2 output had "zero images/tables/graphs" and "was very boring to read". The v3 fix added agent loops and a quality threshold. — [n8n workflow 6734](https://n8n.io/workflows/6734-ai-blog-automation-publish-hourly-seo-articles-to-wordpress-and-twitter-v3/)
- A Search Engine Land walkthrough warns against positioning n8n as a replacement for large parts of an SEO's role. Its example is an AI flagging a "missing meta description" on an image URL, which cannot carry metadata. — [Search Engine Land](https://searchengineland.com/ai-agents-seo-practical-workflow-walkthrough-469607)
- Fully automated AI content carries a visible downside: deindexing (220+ site study) and manual actions in r/SEO threads. — [RedCurate r/SEO May 2026](https://redcurate.com/digest/seo-may-2026-yh8HSD)
- Agents posting to Reddit at scale lead to bans and community backlash. — [Arfadia](https://www.arfadia.com/blog/reddit-astroturfing-cases-brands/); [AdExchanger](https://www.adexchanger.com/daily-news-roundup/thursday-04062026/)

### Inferences
- "Just a dashboard" is the shared complaint: tools report a volatile visibility number with no causal link to actions and no tie to pipeline or revenue. A tool would earn trust by (a) publishing its sampling methodology and confidence intervals, (b) reporting share of responses rather than rank, (c) separating "mentioned" from "recommended", and (d) linking changes to specific actions and to GSC/GA4 outcomes.
- Price sensitivity is rising because core SEO suites are getting more expensive *and* GEO trackers are sold as separate line items, all while teams shrink (Q2).
- With automations, the trouble is reliability and taste rather than capability. Practitioners don't give up because the LLM can't write. They give up because the pipeline fails silently, the output is generic, or Google penalizes it at scale.

### Gaps
- No first-hand Reddit or HN thread was read in which a named practitioner says they *cancelled* a specific AI visibility tool, or compares tools on accuracy. G2 summaries were thin and vendor-adjacent.
- No practitioner-sourced data on Make, Zapier, or Claude/ChatGPT custom-agent setups specifically. What I found is n8n-centric and mostly from agencies or vendors.
- The G2 review roundup of AI marketing agents ([G2 Learn](https://learn.g2.com/ai-agents-for-marketing)) appeared in search, but its contents were not returned.

## Q4. What tasks do practitioners say they would happily hand to an AI coworker, and what would they never hand over?

### Takeaway
Marketers will gladly let AI *recommend* and *prepare* work. They resist letting it *act autonomously*, especially on anything that touches brand voice, strategy, money or public community participation. In SEO and content, "hand over" means monitoring, QA checks, drafting from first-party inputs and volume work. "Keep" means keyword and angle choice, final publish approval, messaging, and authentic community engagement.

### Cited Findings
- StackAdapt "AI Delegation Gap" (Aug 2026; 500 marketers plus 187 clients; advertising-focused): 90% are comfortable with AI recommending actions and 89% with AI preparing actions for approval. That falls to 78% for AI acting within human-defined rules and 50% for fully autonomous AI. — [StackAdapt report PDF](https://s3.amazonaws.com/media.mediapost.com/uploads/StackAdapt_AI-Delegation-Gap-Report_2026.pdf); [Advanced Television](https://www.advanced-television.com/2026/08/20/report-reveals-marketers-ai-trust-issues/)
- Reasons for holding back: brand risk (63%), data-quality concerns (56%), lack of transparency (36%). More than 75% want human approval for budget allocation, targeting strategy and creative messaging. — [StackAdapt report PDF](https://s3.amazonaws.com/media.mediapost.com/uploads/StackAdapt_AI-Delegation-Gap-Report_2026.pdf)
- 91% of marketers use AI, but only 50% trust it to act autonomously. — [Martechvibe](https://martechvibe.com/article/91-of-marketers-use-ai-but-only-50-trust-it-to-act-autonomously/)
- Across sectors, EY (Dec 2026, 1,754 execs, not marketing-specific): 41% delegate to agentic AI, but only 6% have the full oversight chain in place. — [Agora Intelligence summary of EY](https://agora-intelligence.com/en/blog/ey-trust-agentic-ai-survey-autonomy-control-gap/)
- How SEO and content teams split the work: "Agents handle volume. Humans own keywords, angles, and publish gates." — 2026 SEO-agent pipeline guide ([PenguInsights](https://www.penguinsights.io/blog/seo-automation-system-ai-agents) or [Refresh Agent](https://refreshagent.com/resources/how-to-use-ai-agents-marketing-agency); the summary did not say which)
- Happy to automate: rule-based QC (banned words, keyword placement, length, broken links), and drafting *when fed first-party inputs* such as call notes and customer quotes. — [88hours](https://88hours.io/ai-content-automation-n8n/)
- Not a role replacement: AI audits produce false positives (e.g., a meta-description flag on an image URL), so a human review layer stays. — [Search Engine Land](https://searchengineland.com/ai-agents-seo-practical-workflow-walkthrough-469607)
- Brand voice is the hardest thing to delegate. Teams say AI output "still takes a lot of work to make it sound like your brand", and editing/QC is the bottleneck. — [Markup.ai CMW 2026](https://markup.ai/blog/content-marketing-world-2026/)
- Community participation should stay human and disclosed (real name, say you built it). AI-agent posting on Reddit is associated with bans. — [Indie Hackers guide](https://www.indiehackers.com/post/the-ultimate-guide-to-ai-search-optimization-how-to-get-your-saas-cited-by-chatgpt-claude-and-perplexity-aagaCFaK0jXf24CKmmbl); [Arfadia](https://www.arfadia.com/blog/reddit-astroturfing-cases-brands/)
- Scaled publishing without editorial oversight is what draws penalties (Google's scaled-content crackdown, manual actions). — [RedCurate r/SEO Sep 2026](https://redcurate.com/digest/seo-sep-2026-Dy0Hyw); [RedCurate r/SEO May 2026](https://redcurate.com/digest/seo-may-2026-yh8HSD)

### Inferences
**Practitioner "wish list" for an AI coworker**, inferred from the pains in Q1–Q3 rather than from explicit "I wish a tool would…" quotes:
1. **Attribution and experiments for AI visibility.** Run controlled prompt panels, track share-of-responses with confidence intervals, and connect a specific change (a new third-party mention or a page update) to a visibility change (Q1 theme 2; Q3 trust findings).
2. **An executive-ready answer to "why aren't we in ChatGPT?"** That means a repeatable monthly prompt report, a competitor comparison, and GSC AI Mode/AIO plus GA4 AI-referral data in one narrative (Q2).
3. **Monitoring and diagnosis.** Explain traffic drops by separating AIO click loss from ranking or technical loss, page by page (Q2 SearchMaxxed method).
4. **An off-site citation gap finder.** Which directories, review sites, listicles and threads the AI engines cite for buyer prompts, and where the brand is missing (Q2 earning citations).
5. **Dev-ticket packaging.** Turn findings into ready-to-ship tickets to get around the 59% dev-capacity bottleneck (Q2).
6. **Brand-voice drafting from first-party inputs, with QC gates and human publish approval** (Q3/Q4).

**Do-not-delegate list:** autonomous publishing at scale, posting in communities under a brand or as fake users, strategic choices (keywords, angles, positioning), budget, and final brand messaging.

The design implication is a "recommend, prepare, human approves" mode. That is where comfort sits at 89–90%, versus 50% for autonomy.

### Gaps
- I found no SEO- or content-specific 2026 survey on delegation. The best data (StackAdapt) covers advertisers, so the SEO and content split above relies on practitioner and agency write-ups.
- No direct practitioner quotes of the form "I'd never let AI do X" or "I wish an agent would do Y" from Reddit, LinkedIn or X were retrievable in this session. The wish list above is an inference and should be validated with first-hand thread reading or interviews.
- Getting first-hand, countable evidence would need access to reddit.com, news.ycombinator.com/hn.algolia.com, and the secondary hosts blocked here (e.g., vikomarketing.com, wunderlandmedia.com). This session's network settings must allow them.
