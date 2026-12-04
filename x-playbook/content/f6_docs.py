# FORMAT 6: one-line post + 2-page white doc with a highlighted title (@spreadjam Granola style).
# "[Company] on [highlight]" title, short imperative headers, 3-ish bullets, last section = results.
# Every number traces to x-playbook/SOURCES.md or the source page named in `sources`.

DOCS = [
# ---------------------------------------------------------------- 1
dict(
 slug="f6-01-hubspot",
 post="HubSpot on how they grew qualified leads from AI search by 1,850% (their AEO case study, updated last month)",
 title=("HubSpot on", "winning AI search"),
 sections=[
  ("Measure every product line on its own", [
    "HubSpot started tracking AI visibility with XFunnel across ChatGPT, Gemini, Perplexity and more.",
    "It set up one brand container and eight product containers: CRM, Marketing, Sales, Service, Content, Commerce, Data and Agent Hub.",
    "Inside each product, it tracked single features, like email automation in Marketing Hub.",
  ]),
  ("Look past visibility to citations", [
    "HubSpot's visibility was strong from the start. Its citation scores were weak.",
    "Answer engines named HubSpot but rarely linked to its pages.",
    "Brand awareness stayed the priority, but citations shape the answer and send direct traffic.",
  ]),
  ("Write for the buyer's industry", [
    "AI answers are personal. Buyers ask if a product fits their industry, and HubSpot had little content that answered that.",
    "It built industry solution pages from its own case studies, drafted with AI and reviewed by people, with Breadcrumb and FAQ schema.",
    "92% of those pages got cited, and AI visibility rose 49%.",
  ]),
  ("Publish a comparison for every target industry", [
    "Posts like \"5 best CRMs for construction businesses\".",
    "Citations for those posts rose 642%. Mentions rose 58%.",
  ]),
  ("Cover the problem-exploration stage", [
    "HubSpot wasn't showing up when buyers were still learning the terms.",
    "It launched an FAQ glossary: \"what is marketing automation?\", \"how does lead scoring work?\".",
    "Citation share on related prompts rose 60%. Awareness-stage visibility rose 35 points when the glossary was cited.",
  ]),
  ("Rewrite product pages around buyer questions", [
    "It added FAQs, rewrote headlines as questions buyers ask, and added tables.",
    "Citations rose 56%. Average position in AI answers moved from 1.5 to 1.",
  ]),
  ("Recruit the sites AI already trusts", [
    "The partnership team found publishers already winning citations that didn't mention HubSpot.",
    "It gave them AEO recommendations and templates.",
    "By the end of 2025: hundreds of partner sites and nearly a thousand new pages mentioning HubSpot.",
  ]),
  ("Watch Reddit every week", [
    "Reddit was one of the most-cited sources for HubSpot's tracked prompts.",
    "It built weekly Reddit monitoring and asked community advocates to answer top buyer questions.",
    "Where France and Germany had Reddit citations but no HubSpot mentions, it ran local campaigns. Mention rate went from 0% to 33.5% in France and 17.1% in Germany in a month.",
  ]),
  ("What happened", [
    "HubSpot reports being the most visible CRM in AI search.",
    "Qualified leads from AI rose 1,850%.",
    "Leads from AEO converted at 3x the rate of other sources.",
    "Citations rose 433%.",
  ]),
 ],
 sources="Source: HubSpot, \"HubSpot's AEO case study\" (blog.hubspot.com, updated 10 Nov 2026). Vendor-reported.",
),
# ---------------------------------------------------------------- 2
dict(
 slug="f6-02-jotform",
 post="Jotform, a 40M-user company, on how they got ChatGPT Ads signups ~30% cheaper than paid search",
 title=("Jotform on", "winning ChatGPT Ads"),
 sections=[
  ("Treat a new channel as an experiment", [
    "Jotform didn't copy its search playbook into ChatGPT.",
    "It wanted to learn which use cases worked in a conversation first, then build strategy from that.",
    "Two goals: reach people at the moment they need a form, and acquire users who stick.",
  ]),
  ("Split campaigns three ways", [
    "Generic campaigns for the broad value proposition.",
    "Brand campaigns.",
    "Use-case campaigns built around specific jobs: lead capture, payments, e-signatures, approvals.",
  ]),
  ("Give every use case its own landing page", [
    "Jotform has 20,000+ templates, so one homepage can't answer every need.",
    "Optimizing landing pages for use-case campaigns lifted the signup rate 2.5x.",
  ]),
  ("Move from reach to clicks to conversions", [
    "It started with reach campaigns for a baseline.",
    "It moved to clicks when they became available. Cost per click fell 4 to 5x without hurting signup quality.",
    "It has since moved to conversion campaigns that optimize for signups.",
  ]),
  ("Test the journey, not only the ad", [
    "Some campaigns sent people to landing pages.",
    "Others let people create, edit and analyze forms with the Jotform plugin inside ChatGPT.",
  ]),
  ("Optimize every week", [
    "100+ optimizations since the first campaigns in April.",
    "Across bidding, ad units, conversion events, messaging, audience delivery, creative and landing pages.",
    "Refreshing and expanding creative alone lifted click-through rate 65%.",
  ]),
  ("Judge it against your other channels", [
    "Cost per click came in line with paid social and 40%+ below non-search paid media.",
    "Paid traffic grew 3.4x with no change in monthly spend.",
  ]),
  ("What happened", [
    "More than 10% of ChatGPT Ads clicks became signups.",
    "Cost per signup came in about 30% below paid search and 60% below paid social.",
    "Results are from Jotform's own data for 1 to 31 July 2026.",
  ]),
 ],
 sources="Source: OpenAI ChatGPT Ads customer story, \"Jotform\" (ads.openai.com, 3 Sep 2026). Advertiser-reported.",
),
# ---------------------------------------------------------------- 3
dict(
 slug="f6-03-merge",
 post="Merge on how they drove a 7x increase in demo requests from AI search, in one of the most crowded markets in SaaS",
 title=("Merge on", "owning AI search"),
 sections=[
  ("Start from the traction you already have", [
    "Merge already showed up in some AI answers thanks to its product and content.",
    "Its old SEO tool could report LLM traffic but couldn't explain what drove it.",
    "\"AEO was still a black box,\" said Jon Gitlin, who runs content and SEO.",
  ]),
  ("Track hundreds of prompts, tagged by product", [
    "Merge added hundreds of prompts on day one.",
    "Each was tagged by product line (Merge Unified, Merge Agent Handler) and sub-topic.",
  ]),
  ("Benchmark against your real competitors", [
    "It added seven competitors to compare against.",
    "It tracks mentions and sentiment against each one.",
  ]),
  ("Work at the prompt level", [
    "Most of the time goes into how Merge ranks on each target prompt.",
    "Overall scores hide where you win and lose.",
  ]),
  ("Reverse-engineer the most-cited pages", [
    "For each prompt, Merge looked at the URLs AI cited most.",
    "For \"best unified API platforms\" it studied the headings, list format and sections of the top-cited articles.",
  ]),
  ("Write the page AI wants to cite, with your own angle", [
    "It published its own \"best unified API\" article in that format, with Merge's strengths made clear.",
    "That page became Merge's most-surfaced page in AI answers: 2,600 mentions in one month.",
  ]),
  ("Go after non-branded prompts", [
    "The growth came from prompts that don't name Merge.",
    "Merge says it now has the highest AI visibility in its market.",
  ]),
  ("What happened", [
    "Demo requests from AI search rose 7x.",
    "Conversion rates from AI search were 6x higher.",
    "\"Content that outranks competitors with 10x our resources,\" in Jon's words.",
  ]),
 ],
 sources="Source: Peec AI customer story, \"How Merge drove a 7x increase in demo requests from LLMs\" (peec.ai). Vendor-reported.",
),
# ---------------------------------------------------------------- 4
dict(
 slug="f6-04-mintlify",
 post="Mintlify on what AI agents actually do in your docs (agents were 66% of their docs traffic by July, up from 15% in January)",
 title=("Mintlify on", "docs that agents read"),
 sections=[
  ("Measure agents and humans separately", [
    "In July, docs on Mintlify logged 213M+ agent requests and 105M human page loads.",
    "Agents made up 66% of measured traffic, up 52 points since January.",
    "Mintlify projects close to 90% by year-end if the trend holds.",
  ]),
  ("Expect agents to use machine routes", [
    "83.7% of agent requests came through explicit machine routes, not ordinary pages.",
    "The rest were normal pages requested by known agent clients.",
  ]),
  ("Serve .md files directly", [
    "Direct .md requests grew from 25.1% of machine-route volume in February to 54.4% in July.",
    "Requests that asked for Markdown through headers fell from 25.2% to 8.3%.",
  ]),
  ("Add llms.txt to your docs", [
    "In a 2,400-run benchmark across 20 docs sites, coding agents answered the same questions under four setups.",
    "Showing an llms.txt cut the error rate by almost 90%, with fewer fetches and tokens.",
  ]),
  ("Let agents search", [
    "Hosted MCP servers handled 1.42M tool calls in July.",
    "56.6% were searches, used when the agent doesn't know which page it needs. 43.3% were direct page reads.",
    "Calls per active server were 46% higher than in January.",
  ]),
  ("Read the client signatures", [
    "Claude-User traffic dropped almost 60% on weekends.",
    "Agents follow the workweek of the people using them.",
  ]),
  ("Keep one publishing system", [
    "With agents as the main readers, the human site and every machine format have to stay in sync.",
    "Separate pipelines drift every time you ship.",
  ]),
  ("What they found", [
    "With the Ora research lab, Mintlify traced 11,000+ agent journeys on 20+ docs sites.",
    "The result is 13 practices in four areas, each backed by an experiment.",
  ]),
 ],
 sources="Source: Mintlify, \"State of docs traffic\" midyear report (mintlify.com/blog, July 2026). Vendor-reported.",
),
# ---------------------------------------------------------------- 5
dict(
 slug="f6-05-evil-martians",
 post="Evil Martians measured two months of AI traffic on their own site: 3 agent reads for every 4 human ones",
 title=("Evil Martians on", "which AI reads your site"),
 sections=[
  ("Track at the server, on every request", [
    "Analytics scripts never see most agents, so the tracking runs in an edge function.",
    "It reads the raw User-Agent and Accept header on every request.",
    "Any request-time hook works: Nginx, Rails or Express middleware, a Cloudflare Worker.",
  ]),
  ("Separate agents from crawlers", [
    "Training and indexing crawlers (GPTBot, ClaudeBot, PerplexityBot, Meta's) don't count as agent traffic.",
    "With crawlers included, software read the site about 2.5x as often as people.",
  ]),
  ("Count only agents acting for a person", [
    "September and October: ~62,000 agent requests vs 84,000 human pageviews.",
    "Three agent reads for every four human ones.",
  ]),
  ("Serve Markdown through content negotiation", [
    "When a client sends Accept: text/markdown, the site serves the .md version and sets Vary: Accept.",
    "Agents fetched Markdown on 56% of tracked reads: ~34,300 Markdown fetches vs ~27,200 HTML.",
  ]),
  ("Know which agent drives the number", [
    "Claude Code made 32,124 of the 34,342 Markdown reads, 94%.",
    "Without it, the other named agents fetch Markdown 6% of the time.",
    "It has been the site's largest AI reader every week since late August.",
  ]),
  ("Keep the HTML great", [
    "ChatGPT's fetcher reads HTML on 99%+ of requests.",
    "Its requests fell 92% compared with May to July.",
  ]),
  ("Don't overrate llms.txt", [
    "Only Claude Code read llms.txt regularly.",
    "Markdown pages mattered far more than the index file.",
  ]),
  ("What they found", [
    "In May to July, assistants outread people two to one: 218,568 requests vs 106,990 pageviews.",
    "One agent changing its habits (ChatGPT) moved the whole ratio.",
    "Coding agents and chat assistants want opposite formats. Serve both.",
  ]),
 ],
 sources="Source: Evil Martians, \"Which AI actually reads your site? Two months of AI agent and LLM traffic, measured\" (evilmartians.com, updated Oct 2026).",
),
# ---------------------------------------------------------------- 6
dict(
 slug="f6-06-tony-chan",
 post="Tony Chan, a solo founder, on going from 39 to 3,308 followers on X in 34 days",
 title=("Tony Chan on", "growing on X from zero"),
 sections=[
  ("Start with a three-line intro", [
    "\"I'm 37 / Solo founder / If you are in tech let's connect\".",
    "243 replies and 13,208 views. Followers went from 50 to 226 overnight.",
    "In Tony's words: \"the easiest post I've ever written\".",
  ]),
  ("Reply all day", [
    "Roughly 57 to 94 replies a day.",
    "Replies carried the account long before any post did.",
  ]),
  ("Share follower updates in public", [
    "On 14 Nov: \"39 to 1,559 followers in 18 days\".",
    "41,502 views, 184 replies, 348 bookmarks.",
  ]),
  ("Post less when views per post fall", [
    "Tony cut from 11 posts a day to 6.",
    "Views per post rose from about 750 to about 980.",
    "Posts now go out 2 to 3 hours apart.",
  ]),
  ("Write one big Article", [
    "Tony's journey Article reached 153,805 views and 1,115 bookmarks.",
  ]),
  ("Quote it the next day", [
    "Quoting the Article the day after it went out beat the day Elon reposted Tony.",
    "116,465 vs 72,448 verified impressions.",
    "Posts drop out of For You after 48 hours, so day two is the last chance to push.",
  ]),
  ("What happened", [
    "Account created 15 Oct 2026.",
    "39 followers on 28 Oct. 3,308 on 1 Dec.",
    "1.4M impressions in four weeks.",
  ]),
 ],
 sources="Source: @TonyChanBuilds posts and Article (Nov to Dec 2026). Self-reported, checked against public posts.",
),
# ---------------------------------------------------------------- 7
dict(
 slug="f6-07-miguel",
 post="Miguel Rodriguez on going from 67 to 1,000 followers on X in 5 days, with every reply written by hand",
 title=("Miguel Rodriguez on", "1,000 followers in 5 days"),
 sections=[
  ("Don't confuse reach with growth", [
    "Miguel's GitHub launch post got 663,478 impressions.",
    "36 likes, 6 replies, and almost nobody followed.",
    "Paid boosts on build-in-public posts didn't help either.",
  ]),
  ("Post a let's-connect intro", [
    "The first one got 144 replies.",
    "\"Honestly, I couldn't believe it.\"",
  ]),
  ("Write replies by hand, at volume", [
    "189, 163, 169 and 272 handwritten replies on four straight days.",
    "No bot replies.",
  ]),
  ("Share the number", [
    "On 20 Nov, with 720 followers: \"716 new followers in 4 days\".",
    "That post got 126 replies. Miguel wrote 169 replies that day.",
    "\"People love real numbers. They want to see the journey, not just the result.\"",
  ]),
  ("Boost only what's already working", [
    "Miguel only paid to boost a post after it had about 80 replies.",
    "The conversation came first. The boost pushed what was working.",
  ]),
  ("Keep a live scoreboard", [
    "Grok Bots refreshed a Google Sheet three times a day.",
    "A report arrived every night at 21:00.",
  ]),
  ("What happened", [
    "67 followers on 17 Nov. 1,000 on 21 Nov.",
    "The Article telling the story reached 420K views.",
  ]),
 ],
 sources="Source: @miguelrodrov Article (Nov 2026). Self-reported.",
),
# ---------------------------------------------------------------- 8
dict(
 slug="f6-08-duck-says",
 post="duck says on getting 800,000 impressions in 2 weeks with a team of just 2 Grok Bots (while still posting everything by hand)",
 title=("duck says on", "a two-bot content team"),
 sections=[
  ("Talk to one bot and let it run the other", [
    "Two bots talk to each other. The founder only talks to one.",
    "The scout is head of market intelligence. The CMO runs the plan.",
  ]),
  ("Give the scout the market", [
    "It keeps private X lists of Grok Bot builders, news accounts and peers.",
    "It checks them about three times a day and sends the CMO anything taking off.",
  ]),
  ("Score every post against your own baseline", [
    "The scout reads each post at 30 min, 1h, 2h and 3h.",
    "It compares each one to the last 10 posts at the same age and tags it gaining, cooling or cooled.",
  ]),
  ("Re-read the algorithm every week", [
    "Every Monday the scout re-reads X's open-source algorithm for changes.",
  ]),
  ("Give the CMO the plan", [
    "It keeps ideas and drafts in Notion: idea, ready, posted.",
    "It sends a morning plan with drafts and open time slots.",
  ]),
  ("Draft from a rules page", [
    "The CMO turns rough ideas into posts in the founder's voice.",
    "It re-reads a posting rules page in Notion before every draft.",
  ]),
  ("Don't compete with your own feed", [
    "It flags when the last post has cooled, so a new post doesn't kill a breakout.",
    "Every Sunday it scores the week and resets the baseline.",
  ]),
  ("What changed", [
    "800,000 impressions in two weeks.",
    "Posting on a plan instead of guessing. Setup posts with almost 3,000 bookmarks.",
    "Knowing within two hours whether a post works. Still posting everything by hand.",
  ]),
 ],
 sources="Source: @ducksays (Nov 2026). Self-reported.",
),
# ---------------------------------------------------------------- 9
dict(
 slug="f6-09-eric-siu",
 post="Eric Siu, founder of Single Grain, on how to set up Grok Bot for a company (the setup most teams skip)",
 title=("Eric Siu on", "setting up Grok Bot for a company"),
 sections=[
  ("Connect the systems that hold context", [
    "Drive for docs, strategy and SOPs. Slack for internal context. Gmail and Calendar.",
    "Gong for customer calls. GitHub and Linear for product. Mixpanel for product data.",
    "Stripe for revenue signals. Clay for enrichment. Connect only what the job needs.",
  ]),
  ("Don't invent your first workflow", [
    "Ask the AI you already use: \"What are the highest-leverage workflows I repeat often enough to turn into agents?\"",
    "Have it package the best one as an .md file.",
    "You spent months teaching your current AI how you work. Use it.",
  ]),
  ("Give the bot one narrow job", [
    "Bad: \"Run my marketing\".",
    "Better: monitor Gong, X, YouTube and existing content, find topics you have authority on, score them by funnel stage, return the top SEO and AEO briefs.",
    "One bot. One job. One measurable output.",
  ]),
  ("Feed it what makes the work yours", [
    "Past campaigns, brand voice, ICP, offers and pricing.",
    "Content examples, SOPs, sales calls, customer language, previous tests.",
    "Examples of what good looks like.",
  ]),
  ("Set the permission line before you run it", [
    "Read, research and draft: run freely.",
    "Send, publish, spend and change records: human approval.",
  ]),
  ("Run the loop", [
    "Existing workflow, export to .md, connect 3 to 5 tools, one job, run, review, tighten.",
  ]),
  ("Good first bots", [
    "Content radar. SEO and AEO brief bot. Revenue signal monitor.",
    "Marketing analyst. Customer voice miner. Outreach researcher. Project operator.",
  ]),
  ("Why it matters now", [
    "Elon, 27 Nov: bots with specialized roles and a manager bot, like a human company.",
    "Grok Bot takes away most of the setup that kept agents in the hands of technical users.",
  ]),
 ],
 sources="Sources: @ericosiu, \"How to set up Grok Bot for your company\" (Aug 2026); @elonmusk (27 Nov 2026).",
),
# ---------------------------------------------------------------- 10
dict(
 slug="f6-10-slate-citation-lab",
 post="We sent 1,000 B2B SaaS buying questions to ChatGPT, Perplexity, Claude and Gemini. Here's how each one picks what to cite.",
 title=("Slate on", "how AI engines pick sources"),
 sections=[
  ("Engines barely agree on sources", [
    "ChatGPT, Perplexity and Claude agreed on 29 of 31,128 citations.",
    "88.7% of query and URL citations came from one engine only.",
  ]),
  ("But they agree on vendors", [
    "Any two engines shared 35 to 42% of the vendors they named.",
    "Where all four named a vendor, they named 7.5 between them and agreed on 2.1.",
  ]),
  ("Most cited pages aren't in Google's top 10", [
    "74.1% of cited URLs weren't in Google's top 10 or its AI Overview for that query.",
  ]),
  ("ChatGPT links at the bottom of the funnel", [
    "It showed a link on 90.7% of decision-stage questions and 8.1% of awareness ones.",
    "33.4% of the URLs it showed sat on pricing or plans paths.",
    "Only 1.0% of Google's top-10 pages ever appeared in a ChatGPT answer.",
  ]),
  ("Perplexity follows Google rank", [
    "It cited the #1 result 86.9% of the time and the #9 result 46.0%.",
    "It cited Reddit 1,051 times. ChatGPT and Claude cited it 0 times through the API.",
    "Ranking pricing pages: Perplexity cited 77.1% of them.",
  ]),
  ("Claude rewards depth", [
    "Word count, depth, H3s, lists and schema all mattered more than rank.",
    "The only engine where page attributes beat position.",
  ]),
  ("AI Overviews follow rank and like definitions", [
    "#1 result cited 55.1% of the time, #9 34.1%.",
    "Of 19 page attributes on 6,881 ranking pages, only rank cleared a meaningful effect size.",
    "Pricing pages were its least-cited format: 38.1%.",
  ]),
  ("How we ran it", [
    "1,000 B2B SaaS questions across the buying funnel, sent through each engine's API on 3 Aug 2026.",
    "Consumer apps can retrieve differently. Models changed again in November.",
    "Track each engine on its own. Report vendor mentions, not one blended score.",
  ]),
 ],
 sources="Source: Slate Citation Lab, 1,000 B2B SaaS queries via API (captured 3 Aug 2026).",
),
]
