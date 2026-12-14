# Hardest unsolved problems in AI search visibility (GEO / AEO / LLM visibility), 2026: B2B tech and high-growth D2C

Method note for the report writer. Research date: 14 Dec 2026. All findings come from web-search result summaries. Full-page fetches were blocked in this session's network for searchengineland.com, corporateink.com, webtrafficnews.com, company.g2.com and businesswire.com, so I could not open primary pages to check exact wording. Where a figure reached me only through an aggregator or secondary blog, the line says so. **Vendor-funded = (V)**: the publisher sells GEO/SEO tools, AI-visibility services, review-site placement, or analytics. Most 2026 GEO data is (V). Dates are 2026 unless flagged.

---

## 1. What do teams say is hardest about AI search in 2026? (Ranked jobs-to-be-done: hard vs commoditized)

### Takeaway
Measuring AI visibility is now cheap and nearly solved. The hard, unsolved jobs come after measurement: (a) proving pipeline or revenue impact when AI referrals are only about 0.5–1% of traffic, (b) actually moving visibility, which mostly depends on off-site consensus (Reddit, YouTube, reviews, publications) that marketing can't produce on demand, (c) trusting the numbers at all, because answers churn 70–90%, engines disagree, and API data differs from what the app shows, and (d) fixing what LLMs say about the brand (accuracy, positioning, "cited but not recommended"). Survey respondents also name skills gaps and cross-team coordination as top blockers.

