# FORMAT 1: one-line post + 2-4 page white "document" carousel (Ryze AI / @irabukht style).
# Each section header follows the format's pattern: "Do X, because Y".
# Every number traces to x-playbook/SOURCES.md.

DOCS = [
# ---------------------------------------------------------------- 1
dict(
 slug="f1-01-chatgpt-ads",
 post="How to win at ChatGPT Ads in 2027",
 title=("How to win at", "ChatGPT Ads", "in 2027"),
 sections=[
  ("Check the answer before you buy the slot under it, because the ad does not put you in the answer", [
    "RankScope asked logged-out ChatGPT 100 buying questions on 14 Nov 2026. 66 answers carried an ad.",
    "The advertiser was named in the answer for only 29 of 136 ads. In B2B software it was 10 of 19.",
    "If ChatGPT already recommends you, the ad may buy a click you'd get anyway. If it doesn't, you are paying to sit under a competitor's recommendation.",
  ]),
  ("Write the ad as the next step of the conversation, because people arrive mid-task", [
    "Stream wrote copy around the questions developers already ask, like how to add chat or video calling to an app.",
    "In its June to August test, 70%+ of ChatGPT Ads clicks became site sessions. Other channels: below 10%.",
    "Lead with the action (start building, create the form, see pricing), then the brand.",
  ]),
  ("Split campaigns by use case, because a concrete job beats broad intent", [
    "Jotform runs three groups: generic, brand and use case.",
    "Use-case landing pages lifted its signup rate 2.5x.",
    "Loop Earplugs saw the same pattern: a campaign for a concrete use like festival earplugs returned more than broad intent.",
  ]),
  ("Move from reach to clicks to conversions, because the bidding options changed in November", [
    "Jotform moved from reach to click campaigns and cut cost per click 4 to 5x without hurting signup quality.",
    "Target CPA and Target CPC replaced Max Bid and Max CPC from 9 Nov 2026.",
    "OpenAI's help centre still suggests starting a manual CPC bid at $3 to $5 while the account learns.",
  ]),
  ("Treat optimisation as weekly work, because nobody gets it right in month one", [
    "Jotform has made 100+ optimisations since April across bids, ad units, conversion events, creative and landing pages.",
    "Refreshing creative alone lifted its click-through rate 65%.",
    "Result: 10%+ of clicks became signups, at about 30% below its paid search cost per signup and 60% below paid social.",
  ]),
  ("Upload a product feed if you sell anything with a SKU, because both big ROAS stories used one", [
    "Newegg: 3x return on ad spend over 28 days, 7x during a two-week sale.",
    "Loop Earplugs: 5.1x across five product-feed campaigns, with a 3.7% post-click conversion rate.",
    "For SaaS, the closest thing is one landing page per plan or use case, with price and limits on the page.",
  ]),
  ("Know who can see your ad, because many of your best B2B buyers can't", [
    "Ads show only to adults on the Free and Go plans. Plus, Pro, Business, Enterprise and Edu accounts see none.",
    "Enterprise buyers on paid seats sit outside the auction. You win them inside the answer, or not at all.",
    "Use ads for SMB and self-serve signups. Use AI search work for the enterprise shortlist.",
  ]),
  ("Expect middlemen in your auction, because a quarter of ads aren't from the product", [
    "37 of 136 ads in the RankScope study came from publishers, directories, lead-gen and booking sites.",
    "Forbes and Expedia ran 9 ads each.",
    "If a comparison site keeps winning your queries, getting listed on that site may be cheaper than outbidding it.",
  ]),
  ("Measure past the click, because last-click makes the channel look both worse and better than it is", [
    "A 2026 working paper found $0.89 revenue per paid ChatGPT visit vs $2.45 for Google paid search, on last-click data.",
    "OpenAI's own proof leans on lift tests. WeightWatchers' CPA came in 15.3% below its paid search benchmark (DV Rockerbox).",
    "Run a holdout or geo test before you move real budget away from Google.",
  ]),
  ("Run every query more than once, because the same question shows different ads", [
    "RankScope repeated 40 questions three times in one afternoon. 21 always had an ad, 13 sometimes, 6 never.",
    "Where an ad showed at least twice, the advertiser changed in 21 of 30 cases.",
    "Track your share of ads across many runs, the way you'd track share of voice.",
  ]),
  ("Use the new reporting, because reach and frequency arrived on 25 November", [
    "You can now see how many different people saw your ads, not only impressions.",
    "Cap frequency on small B2B audiences. ChatGPT sessions are long and repeat exposure adds up fast.",
    "Connect HubSpot or Shopify (integrations since September) so conversions flow back without a developer.",
  ]),
  ("Your weekly ChatGPT Ads checklist", [
    "Run your top 20 buying prompts. Log three things: are you in the answer, is there an ad, whose ad.",
    "Pause ad groups where you are already the answer's first pick, and measure what you lose.",
    "Launch one new use-case campaign with its own landing page.",
    "Judge on cost per signup against paid search and paid social, never on CTR alone.",
    "Before 31 Dec: OpenAI gives $500 in credit when you spend $500.",
  ]),
 ],
 sources="Sources: OpenAI ChatGPT Ads customer stories (Stream, Jotform, Newegg, Loop Earplugs), OpenAI Ads help centre, RankScope ChatGPT Ads Study (14 Nov 2026), Sulat AI & Tech News (4 Dec 2026), ppc.land, 2026 working paper on paid ChatGPT visits",
),
# ---------------------------------------------------------------- 2
dict(
 slug="f1-02-google-ai-mode",
 post="How to win in Google AI Mode before 2027 starts",
 title=("How to win in", "Google AI Mode", ""),
 sections=[
  ("Open the new AI report in Search Console, because Google finally shows the clicks", [
    "Since 1 Dec 2026, Search Console's generative AI report shows clicks and CTR for AI Overviews and AI Mode, next to impressions.",
    "Query groups roll out in the following weeks: the topics people asked about when your site showed up in an AI answer.",
    "Sites with too few impressions may not see the report. If you can't, that is your first finding.",
  ]),
  ("Plan pages around topics, because AI Mode answers a conversation, not one keyword", [
    "Use query groups as your content map. One strong page per group beats ten thin keyword pages.",
    "Write for the follow-up question too. AI Mode is built for second and third questions.",
    "Multiturn ads now launch in the US, so the follow-up is also where paid competitors will show up.",
  ]),
  ("Keep ranking in classic search, because AI answers still lean on the top 10", [
    "In our 1,000-query study, Google's AI Overview cited the #1 result 55.1% of the time and the #9 result 34.1%.",
    "We tested 19 page attributes on 6,881 ranking pages. For AI Overviews only rank cleared a meaningful effect size.",
    "Most people reach AI Mode through AI Overviews, so the same pages carry both.",
  ]),
  ("Lead with definitions on top-of-funnel pages, because they are the most cited format", [
    "Definition pages were a top-two cited format for AI Overviews, Perplexity and Claude in our study.",
    "Put a two-sentence definition at the top, then the detail. Make the first paragraph quotable on its own.",
    "Pricing pages that rank were AI Overview's least-cited format (38.1%). Don't expect them to carry awareness.",
  ]),
  ("Audit your ad placements now, because your campaigns are already in AI Mode", [
    "Existing Search, Shopping and Performance Max campaigns join AI Mode ads automatically. Google documents no separate opt-out.",
    "Ads in AI Mode are scaling in English across 10 more countries, including India, Australia, Canada and Singapore. Brazil, Mexico and the UK are planned for Q4.",
    "Check search terms and placement reports weekly for conversational queries you never wrote ads for.",
  ]),
  ("Clean up your promotions feed, because Direct Offers pull deals into AI Mode", [
    "Google's Direct Offers pilot surfaces discounts from existing Shopping and Performance Max campaigns inside AI Mode.",
    "Placements aren't triggered by keywords, so feed accuracy decides what appears.",
    "Expired or wrong offers inside an AI answer cost more trust than a bad ad.",
  ]),
  ("Get added to people's Favorites, because Google merged its follow features on 1 Dec", [
    "Preferred Sources and Discover Follows are now one feature, Favorites, which also covers AI features in Search.",
    "Ask your audience to add you, the same way you'd ask for a newsletter signup.",
    "A loyal reader base is one of the few signals you fully control in AI search.",
  ]),
  ("Expect fewer clicks per answer, because the zero-click share keeps rising", [
    "SparkToro put zero-click US Google searches at 68.01% for Jan to Apr 2026.",
    "Chartbeat saw pageviews from Google Search fall 40.2% from July 2025 to July 2026 across its sites.",
    "Seer measured about 2.4% CTR on AI Overview queries vs about 3.3% without one.",
  ]),
  ("Count mentions, not just clicks, because the answer itself is now the impression", [
    "Track whether your brand is named in AI Mode answers for your top 50 buying questions.",
    "Pair it with the new Search Console AI clicks to see which mentions actually send people.",
    "Report AI Overviews and AI Mode separately from blue-link traffic in your monthly deck.",
  ]),
  ("Prepare for agents in Search, because AI Mode can already act", [
    "Agentic booking runs in Search Labs, and Personal Intelligence now connects to Google Wallet.",
    "Connected Apps in Search started rolling out on 20 Nov with Target, Experian and H&R Block.",
    "If an agent can't read your prices, availability and booking steps, it will pick someone whose pages it can read.",
  ]),
  ("Your weekly AI Mode checklist", [
    "Check Search Console AI clicks and CTR by page and by query group.",
    "Refresh one ranking page per week with a quotable definition and a clear answer to the follow-up question.",
    "Review AI Mode search terms in Google Ads and add negatives where needed.",
    "Spot-check your top 10 buying questions in AI Mode and log who gets named.",
  ]),
 ],
 sources="Sources: Google Search Central blog (Dec 2026), Search Console help, Google Ads & Commerce blog (Nov 2026), Momentic AI updates log, Slate Citation Lab (1,000 B2B SaaS queries), SparkToro, Chartbeat, Seer Interactive",
),
# ---------------------------------------------------------------- 3
dict(
 slug="f1-03-x-2027",
 post="How to win on X in 2027 (read from the actual ranking code)",
 title=("How to win on", "X", "in 2027"),
 sections=[
  ("Write posts people want to answer, because a reply is weighted about 7x a like", [
    "X now publishes its For You ranking code. Relative to a like (weight 0.708), a reply, a quote and a DM share are each weighted about 7.1x.",
    "A follow from the post is weighted 5.6x. A repost only 1.4x.",
    "End with a real question you want answered. Not \"thoughts?\" but the one decision you're stuck on.",
  ]),
  ("Get your mutuals talking, because their reply on your original post is weighted 28x", [
    "When the viewer and author follow each other, the reply weight jumps from 5 to 20.",
    "It only applies to original posts, not replies or reposts.",
    "Building real mutuals in your niche is the best reach work on the platform.",
  ]),
  ("Make posts worth passing on, because copying the link is weighted 28x too", [
    "X set copy-link to 0 on 13 Nov and back to 20 on 18 Nov 2026.",
    "Posts people paste into Slack or WhatsApp are frameworks, data and checklists.",
    "Bookmarks have no weight in the formula. Keep earning them as a sign of value, not for reach.",
  ]),
  ("Avoid anything that gets you muted, because negatives weigh far more than positives", [
    "A report is weighted -330x a like, a mute -83x, \"not interested\" -75x and a block -44x.",
    "Engagement bait, tagging strangers and off-topic rants cost more than they earn.",
    "One bad post can erase the gains of ten good ones in the same feed.",
  ]),
  ("Use the small-account lift, because X gives one fresh post a head start", [
    "Accounts with 50,000 followers or fewer can get one new original post lifted to about 16th place in a feed.",
    "It applies while the post is under 2 hours old and under 200 Home views.",
    "Post when your people are online, then stay and reply for the first 2 hours.",
  ]),
  ("Quote your winners on day two, because posts older than 48 hours drop out", [
    "Anything past 48 hours is filtered out of For You.",
    "Tony Chan quoted the journey Article the day after it went out. That day beat the day Elon reposted Tony: 116,465 vs 72,448 verified impressions.",
    "Give every strong post a second life with a quote that adds one new number.",
  ]),
  ("Post less, better, because more posts split your own reach", [
    "Tony cut from 11 posts a day to 6. Views per post rose from about 750 to about 980.",
    "Space posts 2 to 3 hours apart so you don't compete with your own feed.",
    "Out-of-network posts carry a 0.75 multiplier. Quality is how you cross into new feeds.",
  ]),
  ("Reply by hand to fresh posts, because that is where every fast grower started", [
    "Tony wrote 57 to 94 replies a day. Miguel wrote 163 to 272 a day, all by hand, and went from 67 to 1,000 followers in 5 days.",
    "Pick posts under an hour old on mid-size accounts in your space. Huge accounts bury your reply.",
    "Check the person's profile and ask about their work. Generic praise gets nothing.",
  ]),
  ("Open with a two or three line intro, because it is the easiest post to reply to", [
    "Tony's \"I'm 37 / Solo founder / If you are in tech let's connect\" took the account from 50 to 226 followers overnight.",
    "Miguel's first \"let's connect\" post got 144 replies.",
    "Say who you are, what you're building and who you want to meet. Then answer everyone.",
  ]),
  ("Share real numbers in public, because people follow a journey", [
    "Tony's \"39 to 1,559 followers in 18 days\" update got 41,502 views.",
    "Miguel's \"716 new followers in 4 days\" got 126 replies.",
    "Post the flat weeks too. The honesty is the hook.",
  ]),
  ("Let bots listen and track, and keep the posting yours, because that is the setup that works", [
    "Across 26 founders growing with Grok Bot, 18 approve every post and 15 make replies the core of the plan.",
    "duck says runs two bots: one checks each post at 30 min, 1h, 2h and 3h against the last 10. Every post still goes out by hand.",
    "5 of the 26 went flat or missed their goal. More posts by a bot was never the fix.",
  ]),
  ("Your weekly X checklist", [
    "One intro or \"let's connect\" post, pinned.",
    "3 to 6 original posts a day, 2 to 3 hours apart. One real question in each.",
    "40 to 60 handwritten replies on fresh posts in your niche.",
    "Quote your best post of the week on day two with a new number.",
    "A Monday scoreboard: replies, follows and profile visits per 100 views.",
  ]),
 ],
 sources="Sources: github.com/xai-org/x-algorithm (commit 269340c, read via Espressio, 23 Nov 2026), TechCrunch (13 Aug 2026), @TonyChanBuilds, @miguelrodrov, @ducksays posts and Articles (Nov 2026), Slate review of 26 Grok Bot growth cases (2 Dec 2026)",
),
# ---------------------------------------------------------------- 4
dict(
 slug="f1-04-agent-readable-site",
 post="How to make your website readable by AI agents",
 title=("How to make your site readable by", "AI agents", ""),
 sections=[
  ("Assume a third of your visitors are software, because they already are", [
    "Salesforce says non-human traffic was nearly one-third of all brand website visits during Cyber Week 2026.",
    "Evil Martians logged about 62,000 agent requests made for a person against 84,000 human pageviews in Sep and Oct.",
    "Mintlify measured agents at 66% of docs traffic in July, up from 15.2% at the start of 2026.",
  ]),
  ("Find the top three agents in your own logs first, because they want opposite things", [
    "On evilmartians.com, Claude Code asked for Markdown 88% of the time. ChatGPT's fetcher read HTML on 99%+ of requests.",
    "Coding agents and chat assistants behave like two separate audiences.",
    "\"Optimise for LLMs\" is too vague. Serve what your top agents actually request.",
  ]),
  ("Keep the facts in your rendered HTML, because chat assistants read what humans see", [
    "ChatGPT-User pulls your page mid-conversation and reads the HTML.",
    "Prices, limits and specs hidden behind tabs, scripts or images may never reach it.",
    "View source on your pricing page. If the numbers aren't in the HTML, they don't exist for many agents.",
  ]),
  ("Serve Markdown on the same URL, because agents won't ask for it", [
    "On Google's rebuilt Gemini API docs, about 97% of agent CLI fetches hit plain URLs without .md.",
    "Google now returns Markdown automatically to agents and curl, and full HTML to browsers and Googlebot.",
    "57% of its docs responses went out as Markdown or llms.txt, about 70% smaller, 3x+ fewer tokens.",
  ]),
  ("Fix your reference pages first, because agents skip the tutorials", [
    "39% of coding-agent fetches on Google's docs went to five pages: pricing, models, rate limits, changelog and deprecations.",
    "Pricing alone was 23%. Intro and Get Started pages were under 0.5%.",
    "For a SaaS site, start with pricing, limits, integrations, security and changelog.",
  ]),
  ("Publish human and agent versions from one source, because separate copies drift", [
    "Google moved to one pipeline: one publish updates the site, every .md URL, llms.txt and its knowledge API.",
    "Scraping your own site into agent files breaks every time you ship.",
    "Wrong prices served to an agent are worse than no prices.",
  ]),
  ("Don't expect llms.txt to move AI search, because almost nothing reads it", [
    "Ahrefs checked 137K domains: 28% publish llms.txt, and 97% of those files got zero requests in May 2026.",
    "Google's own AI optimisation guide says files like llms.txt aren't needed for its AI features.",
    "Where it does help is docs for coding agents: Mintlify's 2,400-run benchmark cut agent errors by almost 90%.",
  ]),
  ("Measure agents at the server, because they never run your analytics script", [
    "Agents and crawlers don't execute JavaScript, so GA alone never sees them.",
    "Classify requests at the edge: agents acting for a person vs indexing crawlers vs browsers.",
    "Keep crawlers out of your agent numbers. Evil Martians excluded 143,000+ crawler requests to get a true count.",
  ]),
  ("Plan for personal agents that look human, because they browse from home IPs", [
    "Profound launched tracking for Meta's Muse, Instinct and Grok Bot on brand sites on 3 Dec 2026.",
    "These agents can use residential IP addresses and look like ordinary visitors.",
    "Watch for sessions that hit pricing, comparison and checkout pages in seconds.",
  ]),
  ("Let agents search, not just fetch, because they waste context hunting", [
    "Across Mintlify's hosted MCP servers, 56.6% of calls were search and 43.3% were direct page reads.",
    "A docs MCP server or a clean site search endpoint saves the agent dozens of wrong fetches.",
    "Track wasted work (wrong URLs, dead ends), not raw request volume.",
  ]),
  ("Your agent-readiness checklist", [
    "Pull 30 days of server logs. List your top 10 user agents and what each fetched.",
    "Make pricing, limits and integrations readable in plain HTML with no scripts.",
    "Serve Markdown to agents on canonical URLs. Signpost it in the page head.",
    "Add llms.txt to docs. Skip it as an \"AI SEO\" project.",
    "Split agent and human traffic in every report.",
  ]),
 ],
 sources="Sources: Google AI Studio, \"Rebuilding the Gemini API docs for agents\" (30 Nov 2026), Mintlify state of docs traffic (2026), Evil Martians agent traffic study (Oct 2026), Ahrefs llms.txt study (137K domains), Salesforce Cyber Week release (3 Dec 2026), Profound (3 Dec 2026)",
),
# ---------------------------------------------------------------- 5
dict(
 slug="f1-05-sell-to-agents",
 post="How to sell to AI agents (the B2A checklist)",
 title=("How to sell to", "AI agents", ""),
 sections=[
  ("Treat agents as a customer segment, because they already move real money", [
    "Salesforce: AI and agents influenced $77.5B of a record $352.4B in global Cyber Week sales, about $1 in every $4.",
    "One in five shoppers started Cyber Week inside an AI tool. 31% tried a personal agent like Meta Muse or OpenAI Dots.",
    "Instinct reportedly passed $1B in annualised transaction volume, about half of it travel.",
  ]),
  ("Expect agents to arrive with intent, because they show up to buy", [
    "Profound found 28% of Meta Muse turns had commercial intent, vs 17% for ChatGPT, across 83,000 turns.",
    "Muse reached 10.2M US downloads in its first 40 days (Sensor Tower).",
    "OpenAI says 43% of shopping conversations involve comparing and evaluating options.",
  ]),
  ("Make your pricing page the best page on your site, because agents go there first", [
    "On Google's Gemini API docs, the pricing page alone took 23% of coding-agent fetches.",
    "In our 1,000-query study, 33.4% of the URLs ChatGPT showed sat on a pricing or plans path.",
    "Plain numbers, plan limits and what's included. No \"contact us\" for every tier.",
  ]),
  ("Publish specs an agent can compare, because it will compare you with three rivals", [
    "Agents build a shortlist from facts they can extract: price, limits, integrations, delivery, returns.",
    "Put them in tables and plain text, not images or PDFs.",
    "If a rival's page answers the question and yours doesn't, the agent picks them.",
  ]),
  ("Put your own agent on the site, because brands with one grew faster", [
    "1 in 3 retailers had AI shopper agents live during Cyber Week 2026.",
    "Those brands grew sales 69% faster than brands without them, per Salesforce.",
    "Shoppers who talked to a brand's agent spent 54% more per order.",
  ]),
  ("Separate agent traffic in analytics, because your conversion rate is now wrong", [
    "If 32% of visits are software, your human conversion rate is far higher than your dashboard says.",
    "Agents can browse from residential IPs and look human. Profound started tracking Muse, Instinct and Grok Bot on 3 Dec.",
    "Report agent visits as their own funnel, with their own conversion metric.",
  ]),
  ("Support agent checkout paths, because the protocols already exist", [
    "OpenAI and Stripe published the Agentic Commerce Protocol in Sep 2025. Google followed with its Universal Commerce Protocol in Jan 2026.",
    "Gemini added Google Pay checkout to Tasks on 17 Nov 2026, and calls to US businesses.",
    "Guest checkout, clear stock status and machine-readable return policies remove the usual failure points.",
  ]),
  ("For B2B, assume procurement agents read your site, because Forrester expects most deals to touch one", [
    "Forrester's 2027 predictions: AI agents will influence 75% of B2B purchase decisions.",
    "Truly autonomous buying will stay in high-volume, low-risk, repeat purchases.",
    "For everything else, the agent builds the shortlist and a human signs. Be on the shortlist.",
  ]),
  ("Name an owner who can stop your agent, because most companies can't", [
    "EY surveyed 1,754 leaders: 41% let agents make or approve material decisions.",
    "Only 6% have what EY calls a full agentic chain of control. 65% can halt an agent immediately.",
    "Write down who can pause your shopper agent and who reads its logs every week.",
  ]),
  ("Your B2A checklist", [
    "Pricing, limits and what's included in plain HTML.",
    "A comparison page that is honest about where you lose.",
    "Stock, delivery and return terms readable without a login.",
    "Agent traffic split from human traffic in reporting.",
    "One named person who can stop any customer-facing agent.",
  ]),
 ],
 sources="Sources: Salesforce Cyber Week results (3 Dec 2026), Profound Personal Agent Experience release (3 Dec 2026), Sensor Tower via Profound, OpenAI Ads holiday playbook, Google AI Studio (30 Nov 2026), Slate Citation Lab, Forrester 2027 B2B predictions (21 Oct 2026), EY agentic AI survey (3 Dec 2026), Momentic AI updates log",
),
# ---------------------------------------------------------------- 6
dict(
 slug="f1-06-b2b-deals-2027",
 post="How to win B2B deals in 2027, when the buyer's AI does the research",
 title=("How to win B2B deals when", "buyers use AI", ""),
 sections=[
  ("Publish claims an AI can check, because unverifiable claims will lose deals", [
    "Forrester predicts two-thirds of providers will lose deals in 2027 because buyers can't verify their claims.",
    "Buyers already use AI to pull your claims together and fact-check them.",
    "Every number in your deck should also live on a public page, with a date and a source.",
  ]),
  ("Map your prompts by buying stage, because the questions change at each step", [
    "HubSpot tracks four stages: awareness (\"how can I improve...\"), consideration (\"compare X with Y\"), evaluation (\"what do users say on G2\"), decision (\"does X support...\").",
    "Most teams only track category prompts and miss the decision stage completely.",
    "Write 10 real prompts per stage from your sales call notes, not from keyword tools.",
  ]),
  ("Answer \"will this work for my business\", because that's what AI personalises", [
    "HubSpot built industry solution pages from its own case studies. 92% of them got cited, and AI visibility rose 49%.",
    "AI answers are tailored to the asker's industry and team size. Generic pages lose.",
    "One page per industry or use case, with a real customer example on each.",
  ]),
  ("Own the comparison page, because AI will compare you anyway", [
    "HubSpot's \"best CRM for [industry]\" posts saw citations rise 642% and mentions 58%.",
    "Merge studied the format of top-cited \"best unified API\" pages and wrote its own. It became its most-surfaced page: 2,600 mentions in a month.",
    "Be honest about where a competitor fits better. That is what makes the page credible enough to cite.",
  ]),
  ("Make product pages answer buyer questions, because decision prompts land there", [
    "HubSpot added FAQs, rewrote headlines as buyer questions and added tables. Citations rose 56%.",
    "Its average position in AI answers moved from 1.5 to 1.",
    "Every feature page needs: what it does, limits, which plan, which integrations.",
  ]),
  ("Plan for more human calls, not fewer, because buyers will double-check the AI", [
    "Forrester expects buyers to double their human interactions to validate AI-generated recommendations.",
    "References, analysts, partners and your own experts become the verification layer.",
    "Make it easy to talk to a real person who knows the product, early in the cycle.",
  ]),
  ("Get named where buyers verify, because third-party sources shape the answer", [
    "HubSpot found third-party pages shaped AI answers about its products. It worked with hundreds of partner sites on about 1,000 new pages.",
    "In France it went from 0% to 33.5% mention rate in one month after targeting Reddit threads that AI already cited.",
    "Find the pages AI cites for your category that don't mention you yet. Start there.",
  ]),
  ("Track mention rate per engine, because engines agree on vendors, not on sources", [
    "In our 1,000-query study, ChatGPT, Perplexity and Claude agreed on 29 of 31,128 citations.",
    "But any two engines shared 35 to 42% of the vendors they named.",
    "\"Are we named?\" is the metric that holds. Report it engine by engine.",
  ]),
  ("Don't cut the team before the agents work, because Forrester expects regret", [
    "Forrester predicts most CMOs will cut programs or accept reduced capacity after overestimating AI gains, eliminating up to 25% of roles.",
    "The Conference Board found only 32% of CMOs feel well equipped by their budget, down from 50%.",
    "Automate a workflow, prove it for a quarter, then change headcount.",
  ]),
  ("Your 2027 B2B deal checklist", [
    "Every claim in the deck has a public page behind it.",
    "40 tracked prompts across four buying stages.",
    "Industry pages, comparison pages and feature pages with limits.",
    "A named expert a buyer can reach in week one.",
    "Monthly mention rate for ChatGPT, Gemini, Perplexity and Claude.",
  ]),
 ],
 sources="Sources: Forrester Predictions 2027: B2B go-to-market (21 Oct 2026), HubSpot AEO case study (updated 10 Nov 2026), Peec AI x Merge case study, Slate Citation Lab (1,000 B2B SaaS queries), The Conference Board CMO+CCO Meter (3 Dec 2026)",
),
# ---------------------------------------------------------------- 7
dict(
 slug="f1-07-every-engine",
 post="How to win citations in every AI engine (they don't play the same game)",
 title=("How to win citations in", "every AI engine", ""),
 sections=[
  ("Report each engine on its own, because they almost never cite the same page", [
    "We sent 1,000 B2B SaaS questions to ChatGPT, Perplexity, Claude and Gemini. The three link-showing engines agreed on 29 of 31,128 citations.",
    "88.7% of query and URL citations came from one engine only.",
    "An \"AI citation rate\" averaged across engines blends four unrelated numbers.",
  ]),
  ("Weight your effort by usage, because the market is lopsided", [
    "Statcounter's Oct 2026 chatbot share: ChatGPT 51.58%, Gemini 28.86%, Perplexity 15.04%, Claude 2.3%.",
    "Gemini passed 1 billion monthly users in August 2026.",
    "Claude's share is small, but its users skew technical. Weight by your buyer, not the market.",
  ]),
  ("ChatGPT: make product and pricing pages citable, because that's where it links", [
    "ChatGPT showed a link on 90.7% of bottom-funnel queries and only 8.1% of top-funnel ones.",
    "33.4% of the URLs it showed were pricing or plans pages. For Perplexity: 2.0%.",
    "Only 1.0% of Google's top-10 pages ever appeared in a ChatGPT answer.",
  ]),
  ("ChatGPT: keep facts in plain HTML, because its fetcher reads what browsers see", [
    "Evil Martians found ChatGPT's user fetcher read HTML on 99%+ of requests.",
    "Facts rendered by scripts or tucked into images may never reach it.",
    "A fast, plain pricing page is an AI search asset now.",
  ]),
  ("Perplexity: rank in Google first, because it follows rank closely", [
    "Perplexity cited the #1 Google result 86.9% of the time and the #9 result 46.0%.",
    "Organic position had the largest effect in our whole study. No page attribute came close.",
    "It shows 19 links per answer, so there's room if you rank.",
  ]),
  ("Perplexity: be present on Reddit, because it is its most-cited domain", [
    "Perplexity cited Reddit 1,051 times across 1,000 queries. Reddit was 5.5% of its links.",
    "It quoted 74.2% of the Reddit, Quora and Stack Overflow pages that ranked in Google's top 10.",
    "Pricing pages that rank: Perplexity cites 77.1% of them, its highest format.",
  ]),
  ("Claude: write deeper, structured pages, because it is the one engine that cares", [
    "For Claude, word count, depth, H3s, lists and schema all beat its own rank effect.",
    "Claude cited Reddit 0 times across 1,000 queries. So did ChatGPT, through the API.",
    "Claude Code asked for Markdown 88% of the time on Evil Martians' site. Serve it.",
  ]),
  ("Google AI Overviews: lead with definitions, because that format wins", [
    "Definition pages were top-two for AI Overviews, Perplexity and Claude.",
    "AI Overviews cited the #1 result 55.1% of the time, #9 34.1%.",
    "Pricing pages were its least-cited format: 38.1%.",
  ]),
  ("Track vendor mentions, because that is the number that holds still", [
    "Any two engines shared 35 to 42% of the vendors they named.",
    "On the 509 queries where all four named a vendor, they named 7.5 between them and agreed on 2.1.",
    "Be one of the 2.1. That's the shortlist.",
  ]),
  ("Re-run every quarter, because the models changed again in November", [
    "GPT-6.2 shipped 17 Nov and Gemini 4 Neon 18 Nov 2026. Retrieval moves with each release.",
    "Our study used the APIs on 3 Aug 2026. Consumer apps can retrieve differently.",
    "Keep a fixed prompt set so you can compare runs like for like.",
  ]),
  ("Your engine-by-engine checklist", [
    "ChatGPT: pricing and product pages in plain HTML.",
    "Perplexity: top-10 Google rankings and real Reddit answers.",
    "Claude: long, structured, Markdown-friendly pages.",
    "Gemini and AI Overviews: definitions first, rank second.",
    "All four: monthly mention rate on a fixed set of buyer prompts.",
  ]),
 ],
 sources="Sources: Slate Citation Lab (1,000 B2B SaaS queries via API, captured 3 Aug 2026), Statcounter AI chatbot market share (Oct 2026), Alphabet (Aug 2026), Evil Martians agent traffic study (Oct 2026), Momentic AI updates log",
),
# ---------------------------------------------------------------- 8
dict(
 slug="f1-08-measure-ai-search",
 post="How to measure AI search in 2027 (without fooling yourself)",
 title=("How to", "measure AI search", "in 2027"),
 sections=[
  ("Start with the free report, because Google now shows AI clicks", [
    "Search Console's generative AI report added clicks and CTR on 1 Dec 2026, for AI Overviews and AI Mode together.",
    "Query groups follow in the coming weeks, showing topics where you appeared.",
    "Pull it monthly next to blue-link clicks. The gap between them is your AI story.",
  ]),
  ("Pick four KPIs and keep them for a year, because changing metrics hides the trend", [
    "HubSpot tracks: visibility % (how often you appear), share of voice vs competitors, citations, and citation share.",
    "Track each one per engine and per buying stage.",
    "A fixed set of prompts matters more than a big set.",
  ]),
  ("Lead with mention rate, because citations churn and mentions hold", [
    "In our 1,000-query study, engines shared almost no URLs but 35 to 42% of the vendors they named.",
    "A citation can drop out with nothing changing on your page.",
    "Being named is the outcome. Citations are a noisy signal of it.",
  ]),
  ("Never trust a single run, because answers and ads move within the hour", [
    "RankScope asked the same buying questions three times in one afternoon. Where an ad showed twice, the advertiser changed in 21 of 30 cases.",
    "Answers vary the same way.",
    "Use rolling 4-week averages, not one weekly snapshot.",
  ]),
  ("Split agent traffic from human traffic, because your conversion rate depends on it", [
    "Salesforce saw non-human traffic at nearly one-third of brand site visits in Cyber Week 2026.",
    "Example: 1M visits, 25,000 orders and 32% non-human traffic means human conversion is about 3.7%, not 2.5%.",
    "Report agents as their own audience with their own metric.",
  ]),
  ("Measure agents at the server, because they don't run JavaScript", [
    "Client-side analytics never sees most AI fetchers.",
    "Log user agent and Accept header at the edge. Separate agents acting for a person from indexing crawlers.",
    "Evil Martians counted 62,000 agent requests vs 84,000 human pageviews this way in two months.",
  ]),
  ("Expect high conversion from small volume, because AI visitors arrive pre-sold", [
    "Merge reports 6x higher conversion from AI search and a 7x rise in demo requests.",
    "HubSpot says leads from AEO converted at 3x the rate of other sources.",
    "Controlled comparisons land between 1.3x and 4x. Use that range in a budget case, not the 23x headlines.",
  ]),
  ("Tie it to pipeline, because the board won't fund mentions", [
    "Add \"how did you hear about us\" with ChatGPT, Gemini, Perplexity and Claude as options.",
    "Tag AI referrers in your CRM. Self-reported attribution usually exceeds referrer data.",
    "HubSpot reports a 1,850% increase in qualified leads from AI. That's the kind of number that gets budget.",
  ]),
  ("Count wasted work, not request volume, because better pages get fewer hits", [
    "Mintlify notes that as agents find the right page faster, total requests fall.",
    "Track wrong URLs, 404s and dead-end fetches by agents.",
    "Fewer, better agent visits is a win, even if the chart goes down.",
  ]),
  ("Your monthly AI search scorecard", [
    "Mention rate per engine on a fixed prompt set, 4-week rolling.",
    "Search Console AI clicks and CTR.",
    "Agent requests vs human visits, from server logs.",
    "AI-referred signups and pipeline, from CRM and self-reported source.",
    "One competitor benchmark. Same prompts, same dates.",
  ]),
 ],
 sources="Sources: Google Search Console (Dec 2026), HubSpot AEO case study (updated 10 Nov 2026), Slate Citation Lab, RankScope (14 Nov 2026), Salesforce Cyber Week (3 Dec 2026), Agile Brand Guide (4 Dec 2026), Evil Martians (Oct 2026), Peec AI x Merge, Mintlify (2026), AI referral conversion studies compiled by AI SaaS Radar",
),
# ---------------------------------------------------------------- 9
dict(
 slug="f1-09-agent-team",
 post="How to run a marketing team of AI agents in 2027",
 title=("How to run a marketing team of", "AI agents", ""),
 sections=[
  ("Give every agent one job, because overloaded agents drop the ball", [
    "Elon Musk, 27 Nov 2026: create bots with specialised roles, like a human company, with a manager bot coordinating them.",
    "Eric Siu's rule: bad is \"run my marketing\". Better is one narrow, scored task.",
    "If you can't write the job in two lines, split it.",
  ]),
  ("Add a manager agent, because someone has to route the work", [
    "The pattern across founders growing with Grok Bot: one-job bots plus a manager, a tracker the bots refresh, a nightly or Monday report.",
    "duck says runs a scout and a CMO. He only talks to the CMO.",
    "The manager owns the morning brief and the weekly plan. You own the decisions.",
  ]),
  ("Connect the systems that hold context, because agents are only as good as what they read", [
    "Eric Siu connects Drive, Slack, Gmail, Gong, GitHub, Linear, Mixpanel, Stripe and Clay.",
    "Connect only what the job needs. More access means more risk.",
    "Customer call recordings are the most underused input for marketing agents.",
  ]),
  ("Port workflows you already trust, because starting from scratch is the cold-start trap", [
    "Ask the AI you use every day which of your repeated workflows could run on their own.",
    "Have it package the best one as a .md file, then load it into the agent.",
    "You spent months teaching your current AI how you work. Reuse it.",
  ]),
  ("Let agents read and draft freely, and gate send and spend, because that is where damage happens", [
    "Eric Siu's split: read and draft run free. Sending and spending need approval.",
    "18 of 26 founders growing with Grok Bot approve every post before it goes live.",
    "Never let an agent reply, like, follow or DM for you on social.",
  ]),
  ("Name a person who can stop each agent, because almost nobody can", [
    "EY: 41% of organisations let agents make or approve material decisions. Only 6% have a full chain of control.",
    "99% of organisations using agents reported an agent issue or near miss.",
    "For each agent, write who can halt it and who reads its log weekly.",
  ]),
  ("Budget for the approval queue, because review is now a job", [
    "Every gated action lands in someone's queue.",
    "Count approvals per week across all agents before you add the next one.",
    "If approvals pile up, the bottleneck is you. Cut agents or add a reviewer.",
  ]),
  ("Write memory down, because agents forget", [
    "Maxim Levoshin noticed a chart bot started forgetting rules every 50 charts or so.",
    "Keep a rules page the agent re-reads before every task. duck says' CMO bot does this from Notion.",
    "Weekly: score the work, update the rules, reset the baseline.",
  ]),
  ("Prove it for a quarter before changing headcount, because Forrester expects regret", [
    "Forrester predicts CMOs will eliminate up to 25% of roles expecting AI gains that don't arrive, then cut programs to recover.",
    "SAS's 2027 prediction: an AI agent will damage a major brand through decisions that each looked sound.",
    "Run agents next to the team for 90 days. Then decide.",
  ]),
  ("Your agent team checklist", [
    "One job per agent, written in two lines.",
    "A manager agent that sends one morning brief.",
    "A rules page every agent re-reads.",
    "Approval on anything that sends, spends or posts.",
    "A named human who can stop each agent.",
  ]),
 ],
 sources="Sources: @elonmusk (27 Nov 2026), @ericosiu \"How to set up Grok Bot for your company\" (22 Aug 2026), @ducksays (15 Nov 2026), @MaximLevoshin (1 Dec 2026), Slate review of 26 Grok Bot cases, EY agentic AI survey (3 Dec 2026), Forrester 2027 predictions, SAS 2027 martech predictions (3 Dec 2026)",
),
# ---------------------------------------------------------------- 10
dict(
 slug="f1-10-2027-budget",
 post="How to plan a B2B marketing budget for 2027",
 title=("How to plan a", "2027", "B2B marketing budget"),
 sections=[
  ("Stop budgeting for traffic, because clicks are leaving search", [
    "Chartbeat saw pageviews from Google Search fall 40.2% between July 2025 and July 2026.",
    "Zero-click searches reached 68.01% in the US in early 2026 (SparkToro).",
    "Budget for being named in the answer, and for converting the smaller set of visitors who arrive.",
  ]),
  ("Put a line in for AI search, because AI-referred visitors convert", [
    "Merge: 7x demo requests from AI search and 6x higher conversion.",
    "HubSpot: 1,850% more qualified leads from AI, converting at 3x other sources.",
    "Most of the cost is content and earned coverage, not software.",
  ]),
  ("Test ChatGPT Ads with a real holdout, because the evidence is split", [
    "ChatGPT Ads passed $1B annualised revenue in under 200 days and 100,000+ advertisers.",
    "Jotform's cost per signup came in 30% below paid search. An independent paper found $0.89 revenue per paid ChatGPT visit vs $2.45 on Google.",
    "Start with 5 to 10% of search budget, use-case campaigns and a holdout.",
  ]),
  ("Re-check Google Ads, because your campaigns are already in AI Mode", [
    "Search, Shopping and Performance Max campaigns join AI Mode ads automatically, with no separate opt-out.",
    "Multiturn ads are launching in the US. Expect new conversational search terms.",
    "Budget analyst time to review placements, not only media.",
  ]),
  ("Fund earned coverage, because two big engines sell no ads", [
    "Perplexity ended its ad program in Feb 2026. Anthropic has said Claude will stay ad-free.",
    "In those engines, the only way in is being cited or named.",
    "Reviews, comparisons, community answers and partner content are media spend now.",
  ]),
  ("Fund human proof, because buyers will check the AI with people", [
    "Forrester expects buyers to double human interactions to validate AI recommendations.",
    "Customer references, analyst briefings, events and expert-led demos earn their budget back.",
    "Cut generic awareness before you cut proof.",
  ]),
  ("Budget for agent readiness, because a third of site visits are software", [
    "Salesforce saw non-human traffic at nearly one-third of brand site visits in Cyber Week 2026.",
    "Server-side tracking, clean pricing pages and Markdown delivery are small projects with long life.",
    "This is a web team line item, not a content one.",
  ]),
  ("Pay for review, not just agents, because approvals are the new bottleneck", [
    "Every agent that sends, spends or publishes needs a reviewer.",
    "EY found only 6% of organisations have a full chain of control over their agents.",
    "Staff the approval queue before you buy the next agent.",
  ]),
  ("Keep the team until the savings are proven, because Forrester predicts a painful reversal", [
    "Forrester expects CMOs to cut up to 25% of roles for AI gains that miss, then cut programs to rehire.",
    "Only 32% of CMOs feel well equipped by their budget (Conference Board, Dec 2026).",
    "Move headcount after one quarter of measured agent output, not before.",
  ]),
  ("Your 2027 budget checklist", [
    "Search: hold, re-check AI Mode placements monthly.",
    "ChatGPT Ads: 5 to 10% test with a holdout.",
    "AI search content and earned coverage: a named line item.",
    "Proof: references, analysts, events.",
    "Web: agent readiness and server-side tracking.",
    "Ops: reviewers for every agent that acts.",
  ]),
 ],
 sources="Sources: Chartbeat, SparkToro, Peec AI x Merge, HubSpot AEO case study, OpenAI ChatGPT Ads (Oct to Dec 2026), Jotform customer story, 2026 working paper on paid ChatGPT visits, Google Ads & Commerce blog (Nov 2026), Forrester 2027 predictions, Salesforce (3 Dec 2026), EY (3 Dec 2026), The Conference Board (3 Dec 2026)",
),
]