### Cited Findings
**What practitioners say is hardest (surveys)**
- 65% of marketers name AI-driven search changes as their single biggest challenge this year. 43% are actively implementing GEO strategies, but only 14% use AI citation tracking. Survey of 100+ practitioners. (V: GoodFirms is a B2B vendor-listing platform) — [GoodFirms](https://www.goodfirms.co/resources/seo-statistics-ai-search-rankings-zero-click-trends)
- Survey of 150 B2B tech marketers: the top obstacle to improving AI visibility is limited internal GEO knowledge/expertise (51%), followed by lack of coordination across content, PR and web teams (39%). (V: Corporate Ink is a B2B tech PR agency; primary page could not be fetched) — [Corporate Ink 2026 GEO report](https://corporateink.com/generative-engine-optimization-geo-supply-chain-2026-release/)
- Fractl survey: keeping pace with how fast the landscape changes (28%) is the biggest operational challenge, ahead of measurement (17%) and deciding which platforms to prioritize (15%). 81% of marketers still say "SEO" rather than adopting GEO as a discipline. (V: agency; secondary coverage) — [andresseo.expert on Fractl](https://andresseo.expert/geo/81-of-marketers-still-say-seo-fractl-study-exposes-geo-adoption-gap/)
- Uberall says the challenge has "moved beyond measurement to attribution and ROI", and many teams struggle to prove the business impact of AI search to leadership. (V) — [Uberall 2026 GEO Playbook via IFP](https://www.insightsforprofessionals.com/growth-customer/digital-marketing/Articles/Uberall-2026-Local-Search-Marketing-GEO-Playbook)
- Conductor data reported by eMarketer: AI visibility is leaders' No. 1 goal, and their top challenge is creating AI-optimized content at scale. (V: Conductor) — [eMarketer](https://emarketer.com/content/marketers-invest-more-geo-ai-visibility-becomes-top-priority)
- Conductor's survey of 250+ enterprise execs/CMOs (published 13 Jan 2026): 97% say AEO/GEO already drove a "measurable, positive business impact" in 2025. 56% made significant or high AEO/GEO investment in 2025, and 94% plan to increase it in 2026. AEO/GEO ranked the #1 strategic marketing priority for 2026, ahead of paid media and traditional SEO. (V; self-reported; this sits in tension with the attribution difficulty other sources describe) — [BusinessWire/Conductor](https://www.businesswire.com/news/home/20260113439299/en/New-Conductor-Survey-of-Enterprise-CMOs-Shows-AEOGEO-Investment-Is-Accelerating-and-Late-Movers-Are-at-Risk); [Conductor report page](https://conductor.com/academy/state-of-aeo-geo-report)
- Kevin Indig's H1 2026 "State of AI and Growth" review: "the central theme is attribution… Everyone is trying to measure AI visibility, but the thing they're measuring isn't s[table]." — [Kevin Indig Substack note](https://substack.com/@kevinindig/note/c-302753921)

**Evidence that basic tracking is commoditized**
- Adobe completed its roughly $1.9B acquisition of Semrush on 28 Apr 2026. HubSpot's AEO tracker is bundled into Marketing Hub: a free grader, a paid monitor at about $50/month, and enterprise AEO features included in Marketing Hub Pro/Enterprise. Semrush's AI Visibility Toolkit is about $99/month per domain. Ahrefs Brand Radar is listed at $199/mo by one source and about $699/mo bundled by another (conflict). (secondary/V) — [rctrl State of AEO Tools 2026](https://rctrl.com/blog/state-of-aeo-tools-2026); [guptadeepak GEO tooling market 2026](https://guptadeepak.com/geo-compass/guides/geo-tooling-market-2026/)
- Sitecore bought Scrunch AI for a reported ~$225M (June 2026). Profound reportedly raised a $96M Series C at a $1B valuation (Feb 2026) and a $180M Series D at $1.8B (Sept 2026). One landscape study counts 52 vendors, another "100+ tools". Funding totals conflict across sources. (secondary/V) — [guptadeepak](https://guptadeepak.com/geo-compass/guides/geo-tooling-market-2026/); [Thrivestack: 52 vendors compared](https://www.thrivestack.ai/research/ai-visibility-tools-landscape-2026); [builtbynpcs](https://builtbynpcs.com/stories/top-10-ai-visibility-players-revenue-users-marketing-moat)
- One market analysis says legacy SEO platforms' AI features are "bundled into existing SEO contracts, so the revenue is invisible, but the user count is enormous". In other words, tracking has become a feature rather than a product. — [rctrl](https://rctrl.com/blog/state-of-aeo-tools-2026)

### Inferences
- Only 14% use citation tracking (GoodFirms), even though trackers cost $50–$200/month and come bundled in HubSpot, Semrush and Ahrefs. So the bottleneck is not access to dashboards. It is knowing what to do with them and proving they matter.
- Conductor's "97% see measurable impact" is a vendor-run, self-reported figure. It conflicts with the Indig and Uberall view that attribution is the unsolved core, so it should not be used as evidence that ROI is proven.
- The top survey blockers are skills (51%) and cross-team coordination (39%). These are organizational and execution problems that a dashboard cannot fix. That points to a "workflow/orchestration" gap rather than a "data" gap.

### Ranked list: hard vs commoditized (synthesis; ranking = pain × prevalence, my judgment from evidence in Sections 1–6)

| Rank | Job-to-be-done | Why it is HARD / where tools fail | Key evidence (see sections below) |
|---|---|---|---|
| 1 | **Prove pipeline/revenue impact of AI answers** (B2B: influenced pipeline; D2C: revenue) | AI referrals are 0.5–1% of visits. Most AI influence is zero-click or shortlist validation. GA4 referral data is distorted (homepage landings jumped to ~60%). Conversion studies conflict (0.87x–5x). | §3, §4; Indig H1-2026; Uberall; 6sense; Similarweb |
| 2 | **Move the needle: earn off-site mentions LLMs actually use** (Reddit, YouTube, G2/review sites, publications, third-party listicles) | The strongest correlates are off-site, and teams can't control them. It needs PR, community and content coordination (39% cite coordination gap). Spam tactics are being filtered. | §2; Ahrefs 75K/YouTube/Reddit; Lily Ray; G2 |
| 3 | **Trust the measurement** (volatility, engine disagreement, API vs app, personalization) | Answer lists repeat less than 1% of the time. About 79% run-to-run citation churn on ChatGPT. Only about 2.4% of cited URLs are shared by all three engines. API brand overlap with the app is 15–24%. | §5 |
| 4 | **Decide which prompts/topics matter** | No public prompt volume. Panels are chosen arbitrarily (25 to 500+ prompts). Memory and personalization make "the" answer non-existent. | §5 |
| 5 | **Get recommended, not just cited; control positioning/sentiment** | 61.7% of domain appearances are citations without a brand mention. A self-promotional listicle gets cited while a competitor is recommended 69% of the time. | §2 |
| 6 | **Fix wrong brand facts (hallucinated/outdated pricing, features)** | 64% of B2B buyers see inaccurate AI recommendations often. Errors come from third-party pages and stale caches, and there is no correction channel to the model. | §4, §6 |
| 7 | **B2B: be on the Day-1 shortlist before AI is consulted** | 92% of winners were on the day-1 shortlist. Only 26% use LLMs to find new vendors. AI validates demand more than it creates it. | §3 |
| 8 | **D2C: product/feed and agentic-commerce readiness amid shifting protocols** | ChatGPT Instant Checkout was sunset in Mar 2026. Google UCP, Shopify Agentic Storefronts and ChatGPT product-feed ads are all new. | §6 |
| 9 | **Plan paid AI search** (ChatGPT ads, AI Mode ads) **alongside organic GEO** | Formats, measurement and markets are changing month to month (ChatGPT ads Feb→May 2026; AI Mode ads in 10 countries since Oct 2026, UK pending). | §6 |
| 10 | **Build AI-optimized content at scale without generic slop** | Conductor's #1 challenge. Formatting hacks don't help, and differentiated info-gain content is slow. | §1, §2 |
| 11 | **Re-forecast organic as AIO / AI Mode absorb clicks** | Organic CTR on AIO queries is well below non-AIO queries. A field experiment found -39.8% outbound clicks. | §6 |
| — | *Commoditized / easy:* basic prompt tracking and SoV dashboards; AI-bot crawl/robots checks; llms.txt; basic schema; GA4 AI-referrer channel grouping; first-draft content generation | Cheap, bundled, many vendors. Several (llms.txt, schema-for-GEO) show no measured effect. | §1, §2 |

### Gaps
- I found no neutral, academic or independent survey that ranks GEO pain points. All practitioner surveys found are vendor or agency-run, with small or undisclosed samples (n=100–250).
- I could not open the Scrunch "2026 AI search survey" ([Scrunch](https://scrunch.com/guides/2026-ai-search-survey)). Its findings are unknown.
- I saw an Optimizely survey claim (68% of UK marketing leaders have AI visibility strategies vs 52% global) only in a search summary and could not tie it to a verifiable URL, so it is excluded.

---

## 2. What evidence exists about what actually moves AI visibility? Proven vs snake oil

### Takeaway
The best evidence is correlational. Off-site brand mentions, especially YouTube, Reddit and branded web mentions, correlate with AI visibility far more than backlinks do (about 0.66–0.74 vs about 0.22). On-page "GEO hacks" have repeatedly tested null: llms.txt, schema markup and formatting. Self-promotional listicles and Reddit seeding are being filtered or discounted. No causal study shows a reliable lever, which is why "moving the needle" stays the hardest job.

### Cited Findings
**Off-site mentions (strongest correlates)**
- Ahrefs, 75,000 brands (May 2025, background): branded web mentions correlate 0.664 with AI Overview visibility. Backlinks correlate 0.218 and referring domains 0.295. (V: Ahrefs sells Brand Radar) — [Ahrefs](https://ahrefs.com/blog/ai-brand-visibility-correlations); secondary: [geoboom: 15 studies](https://www.geoboom.io/blog/brand-mentions-vs-backlinks)
- Ahrefs follow-up (Dec 2025, background): YouTube mentions are the strongest correlate at about 0.737. Branded web mentions correlate 0.664 with ChatGPT, 0.709 with AI Mode and 0.656 with AIO. One source notes ChatGPT was the least tied to off-site mentions on 6 of 7 mention types. (V; secondary summaries) — [visible2](https://visible2.com/brand-mentions-ai-visibility/); [geoboom](https://www.geoboom.io/blog/brand-mentions-vs-backlinks)
- Ahrefs Reddit study (reported Nov 2026): across 10,000 US brands and 260M prompts, Reddit mentions tracked AI visibility in ChatGPT and Google AI answers more closely than six other mention types. (V; single secondary report; primary not fetched) — [webtrafficnews brief](https://webtrafficnews.com/briefs/ahrefs-finds-reddit-mentions-track-ai-visibility-most-closely)
- Kevin Indig cautions that the Ahrefs 75K correlation could be confounded by brand size, existing demand and category. — [Growth Memo AI search meta-analysis Q4 2026](https://www.growth-memo.com/p/ai-search-meta-analysis-q4-2026)

**Cited ≠ recommended; brand-less citations**
- Indig with Semrush: 61.7% of 3,981 recorded domain appearances were citations *without* a brand mention ("ghost citations"). (V: Semrush co-study) — [Growth Memo meta-analysis](https://www.growth-memo.com/p/ai-search-meta-analysis-q4-2026); [Reveneau summary](https://reveneau.com/ainews/kevin-indig-ai-search-meta-analysis-q4-2026-52-studies-61-7-ghost-citations)
- Lily Ray analyzed 100 B2B "best [category]" queries. When a brand ranks itself #1 in its own listicle, Google AIO still cites the listicle but recommends a *competitor* 69% of the time. A later check found AIO cite 38% fewer self-promotional "best of" listicles and leave the publishing brand out of the recommendation 83% of the time. (Dates reported inconsistently, June vs Sept 2026.) — [Lily Ray Substack](https://lilyraynyc.substack.com/p/prediction-the-next-massive-google); [SEO Handbook summary](https://seohandbook.co.uk/seo-news-updates/ai-overviews-self-serving-listicles-study/)
- Counter-evidence: a 232,000-citation study found about 1 in 10 citations come from self-promotional listicles, and that rate held steady through the supposed crackdown. (V) — [Search Layered](https://searchlayered.com/blog/self-promotional-listicles/)
- Lily Ray: "many of the most popular GEO tactics right now are old SEO spam tactics with a new label". She names self-ranking listicles, paid mentions and automated Reddit posting. — [Lily Ray Substack](https://lilyraynyc.substack.com/p/prediction-the-next-massive-google)

**Snake oil / null results**
- Schema: an Ahrefs test of 1,885 pages found adding schema made no measurable difference to citations in ChatGPT or AI Mode, and AIO citations dipped slightly. The caveat is that the pages were already heavily cited. A smaller test of 40 pages and 50 domains also found no effect for llms.txt or schema. (secondary/V) — [lpageo guide](https://lpageo.com/guides/schema-markup-llms-txt/); [getintel evidence review](https://getintel.ai/blog/ship-llms-txt-schema-fixes/)
- llms.txt: an analysis of about 300,000 domains (SE Ranking, reported by SEJ) found no change in how often domains are cited. A Trakkr analysis of 37,894 AI-cited domains found 6.8 vs 6.7 average citations for adopters vs non-adopters, which is not significant. (secondary/V) — [Tygart Media](https://tygartmedia.com/llms-txt-case-study/); [tryres.ai](https://tryres.ai/resources/an-llms-txt-file-will-not-earn-you-ai-citations)
- A 252,000-trial study found formatting has negligible impact on LLM citation preference. Topic match, recency and position dominate. — [arXiv 2605.25517 "What Gets Cited: Competitive GEO"](https://arxiv.org/pdf/2605.25517)
- An observational study of about 2M citations across 10K pages says GEO prescriptions are "largely pattern-matched from SEO playbooks", with evidence from small case studies lacking confound control. — [arXiv 2609.35077](https://arxiv.org/pdf/2609.35077)
- SparkToro and Gumshoe: any tool that reports a "ranking position in AI" is "full of baloney". Brand *frequency* across many runs is more stable than rank. (Co-run with Gumshoe.ai, which sells AI tracking, disclosed) — [SEJ on SparkToro](https://www.searchenginejournal.com/ai-recommendations-change-nearly-every-query-sparktoro/566242); [Search Engine Land](https://searchengineland.com/ai-recommendation-lists-rarely-repeat-study-468076)

**Platform/model shifts that override tactics**
- Reddit citations in ChatGPT fell about 86% between early July and mid-August 2026, while AIO Reddit citations fell only about 11%. (V; single case) — [GeoAura](https://geoaura.world/blog/ai-citation-volatility-2026)
- Indig, May 2026 test on GPT 5.2: turning on high reasoning raised the citation rate from 50% to 68%, and fan-out queries rose 4.6x. — [Growth Memo "Reasoning lift"](https://www.growth-memo.com/p/reasoning-lift-what-happens-to-ai)

**Case evidence that AI visibility can drive signups (B2B)**
- Vercel's CEO publicly shared that ChatGPT went from under 1% to 4.8% of new signups over six months, then about 10%. ChatGPT is about 79.5% of Vercel's AI referral traffic. The figure dates from late 2025, and the definitions are unclear (an earlier post said "5% of highest-intent signups"). (secondary) — [Builtwell Digital](https://builtwelldigital.com/blog/how-vercel-responded-when-10-percent-signups-came-from-chatgpt/); [X post](https://x.com/aish_caliperce/status/1905264835627229367)

### Inferences
- **Proven-ish (correlational):** broad off-site brand presence (YouTube, Reddit, branded web mentions, review sites), topical relevance, and recency/freshness.
- **Unproven or snake oil:** llms.txt as a citation lever, schema-as-GEO, formatting hacks, "AI rank position" metrics, self-ranked listicles (declining), and automated Reddit seeding (filtered; high reputational risk).
- These levers are mostly outside the marketing team's direct control and slow, often needing PR, community, partner, YouTube and reviews programs. Platform changes (the Reddit drop, reasoning modes) can also wipe out gains, so "moving the needle" is hard *structurally*, not just from a lack of tooling.
- No 2026 study I found isolates a causal lift from a specific intervention with controls. That is a gap a product could fill with experiment design and holdout testing for GEO.

### Gaps
- I found no controlled or causal experiment showing that a given off-site campaign (e.g., Reddit AMA, YouTube review push, G2 review drive) raised AI share of voice. All evidence is correlational or anecdotal.
- I could not verify the reported "1.93% Reddit citation rate in ChatGPT retrieval" figure against a clear source, so it is excluded.
- I found no reliable data on how much digital PR or earned media lifts AI visibility per dollar.

---

## 3. How large is AI search referral traffic, how does it convert vs organic, and how do B2B buyers use AI in software research?

### Takeaway
AI referral traffic is still small: about 0.5% of visits in the Oct 2026 Growth Memo / Similarweb data, about 1% in the Conductor and Similarweb panels, vs about 25% from organic. It grows fast in retail (Adobe: AI traffic to US retail up about 127–130% YoY this holiday season; AI visits generate 43% more revenue per visit). Conversion premiums vary from about 0.87x to 5x+ depending on method. Within-site controlled studies show a small or no premium. In B2B, AI influence is large but mostly upstream and invisible: about half of software buyers start in chatbots (G2), yet 6sense finds LLMs mostly *validate* a day-1 shortlist (92% of winners were on it). LLM use even dipped in 2026 (94%→81%).

### Cited Findings
**Traffic size**
- Growth Memo, 26 Oct 2026: AI referrals are 0.5% of visits across 10,000 US and 10,000 French domains (Similarweb estimates). — [webtrafficnews brief of Growth Memo](https://webtrafficnews.com/briefs/growth-memo-data-puts-ai-referral-traffic-at-0-5-of-total-visits)
- Similarweb panel, June 2026: AI referrals are about 1.08% of average website traffic vs about 25% from traditional organic search. ChatGPT sent 80%+ of AI referrals to the top 1,000 global domains. Total AI referral traffic was about 770.7M visits/month worldwide. (secondary summaries of Similarweb) — [Similarweb AI search stats](https://aisearch.similarweb.com/blog/gen-ai-stats/); [Digital Applied](https://www.digitalapplied.com/blog/ai-referral-traffic-share-2026-gemini-chatgpt-geo-analysis)
- Conductor Benchmarks (Nov 2025, background): AI referrals are about 1% of traffic across 3.3B sessions and 13,000+ enterprise domains. (V) — [Conductor Benchmarks](https://www.conductor.com/academy/aeo-geo-benchmarks-report/?hl=de-DE)
- ChatGPT's share of visits to genAI sites fell to about 53% in May 2026 from about 76% in June 2025. Gemini was about 27–28%. (secondary of Similarweb) — [Digital Applied](https://www.digitalapplied.com/blog/ai-referral-traffic-share-2026-gemini-chatgpt-geo-analysis)
- After a 7 May 2026 ChatGPT search update, the share of ChatGPT referrals landing on homepages rose from about 25% to nearly 60% within three weeks (Similarweb 2026 Generative AI Landscape). — [Salience on Similarweb 2026](https://salience.co.uk/insight/similarweb-2026-generative-ai-landscape)
- Adobe 2026 holiday season: AI-driven traffic to US retail is forecast at +130% YoY (vs +693.4% in 2025). Thanksgiving Day was +163% YoY. The season to date was +127% YoY, with Cyber 5 expected at +110%. AI-referred visitors generate 43% more revenue per visit and add to cart 32% more often than non-AI traffic. US online spend was $82.5B from 1–22 Nov (+9.1%). (Adobe sells analytics; a Time article's "393%" figure conflicts and is unverified) — [Adobe holiday report](https://business.adobe.com/resources/holiday-shopping-report.html); [Digital Commerce 360](https://www.digitalcommerce360.com/2026/11/25/adobe-online-holiday-spending-data/amp/); conflicting: [Time](https://time.com/article/2026/12/14/ai-shopping-holidays-2026)

**Conversion vs organic (conflicting)**
- Siege Media 2026 GA4 study of 78 sites: median AI-to-organic conversion ratio is about 1.26x, and AI matches or beats organic on 72% of sites. (V: agency; secondary) — [EGGKNITE benchmarks](https://www.eggknite.com/blog/ai-referral-traffic-benchmarks-2026)
- Seer Interactive single-site case: ChatGPT converts at 15.9% vs 1.76% for Google organic, Perplexity 10.5%, Claude 5.0%, Gemini 3.0%. (V; n=1 site; secondary) — [CiteProof](https://citeproof.co/blog/llm-traffic-conversion-rate)
- Semrush: AI search visitors are 4.4x more valuable than organic (2025, for certain topics). (V) — [Marshal summary](https://www.runmarshal.com/field-notes/ai-search-traffic-is-4x-more-valuable-than-organic)
- Kaiser & Schulze (peer-reviewed / working paper, 973 sites, within-site controls): ChatGPT traffic converted above paid social but below every other traditional channel. Organic outperformed ChatGPT by about 13% for transactional purchases. (secondary) — [CiteProof](https://citeproof.co/blog/llm-traffic-conversion-rate)
- A roundup reports no statistically significant difference: LLM traffic converts at 4.87% vs organic at 4.60%. (secondary) — [CiteProof](https://citeproof.co/blog/llm-traffic-conversion-rate)

**B2B software buyer behavior (G2 and 6sense conflict)**
- G2 "Answer Economy" (Apr 2026, 1,000+ software buyers): 51% now start software research in an AI chatbot more often than Google (up from 29% a year earlier). AI chatbots are the #1 shortlist influence at 54%. 69% chose a different vendor than planned because of chatbot guidance. 64% encounter inaccurate AI recommendations often or very often. ChatGPT is the most used (about 62–63%), with Gemini at 14%. (V: G2 sells review-site visibility) — [G2 Answer Economy PDF](https://images.g2crowd.com/uploads/attachment/file/1776215/Answer-Economy-Report---Q1FY27.pdf); [Demand Gen Report](https://demandgenreport.com/industry-news/news-brief/half-of-b2b-software-buyers-now-start-their-research-with-ai-chatbots-g2/52737); [G2 news](https://company.g2.com/news/g2-research-the-answer-economy)
- G2 2026 Buyer Behavior Report (July 2026): review sites (38%) overtook AI chatbots (37%) as the top shortlist influence. This conflicts with G2's own April figure. (V) — [G2 news](https://company.g2.com/news/buyer-behavior-2026)
- 6sense 2026 B2B Buyer Experience Report (released 3 Nov 2026, 4,607 buying journeys): 81% used LLMs during evaluation, down from 94% in 2025. Only 26% used LLMs to find *new* vendors. The winner was on the day-1 shortlist 92% of the time (91.7%), and the pre-contact favorite won 82% of the time. 51.8% report high trust in LLMs, but only 25.2% say LLMs significantly influenced their view of vendors. In Europe, LLM use fell from 89% to 71%. (V: 6sense sells intent data) — [6sense 9 findings](https://6sense.com/blog/9-findings-2026-b2b-buyer-experience-report); [SaaStr](https://www.saastr.com/5-interesting-learnings-from-6senses-2026-b2b-buyer-experience-report-92-of-winners-were-on-the-day-1-shortlist-82-of-buyers-picked-their-pre-contact-favorite-and-llm-use-fell-to-81/); [6sense EU edition](https://6sense.com/science-of-b2b/2026-b2b-buyer-experience-report-european-edition)
- Forrester: 94% of business buyers report using AI during their buying process (about 18,000 global buyers; not software-specific). Seen only via aggregators. — [MarketSplash aggregator](https://marketsplash.com/b2b-buyer-ai-research-statistics/)

### Inferences
- AI search is a **small-traffic, high-influence** channel. Referral analytics systematically understate it, which is why attribution ranks #1 on the hard list.
- The conversion premium is **method-dependent**. Vendor single-site cases show 5–9x, cross-site medians about 1.26x, and within-site controlled studies show parity or a deficit. Any "AI traffic converts 4x" claim should be treated as unproven for planning.
- For B2B, G2 and 6sense together imply AI is a **validation and shortlist-shaping layer**: half start there, but 92% of winners were already on the day-1 shortlist. The job is less "rank in ChatGPT" and more "make sure ChatGPT confirms and doesn't contradict the shortlist position you earned elsewhere". G2's framing (review sites and AI chatbots co-dominant) is vendor-interested.
- The homepage-landing shift (25%→60%) makes landing-page-level attribution of AI traffic much harder after May 2026.

### Gaps
- I found no independent B2B SaaS benchmark on AI-sourced pipeline or opportunity share (as opposed to sessions). The Vercel figures are anecdotal and from late 2025.
- I could not verify the Seer 15.9% sample details or the Kaiser & Schulze paper's primary URL.
- No Gartner 2026 figure on genAI in B2B buying was surfaced.

---

## 4. Where do teams get stuck after the dashboard shows a gap? (measurement → execution)

### Takeaway
Teams stall at four points: (1) **diagnosis**, meaning *why* a competitor is recommended and which sources drive it, made harder by engines disagreeing and citations not naming brands; (2) **ownership**, because the fixes sit in PR, community, product marketing, partnerships and web, not SEO (39% cite coordination gaps, 51% skills gaps); (3) **actionability of off-site levers**, since third-party sites, reviews, Reddit, YouTube and affiliates can't be edited directly; and (4) **proof**, because volatility and missing attribution make it impossible to show the action worked, so budgets are hard to defend.

### Cited Findings
- Top obstacles: limited internal GEO expertise (51%) and lack of coordination across content, PR and web teams (39%). (V) — [Corporate Ink](https://corporateink.com/generative-engine-optimization-geo-supply-chain-2026-release/)
- 43% are implementing GEO, but only 14% use AI citation tracking. (V) — [GoodFirms](https://www.goodfirms.co/resources/seo-statistics-ai-search-rankings-zero-click-trends)
- Content at scale is the top challenge for Conductor's enterprise respondents. (V) — [eMarketer](https://emarketer.com/content/marketers-invest-more-geo-ai-visibility-becomes-top-priority)
- Measurement guides note that "direct referral tracking from AI engines is unreliable", so attribution must combine several sources. They advise reading revenue only *after* prompt, citation and recommendation context, because starting with revenue attribution "encourages fake precision". Description accuracy (whether the model describes the product correctly) is "usually untracked and is the one that costs money". (V: agency/vendor guides) — [Improvado](https://improvado.io/blog/how-to-measure-ai-search-visibility); [Koji](https://www.koji.so/blog/ai-search-visibility-measurement-2026); [AuthorityTech CMO dashboard](https://authoritytech.io/curated/measure-ai-visibility-roi-cmo-dashboard-2026)
- Cross-engine fragmentation: across 3.7M citations, only 2.35–2.45% of cited URLs appeared in all three of ChatGPT, Perplexity and AIO for the same prompt, and 91% appeared in only one engine. Indig: AI visibility "is not a single leaderboard". — [Growth Memo "The Consensus Gap"](https://www.growth-memo.com/p/the-consensus-gap); [Growth Memo meta-analysis](https://www.growth-memo.com/p/ai-search-meta-analysis-q4-2026)
- Fixing wrong facts: AI engines get prices wrong from stale cached snapshots and third-party aggregators. Outdated pricing on affiliate review sites is a frequent culprit. The recommended fixes are to correct third-party sources (review sites, directories, Crunchbase, Wikipedia), keep a single dated pricing page, and audit commercial prompts across engines on an ongoing basis ("no one-time fix"). JSON-LD price markup "does not guarantee" correct prices. (V: vendor teardowns, 3 Shopify brands self-reported) — [DEV: Fixing AI pricing hallucinations](https://dev.to/geopulse_research/fixing-ai-pricing-hallucinations-2026-e-commerce-teardown-1l0o); [Sanbi](https://sanbi.ai/blog/fix-inaccurate-ai-claims-about-your-brand); [Cited First](https://citedfirstco.com/blog/how-to-fix-ai-brand-hallucinations)
- 64% of B2B software buyers encounter inaccurate AI chatbot recommendations often or very often (G2, Apr 2026). (V) — [G2 Answer Economy PDF](https://images.g2crowd.com/uploads/attachment/file/1776215/Answer-Economy-Report---Q1FY27.pdf)
- India: 80.7% of Indian brands "lag" on visibility across ChatGPT, Gemini and Perplexity (SearchScore.AI Discovery Index; 2,981 brands; 59,620 prompts). (V) — [Best Media Info](https://bestmediainfo.com/insights/807-of-indian-brands-lag-on-visibility-across-chatgpt-gemini-and-perplexity-12247701)

### Inferences
- The "gap → action" step needs **source-level diagnosis**: which URLs, domains, reviews, Reddit threads and videos feed the answer for *this* prompt cluster on *this* engine, and which of those the brand can influence (owned, earned, partner, review). Most dashboards stop at SoV and a citation list.
- Execution is **cross-functional**: PR, community, customer marketing (reviews), product marketing (positioning and comparisons), web/content and partnerships. Survey blockers (skills, coordination) suggest teams need a prioritized, assigned work queue more than another chart.
- **Proof of effect** needs repeated sampling, before/after with confidence intervals, and connection to downstream signals (branded search, direct traffic, self-reported attribution, CRM). Almost no tool does this rigorously, per the measurement guides and Indig's "unstable metric" critique.
- **Brand-fact correction** is a distinct, under-served job. It has a clear owner (product marketing), clear harm (wrong pricing changes vendor choice, given 69% switched vendor based on chatbot guidance), and a clear workflow: detect claim, trace source, fix source, re-verify.

### Gaps
- I found no survey quantifying *time-to-action* or the share of GEO recommendations that teams actually implement.
- The "158,000 inaccurate brand claims (pricing = 12% of claims, 24% of errors)" study and "62% of AI-generated B2B pricing inaccurate" (Kodec) appeared only secondhand in vendor blogs. Unverified, so excluded as facts.

---

## 5. What is the state of AI search measurement standards (prompt volumes, share of voice, API vs app, personalization/memory)?

### Takeaway
No standard exists. There is no public prompt-volume data, only proprietary panels (e.g., Profound's claimed 400M+ conversations). Answers are non-deterministic (lists repeat less than 1% of the time; about 79% run-to-run citation churn on ChatGPT). API answers differ materially from the consumer app (15–24% brand overlap). Memory, personalization, location and reasoning mode change outputs further. "Share of voice" is meaningful only as a frequency over many runs, and only if the method states engine, interface (API vs UI), runs and prompt-panel design.

### Cited Findings
**Volatility / non-determinism**
- SparkToro and Gumshoe (published about Jan–Feb 2026): 12 prompts were each run 60–100 times per platform on ChatGPT, Claude and Google AI. Nearly every response was unique in brand list, order and count, and lists repeated less than 1% of the time. Brand *frequency* was steadier than position. Reported sample sizes conflict (2,961 runs vs 600+ volunteers). (Gumshoe sells tracking; disclosed) — [Search Engine Land](https://searchengineland.com/ai-recommendation-lists-rarely-repeat-study-468076); [SEJ](https://www.searchenginejournal.com/ai-recommendations-change-nearly-every-query-sparktoro/566242); [MediaPost](https://www.mediapost.com/publications/article/412364/ai-brand-recommendations-chaotic-inconsistent.html)
- Parse.gl (26 Mar–25 Apr 2026; 16,143 ChatGPT prompts and 15,805 AIO prompts; 693,509 answers): repeated runs of the same prompt shared only about 21% of cited domains on ChatGPT (about 79% churn) and 31.5% on AIO (about 69% churn). (V) — [Parse.gl](https://www.parse.gl/research/ai-citation-volatility-by-industry)
- Weekly citation churn: ChatGPT about 34%, AIO about 27%, Perplexity about 52%. (V) — [Visiby](https://visiby.net/blog/ai-answer-volatility)
- Drift: AIO 59.3%, ChatGPT 54.1%, Copilot 53.4%, Perplexity 40.5%, rising to 70–90% over six months. (secondary, citing other data) — [Tom Riley](https://tom-riley.co.uk/blog/ai-citation-statistics/)
- Google's Nov 2026 core update reportedly drove AIO citation volatility about 31% above organic ranking shifts. (V; the page shows unit errors, so low confidence) — [WhatsMyGeoScore](https://whatsmygeoscore.com/google-november-2026-core-update-week-2-ai-citation-analysis/)

**API vs consumer app**
- Surfer, 1,000 prompts: brand overlap between API and app answers was only 15.5–23.8%. The API returned 13.8 brands per answer vs 7.9 in the app, and the app cited 12.1 sources per answer vs 3.1 via API. (V; summary sources) — [ai-search-tools.com](https://ai-search-tools.com/guides/best-ai-visibility-platforms-tracking-real-interface-data-vs-api-data-in-2026-why-the-answers-differ); [Far & Wide](https://www.farandwide.io/blog/ai-visibility-real-apps-vs-api)
- Most visibility tools query APIs. The API has web search off unless the search tool is added, and the app adds retrieval, tools, personalization and memory the API does not reproduce. "There is no official endpoint that returns what the app shows", so app data needs real-browser capture. (V) — [CrawlCheck](https://crawlcheck.io/blog/ai-visibility-scores-measure-an-api-not-chatgpt); [Citany](https://citany.com/insights/ai-monitoring-api-vs-real-search-surface-2026); [Windsor.ai](https://windsor.ai/ai-visibility-tracking-accuracy/)
- Reasoning mode changes results: GPT 5.2 with high reasoning raised the citation rate from 50% to 68%, with 4.6x more fan-out queries. — [Growth Memo](https://www.growth-memo.com/p/reasoning-lift-what-happens-to-ai)

**Prompt volume and panel design**
- "There is no public list of prompts with volumes attached", so visibility is measured against a sample someone selected. Guides suggest proxying with SEO keyword volumes. Profound claims 400M+ anonymized conversations in "Prompt Volumes" (proprietary, unverified). Recommended panel sizes range from 25–40 prompts per product line to 200–500+ per cycle, with multiple runs per prompt. (V: agency/vendor guides) — [Improvado](https://improvado.io/blog/how-to-measure-ai-search-visibility); [Koji](https://www.koji.so/blog/ai-search-visibility-measurement-2026); [Visionary Marketing 8,400-prompt tracker](https://visionary-marketing.co.uk/blog/ai-search-visibility-statistics-2026)

**Engine disagreement**
- Only about 2.4% of cited URLs are shared by ChatGPT, Perplexity and AIO for the same prompt, and 91% appear in one engine only. — [Growth Memo "The Consensus Gap"](https://www.growth-memo.com/p/the-consensus-gap)

**Regional measurement**
- Semrush's 2026 AI Visibility Index added its first UK benchmark (Jan–Jul 2026 data). Example: Tesco ranked 25th among cited domains on UK ChatGPT in July, while Asda ranked 606th. (V) — [Semrush news](https://www.semrush.com/news/474244-semrush-releases-2026-ai-visibility-index-revealing-its-first-uk-benchmark/)

### Inferences
- A defensible 2026 metric is **mention or recommendation frequency across N runs, per engine and per interface, over a weighted prompt panel**, reported with variance. Single-shot "rank" or "visibility %" is statistically meaningless given less than 1% list repetition.
- **Which prompts matter** remains a judgment call. The best available proxies are customer-language research (sales calls, support, reviews), SEO keyword demand and proprietary panels. This is a genuine hard JTBD because no tool can show "prompt volume" credibly.
- **Engine disagreement** (91% single-engine citations) means teams must choose which engines matter for their ICP and region. For example, Gemini's share is rising (about 27–28% of genAI visits) and AI Mode ads now run in India and Australia (see §6).
- **Personalization and memory** effects remain unquantified. No study surfaced that measures how ChatGPT memory changes brand recommendations.

### Gaps
- I found no industry standards body or agreed methodology for AI share of voice in 2026.
- No study quantified the effect of ChatGPT memory or personalization on brand recommendations.
- I could not verify Profound's prompt-volume dataset methodology.

---

## 6. What changed on the platforms in 2026 (ChatGPT ads and shopping, agentic checkout, Google AI Mode/AIO), and regional notes (NA, UK, AU, India/APAC)?

### Takeaway
2026 added **paid** and **commerce** layers on top of organic AI answers. ChatGPT ads launched in Feb 2026, went self-serve in the US around May, and then expanded internationally. OpenAI retreated from Instant Checkout (sunset Mar 2026) toward merchant-side checkout. Google pushed its Universal Commerce Protocol (UCP) with Shopify. AI Mode passed 1B monthly users and merged with AIO, and AI Mode ads went live in 10 more countries (incl. India and Australia) in Oct 2026, with the UK pending. Organic CTR on AIO queries remains well below non-AIO queries. For D2C this makes feed/catalog readiness and paid-vs-organic planning new hard jobs. For B2B, the main 2026 change is that AI answers now carry ads next to organic recommendations.

### Cited Findings
**ChatGPT ads**
- Ads began showing to logged-in adult Free and Go users in the US on 9 Feb 2026; paid tiers remain ad-free. A self-serve ChatGPT Ads Manager opened to US businesses on 5 May 2026, with the minimum spend removed and CPC bidding added. Product-feed ads for e-commerce were added 12 May. Launch pricing was reportedly $60 CPM with a $200K minimum. (secondary; no official OpenAI page retrieved; one source gives 22 July for self-serve, which conflicts) — [Keywords Everywhere tracker](https://keywordseverywhere.com/news/chatgpt-updates/chatgpt-ads/); [AI Advisors](https://www.ai-advisors.ai/blog/chatgpt-ads-opens-to-all-us-advertisers); [cloro](https://cloro.dev/blog/chatgpt-ads-rollout/); conflicting: [explainx](https://explainx.ai/blog/openai-advertise-in-chatgpt-ads-launch-july-2026)
- The UK self-serve beta reportedly opened in June 2026. Claims of a "$1B annualized run rate in 200 days, 63 countries" and "ads in 51% of US replies" are unverified secondary claims. — [GPT Ads AI news](https://www.gptadsai.com/guides/chatgpt-ads-news); [Tech Insider](https://tech-insider.org/chatgpt-ads-rollout-2026/)

**Agentic commerce / shopping (D2C)**
- ChatGPT Instant Checkout (launched Sept 2025 on the Agentic Commerce Protocol with Stripe) was reportedly sunset on 5 Mar 2026 after about 30 Shopify merchants integrated. As of Nov 2026, Shopify products surface in ChatGPT and buyers pay on the merchant's own checkout. (secondary) — [Succession Media](https://succession.media/guides/agentic-commerce-shopify/); [Naturaily](https://naturaily.com/blog/agentic-commerce-shopify-guide)
- Google and Shopify announced the Universal Commerce Protocol (UCP) in Jan 2026. Partners include Etsy, Wayfair, Target, Walmart, Visa, Mastercard and Stripe. It is live in AI Mode and the Gemini app and reached YouTube Shopping by May 2026. The Buy button is limited to select UCP merchants in the US, Canada and Australia. Shopify Agentic Storefronts syndicate catalogs to ChatGPT, AI Mode, Copilot and Perplexity by default for eligible merchants. (secondary) — [Ask Phill](https://askphill.com/blogs/blog/agentic-commerce-for-shopify-protocols-platforms-and-what-to-prioritize-in-2026); [Opascope](https://opascope.com/insights/ai-shopping-assistant-guide-2026-agentic-commerce-protocols/)

**Google AI Mode / AI Overviews**
- At I/O (May 2026) Google said AI Mode passed 1B monthly users and merged with AI Overviews. (secondary tracker) — [Keywords Everywhere AI Mode tracker](https://keywordseverywhere.com/news/google-ai-mode/)
- On 28 Oct 2026 Google scaled ads in AI Mode to 10 countries: Australia, Canada, India, Kenya, Malaysia, New Zealand, Nigeria, Pakistan, the Philippines and Singapore. Brazil, Mexico and the UK are planned for later in Q4 2026, and the UK was not yet listed as of mid/late Nov. — [Engadget](https://www.engadget.com/2301660/google-brings-ai-mode-advertisements-to-more-countries/); [eSEOspace](https://eseospace.com/blog/google-ai-mode-ads-countries/); [Perspective Media](https://perspectivemedia.agency/blog/google-ai-mode-ads-going-global/)
- Seer Interactive's April 2026 update (53 brands; 5.47M queries; 2.43B impressions; Jan 2025–Feb 2026): organic CTR on AIO queries fell from 1.76% to 0.61% by Sept 2025, then recovered to about 2.36% in Feb 2026, vs 3.82% for non-AIO queries. Brands cited in an AIO earn about 120% more organic clicks per impression than uncited brands, but still about 38% fewer than on no-AIO queries. (V: agency; secondary) — [Genevate](https://www.genevate.co/google-ai-overviews-statistics/); [Digitortoise](https://digitortoise.com/ai-overviews-ctr-impact/); [EGGKNITE](https://www.eggknite.com/blog/ai-overviews-ctr-impact-by-intent)
- Ahrefs: the top-ranking page's CTR falls 58% when an AIO appears (vs 34.5% in its April 2025 study). Pew (July 2025, background): 8% click rate with an AI summary vs 15% without. — [Relevant Audience](https://www.relevantaudience.com/seo/ai-overview-impact-on-organic-search-2026/)
- Agarwal & Sen 2026 field experiment: outbound organic clicks fell 39.8% and zero-click searches rose 34.5% when an AIO appeared (via Indig). — [Growth Memo meta-analysis](https://www.growth-memo.com/p/ai-search-meta-analysis-q4-2026)

**Regional (NA / UK / AU / India-APAC)**
- India: YouGov's 2026 report (1,000+ urban Indian adults) places India among the most AI-forward search markets, with AI assistants "closing in" on search engines for discovery. OpenAI describes India as one of ChatGPT's largest markets. — [YouGov India](https://yougov.com/reports/55100-india-websearch-ai-report-2026); [Business Today](https://www.businesstoday.in/amp/technology/artificial-intelligence/story/ai-assistants-close-in-on-search-engines-as-indias-online-discovery-habits-shift-yougov-542181-2026-07-10); [OpenAI "How India uses ChatGPT"](https://cdn.openai.com/signals/how-india-uses-chatgpt.pdf)
- Australia: AI as a *primary* search method roughly doubled from 5% to 12% YoY (roi.com.au via Tech Insider). Roy Morgan (Mar 2026) put ChatGPT at 10.5M average four-week users, more than double Gemini. (secondary) — [Tech Insider AU](https://tech-insider.org/au/chatgpt-google-search-australia-2026/); [YouGov AU report](https://yougov.com/reports/55102-au-websearch-ai-report-2026)
- UK: Semrush's first UK AI Visibility Index benchmark (Jan–Jul 2026). AI Mode ads have not launched in the UK as of late Nov 2026. — [Semrush](https://www.semrush.com/news/474244-semrush-releases-2026-ai-visibility-index-revealing-its-first-uk-benchmark/); [eSEOspace](https://eseospace.com/blog/google-ai-mode-ads-countries/)
- Europe B2B: LLM use in buying evaluations fell from 89% (2025) to 71% (2026). (V) — [6sense EU edition](https://6sense.com/science-of-b2b/2026-b2b-buyer-experience-report-european-edition)

### Inferences
- **New hard JTBD for D2C:** keeping product data, pricing and availability correct and consistent across ChatGPT shopping, AI Mode/Gemini (UCP), Copilot and Perplexity through Shopify syndication, while protocols change (ACP checkout retreat, UCP expansion). It is unclear which surfaces actually transact versus only discover.
- **New hard JTBD for both:** coordinating organic GEO with paid AI placements (ChatGPT ads, AI Mode ads in India and Australia since Oct 2026). Ads now sit next to the organic recommendations teams are trying to win, and there is no shared measurement between the two.
- **Regional priority differs:** India and Australia get AI Mode ads and UCP (AU) earlier than the UK. Gemini/AI Mode share is rising globally, so APAC teams likely need Google-surface coverage as much as ChatGPT.

### Gaps
- No official OpenAI announcement was retrieved for ChatGPT ads dates or revenue. All dates come from secondary trackers and conflict (May vs July self-serve).
- I found no data on ChatGPT ads' effect on organic brand mentions in the same answer, or on ads performance benchmarks (CTR/CPA).
- No reliable 2026 figures were found for Perplexity's or Claude's referral share or their shopping/ads programs.
- No India/APAC-specific B2B buyer survey on AI vendor research was found.
- Primary pages for Search Engine Land, Corporate Ink, G2 news, BusinessWire and webtrafficnews could not be fetched (network-blocked in this session). Figures from them rely on search summaries.
