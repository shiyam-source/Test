# FORMAT 7: one long case-study post with /1 /2 sections and -> bullets, ending in a reply-keyword CTA,
# plus one annotated screenshot (red box + red arrows) of the real source (@spreadjam Akamai style).
# cta_asset = what you send people who reply (it's in this playbook). cta_open = ungated alternative line.
# shot = what the screenshot shows and what to box/arrow.

POSTS = [
# ---------------------------------------------------------------- 1
dict(
 slug="f7-01-google-docs",
 shot=dict(url="https://aistudio.google.com/learn/rebuilding-the-gemini-api-docs-for-agents",
           box="Today, more than half of all HTTP requests to our docs come from agents",
           arrows=["39%", "pricing (23% alone)", "57% of all HTTP docs responses"]),
 cta_asset="F1-04 agent-readiness doc",
 cta_open="I put the full agent-readiness checklist in the reply below.",
 post="""Google rebuilt its Gemini API docs for a reader that isn't human.

more than half of all requests to its docs now come from AI agents, CLIs and automated tools, not browsers.

here's what they changed, and what it means for your website in 2027:

/1 They looked at what agents actually read

-> over one week, 39% of coding-agent page fetches went to just five pages: pricing, models, rate limits, changelog and deprecations.

-> pricing alone was 23%.

-> intro pages, Get Started and quickstarts? under 0.5%.

agents skip your tutorials and go straight to the facts.

/2 They built one pipeline for humans and agents

-> before, Markdown for agents lived in a separate pipeline that drifted from the website.

-> now one publish updates the website, every Markdown URL, llms.txt, llms-full.txt and Google's internal knowledge API at once.

-> when Gemini 4 Neon launched, a single publish updated all of it.

/3 They stopped waiting for agents to ask for Markdown

-> ~97% of agent CLI fetches and two-thirds of curl requests hit normal URLs, without .md.

-> so the server now returns Markdown automatically to agents, CLIs and code libraries.

-> browsers and Googlebot still get the full HTML page. same URL.

/4 They signposted everything

-> every Markdown page starts with a short header pointing to llms.txt, the MCP server and the agent setup guide.

-> every HTML page has link tags in the head pointing to its .md version.

/5 The results from week one

-> 57% of all docs responses went out as Markdown or llms.txt.

-> average response size dropped ~70%, more than 3x fewer tokens per page.

/6 They let agents search, not just fetch

-> a Gemini Docs MCP server gives agents live search and page reads.

-> official skills stop models from writing code from stale training data.

this is the part most companies will miss in 2027.

your pricing page, limits and changelog are now read more by software than by people. if those pages are slow, scripted or out of date, the agent picks whoever's pages it can read.

Google's own advice: start treating your documentation like an API.

if you want the checklist to make your site readable by AI agents,

reply "AGENT\""""),
# ---------------------------------------------------------------- 2
dict(
 slug="f7-02-stream",
 shot=dict(url="https://ads.openai.com/customers/stream",
           box="More than 70% of ChatGPT Ads clicks became website sessions",
           arrows=["2x return on ad spend", "Words don't scale. APIs do."]),
 cta_asset="F1-01 ChatGPT Ads doc",
 cta_open="Full ChatGPT Ads playbook in the reply below.",
 post="""Stream, the API company behind chat and video in 4,000+ apps, tested ChatGPT Ads against its other paid channels.

more than 70% of its ChatGPT Ads clicks became real website sessions.

on the other channels in the test? below 10%.

here's how they did it:

/1 They noticed developers stopped searching like before

-> developers bring working briefs to AI assistants: "how do I add chat to my app", "how do I build a video calling proof of concept".

-> those prompts read nothing like keywords.

-> so audience targeting based on job titles and interests was losing its edge.

/2 They ran the same campaign on every channel

-> one goal across platforms: help developers get started fast.

-> same concept everywhere, adapted per channel.

-> that made the comparison fair: ~$10,000 of media per test group, 5 June to 5 August.

/3 They wrote the ChatGPT version as the next step

-> copy built around the questions developers already ask, like adding chat or video calling to an app.

-> the ad: "Words don't scale. APIs do. Chat, video, feeds & moderation trusted by 4,000+ apps. Start free."

-> in their words: "We wanted the message to feel like a natural next step: start building."

/4 They measured past the click

-> did the click become a session? did the visitor take a next step? did it become pipeline?

-> most teams stop at CTR. Stream didn't.

/5 The results

-> 70%+ of clicks became sessions vs below 10% on other channels.

-> roughly 2x return on ad spend.

-> ChatGPT Ads was the only channel in the test with a solid return.

and this last point matters for 2027.

people in ChatGPT are mid-task. they're not browsing, they're building. an ad that offers the next step gets treated like part of the answer.

an ad that shouts a slogan gets ignored.

one caveat: this is OpenAI's own customer story, with Stream's internal data. run your own holdout before you move budget.

if you want the full ChatGPT Ads playbook for 2027,

reply "ADS\""""),
# ---------------------------------------------------------------- 3
dict(
 slug="f7-03-openai-1b",
 shot=dict(url="https://news.sulat.com/2026/12/04/chatgpt-ads-site/",
           box="3x and 7x (stat card: Newegg's return on ad spend)",
           arrows=["Fourteen of them"]),
 cta_asset="F1-10 2027 budget doc",
 cta_open="My 2027 budget split is in the reply below.",
 post="""OpenAI built a $1B ad business inside ChatGPT in under 200 days.

it started testing ads on 9 February. by October it hit a $1B annualised run rate. by 12 November it had 100,000+ advertisers.

most B2B teams still haven't run a single campaign.

here's how it happened, and what changes in 2027:

/1 They went from test to self-serve in three months

-> 9 Feb: ads testing starts in the US.

-> 5 May: self-serve Ads Manager beta. no sales rep needed.

-> 23 Sep: 60+ countries.

/2 They made it easy to plug in

-> HubSpot and Shopify integrations in September, so conversions flow back without a developer.

-> a plugin to build and review campaigns by prompting inside ChatGPT.

-> agencies like dentsu, Omnicom, Publicis and WPP now sell it.

/3 They added product feeds

-> upload a catalogue with names, prices, images and availability. ChatGPT builds the ads.

-> Newegg: 3x return on ad spend over 28 days, 7x during a two-week sale.

-> Loop Earplugs: 5.1x across five feed campaigns.

/4 They rebuilt bidding in November

-> 9 Nov: Target CPA and Target CPC replaced Max Bid.

-> 25 Nov: reach and frequency reporting.

-> OpenAI's site now has 14 advertiser stories and a holiday playbook.

/5 They're testing the next format

-> Sponsored Agents: click an ad and start a conversation with the advertiser's own agent.

-> live with select US advertisers today.

/6 The catch

-> ads only show on ChatGPT Free and Go. Plus, Pro, Business and Enterprise users see none.

-> an independent paper found $0.89 revenue per paid ChatGPT visit vs $2.45 for Google paid search.

-> RankScope found the advertiser was named in the answer for only 29 of 136 ads.

my read for 2027:

ChatGPT Ads will be a real line in SMB and self-serve budgets. enterprise buyers on paid seats sit outside the auction, so for them you still win inside the answer or not at all.

and cheap early clicks won't last. 100,000 advertisers in, the auction is filling up.

if you want my 2027 budget split across search, ChatGPT Ads and AI search,

reply "2027\""""),
# ---------------------------------------------------------------- 4
dict(
 slug="f7-04-meta-muse",
 shot=dict(url="https://menafn.com/1112061515/Profound-Unveils-Personal-Agent-Experience-To-Track-AI-Shoppers-As-Business-To-Agent-Commerce-Takes-Off",
           box="28% of turns on with Meta's Muse have commercial intent, compared with 17% for ChatGPT",
           arrows=["10.2 million US downloads", "$1 billion in annualised transaction volume"]),
 cta_asset="F1-05 B2A checklist doc",
 cta_open="The B2A checklist is in the reply below.",
 post="""Meta's new personal agent, Muse, hit 10.2 million US downloads in its first 40 days.

and people use it to shop far more than they use ChatGPT to shop.

28% of Muse conversation turns have commercial intent. for ChatGPT it's 17%.

here's what's happening, and why your website needs to get ready:

/1 Personal agents went mainstream this quarter

-> Muse: 10.2M US downloads in 40 days (Sensor Tower).

-> Instinct reportedly passed $1B in annualised transaction volume, about half of it travel.

-> Salesforce: 31% of Cyber Week shoppers tried a personal agent like Muse or OpenAI Dots.

/2 These agents shop on your site, not just in chat

-> they research, compare and evaluate products on brand websites, on someone's behalf.

-> they can browse from residential IP addresses.

-> to your analytics, many of them look like a normal visitor.

/3 Profound launched a way to see them

-> on 3 Dec, Profound launched tracking for Muse, Instinct and Grok Bot on brand sites.

-> in tests on its own site it reported 97.7% to 100% detection, with zero false positives.

-> the research behind it: 83,000+ conversation turns.

/4 The intent gap is the real story

-> 28% vs 17% commercial intent means people open Muse to get something done.

-> that's a buyer showing up with a shortlist and a card.

-> an agent visit is much closer to a buyer than a browser.

/5 What changes for brands

-> your site now has two customers: the person and the agent acting for them.

-> the agent wants prices, stock, delivery and returns it can read in one pass.

-> if it can't find them, it moves to the next brand on its list.

my read:

2027 is the year "B2A" stops being a slide in a strategy deck. personal agents already shop, and most brands can't even tell them apart from humans.

start with three things: plain-text pricing, readable policies, and splitting agent traffic from human traffic in your reports.

caveat: these are vendor numbers from a launch announcement. directionally right, worth checking against your own logs.

if you want the B2A checklist I use with B2B teams,

reply "B2A\""""),
# ---------------------------------------------------------------- 5
dict(
 slug="f7-05-salesforce-cyber-week",
 shot=dict(url="https://www.salesforce.com/news/press-releases/2026/12/03/cyber-week-results-2026/",
           box="non-human traffic accounted for nearly one-third of all brand website visits",
           arrows=["grew sales 69% faster", "$77.5 billion"]),
 cta_asset="F3-05 bonus: AI user agents list",
 cta_open="The list of AI user agents to look for is in the reply below.",
 post="""Salesforce just published Cyber Week data from 1.5 billion shoppers.

nearly a third of all brand website visits weren't human.

and retailers that put their own AI agent on their site grew sales 69% faster than the ones that didn't.

here's what the winners did:

/1 They knew shoppers would start in AI

-> 1 in 5 shoppers started their Cyber Week shopping inside an AI tool.

-> 31% tried a personal agent like Meta Muse or OpenAI Dots.

-> AI referral traffic to brand sites rose 93%.

/2 They made their catalogues readable by agents

-> retailers made catalogues discoverable and shoppable inside AI tools.

-> because a third of visitors were software, a page only a human could read lost a third of its audience.

/3 They put their own agent on the site

-> 1 in 3 retailers had AI shopper agents live.

-> SharkNinja, L'Oreal, Crocs, Hibbett Sports and Kogan among them.

-> agents answered product questions, compared options and helped with orders.

/4 The agents paid for themselves

-> brands with shopper agents grew sales 69% faster.

-> shoppers who talked to a brand's agent spent 54% more per order and bought 3% more merchandise.

/5 The total

-> $352.4B in global online sales, up 4.7%.

-> AI and agents influenced $77.5B of it, about $1 in every $4.

this matters for B2B too.

my read: B2B buying follows consumer habits, just slower. Forrester already expects AI agents to influence 75% of B2B purchase decisions in 2027.

so the question for every B2B site going into next year:

-> do you know what share of your visitors are software?

-> is your conversion rate calculated with them in it?

-> can an agent read your pricing, limits and integrations without a login?

caveat: this is Salesforce data from its own platform, and Salesforce sells shopper agents. the direction matches every other source I've read this month.

if you want the list of AI user agents to look for in your server logs,

reply "LOGS\""""),
# ---------------------------------------------------------------- 6
dict(
 slug="f7-06-rankscope",
 shot=dict(url="https://rankscope.ai/blog/chatgpt-ads-study",
           box="Across 136 ads, ChatGPT named the advertiser in its own answer 29 times",
           arrows=["Nov 14, 2026"]),
 cta_asset="F2-02 40 buyer prompts swipe",
 cta_open="The 40 prompts are in the reply below.",
 post="""RankScope asked ChatGPT 100 buying questions on 14 November.

66 of the answers carried an ad.

but in 107 of 136 ads, the answer above never mentioned the advertiser. they were paying to sit under someone else's recommendation.

here's what the study found:

/1 Ads are already everywhere in buying questions

-> 66 of the first 100 "best X for Y" answers had an ad under them.

-> 53 different advertisers across 66 ads in round one.

-> finance and health weren't ad-free: 9 of 10 finance questions and 6 of 10 health questions had an ad.

/2 Most advertisers aren't in the answer

-> across 136 ads, ChatGPT named the advertiser in its own answer 29 times.

-> Clover ran under an answer recommending Square, Zoho and Lightspeed.

-> the advertiser was the answer's first pick only 3 times.

/3 B2B software is the exception

-> in B2B software, the advertiser was in the answer for 10 of 19 ads.

-> Bill.com, Bitwarden, Pipedrive and QuickBooks bought the slot under answers that already named them.

-> category leaders are defending, not discovering.

/4 A quarter of ads come from middlemen

-> 37 of 136 ads were from publishers, comparison sites, directories, lead-gen and booking sites.

-> Forbes and Expedia ran 9 each.

/5 Ads move within the hour

-> they asked 40 questions three times in one afternoon.

-> 21 always had an ad, 13 sometimes, 6 never.

-> where an ad showed at least twice, the advertiser changed in 21 of 30.

-> B2B software went from 5 of 10 with ads to 14 of 14 an hour later.

what this means for 2027:

-> buying the ad and earning the answer are two separate jobs. you probably need both.

-> if you're already the answer, the ad may buy a click you'd get anyway. test it.

-> if a comparison site keeps winning your queries, getting listed there may be cheaper than outbidding it.

-> never trust one run. track every prompt three times.

caveat from the authors: one afternoon, one US location, logged out. all 192 answers are in a free CSV.

if you want the 40 buyer prompts I'd track for any B2B company,

reply "PROMPTS\""""),
# ---------------------------------------------------------------- 7
dict(
 slug="f7-07-loop-earplugs",
 shot=dict(url="https://news.sulat.com/2026/12/04/chatgpt-ads-site/",
           box="five live product-feed campaigns at a 5.1x ROAS and a 3.7% post-click conversion rate",
           arrows=["in the EU at 1.8x", "such as festival earplugs"]),
 cta_asset="F2-07 30 ChatGPT ad templates swipe",
 cta_open="The 30 ad templates are in the reply below.",
 post="""Loop Earplugs launched its first ChatGPT Ads campaign in June.

five product-feed campaigns are now running at a 5.1x return on ad spend, with 3.7% of clicks converting.

here's how they set it up:

/1 They let ChatGPT build the ads from a feed

-> instead of writing every ad, they uploaded a product catalogue: names, prices, images, availability.

-> ChatGPT builds ads for the products they pick.

-> Newegg uses the same setup: 3x ROAS over 28 days, 7x during a two-week sale.

/2 They aimed at concrete uses, not broad intent

-> a campaign for a specific job, like festival earplugs, returned more than one aimed at broad intent.

-> people in ChatGPT describe a situation, not a keyword.

-> "earplugs for a festival next weekend" is a buyer. "earplugs" is a browser.

/3 They kept a non-feed campaign as a comparison

-> a concerts and music campaign in the EU, without a feed, ran at 1.8x.

-> the feed campaigns ran at 5.1x.

/4 They watched conversion, not just clicks

-> 3.7% post-click conversion rate across the feed campaigns.

-> for a consumer product bought on the spot, that's the number that pays for the channel.

/5 What it says about 2027

-> product feeds are how both big retail wins on ChatGPT happened.

-> OpenAI is now testing Sponsored Agents, where a click starts a conversation with the brand's own agent.

-> the brands with clean feeds today will be ready for that.

for B2B, the takeaway is the same with different nouns.

your "feed" is one landing page per use case, with price and limits on the page. Jotform did exactly that and lifted signups 2.5x.

caveat: these are advertiser stories published by OpenAI. strong signal, small sample, run a holdout.

if you want 30 ChatGPT Ads headline templates written as the next step in the chat,

reply "COPY\""""),
# ---------------------------------------------------------------- 8
dict(
 slug="f7-08-moonshot",
 shot=dict(url="https://x.com/kidpakerot/status/2126451146709729301",
           box="hit 1.4m views on our launch video in 72hrs",
           arrows=["cross $70k on kickstarter in 7 days", "find our first 10 customers on X"]),
 cta_asset="F2-04 30 Grok Bot jobs swipe",
 cta_open="The 30 bot jobs are in the reply below.",
 post="""Moonshot, a YC S26 startup, says its marketing runs on Grok Bot.

1.4M views on its launch video in 72 hours. $70K on Kickstarter in 7 days.

and its first 10 customers came from X.

here's what they shared about the setup:

/1 They ran three accounts, not one

-> three Ultra accounts, rotated all week.

-> one company, several bots working in parallel.

/2 They used bots to launch, not to post randomly

-> the launch video hit 1.4M views in 72 hours.

-> the launch was the moment everything else pointed at.

/3 They turned attention into a waitlist

-> the bots helped handle a 1,000+ person Kickstarter waitlist.

-> Kickstarter crossed $70K in 7 days.

/4 They scaled ad creative

-> 800+ Meta ads created and run with the bots' help.

-> volume testing that a small team couldn't do by hand.

/5 They found customers in public

-> the first 10 customers came from X.

-> not from ads. from posting and talking to people.

my read:

this lines up with what Elon posted on 27 Nov: bots with specialised roles, like a human company, with a manager bot on top.

but notice what's missing from the list. there's no "the bots replied to people for us". the first 10 customers came from conversations.

in my review of 26 founders growing with Grok Bot, 18 approve every post and 15 make handwritten replies the core of the plan.

bots handle the volume work: ad variants, waitlists, tracking, research. the founder handles the relationships.

that's the setup I'd copy in 2027.

caveat: this is one founder's short public summary. the numbers are self-reported.

if you want the 30 Grok Bot jobs I'd give a B2B content team (and the 5 I never would),

reply "BOTS\""""),
# ---------------------------------------------------------------- 9
dict(
 slug="f7-09-search-console",
 shot=dict(url="https://winbuzzer.com/2026/12/03/google-lets-publishers-track-clicks-from-ai-search-xcxwbn/",
           box="Google has started showing publishers how many clicks their sites get from AI-generated search answers",
           arrows=["December 1 in Search Console"]),
 cta_asset="F2-09 2027 metrics swipe",
 cta_open="The metrics I'd report in 2027 are in the reply below.",
 post="""Google just started showing how many clicks your site gets from AI Overviews and AI Mode.

for two years we've guessed. since 1 December it's in Search Console, worldwide.

here's what's in the new report, what's missing, and what to do with it:

/1 Clicks and CTR, next to impressions

-> the AI reports used to show how often your links appeared in AI answers.

-> clicks from those links were buried inside the normal Search totals.

-> now you get clicks, impressions and click-through rate for AI answers on their own.

/2 Query groups are coming next

-> in the weeks after 1 Dec, Google is rolling out query groups.

-> they show the topics people asked about when your site showed up in an AI answer.

-> groups with 100+ impressions also show impression share, in broad ranges.

/3 It covers more than your website

-> you can see AI search performance for verified accounts on YouTube, Instagram, TikTok and X.

-> one dashboard brings a brand's sites and accounts together.

/4 Google's own claim

-> nearly a third of AI search clicks go to sites the user hadn't visited through Search in the previous year.

-> treat that as Google's number, not yours. check your own.

/5 What's still missing

-> AI Overviews and AI Mode are grouped together, not split.

-> no prompt-level data. query groups are topics, not the exact questions.

-> nothing about ChatGPT, Gemini app, Perplexity or Claude. Google only shows Google.

what I'd do this week:

-> pull AI clicks and CTR by page. find the pages that get shown a lot and clicked rarely.

-> rewrite their first two sentences as a plain answer to the question.

-> put AI clicks next to blue-link clicks in your monthly report, as two lines.

-> when query groups land, use them as your content map.

in 2027 this becomes the baseline every SEO report starts with. better to have three months of history by the time your CEO asks.

if you want the 25 metrics I'd report in 2027 (and the 10 I'd retire),

reply "METRICS\""""),
# ---------------------------------------------------------------- 10
dict(
 slug="f7-10-x-algorithm",
 shot=dict(url="https://espressio.ai/blog/x-algorithm/",
           box="this is incorrect because the weights apply to the predicted probabilities rather than raw counts",
           arrows=["0.0 from 13 to 17 Nov", "28x"]),
 cta_asset="F1-03 How to win on X doc",
 cta_open="The full X playbook doc is in the reply below.",
 post="""X put the code that ranks your For You feed on GitHub.

most people are reading it wrong.

most guides still quote Twitter's 2023 weights (reply 13.5, report -369). those come from an older system. the current weights are different, and they don't mean what most people think.

here's what the current code actually says:

/1 Your post gets a score from about 20 predicted actions

-> a model predicts how likely each viewer is to like, reply, repost, quote, share, follow, mute or report.

-> each prediction is multiplied by a weight and added up.

-> that sum decides if, and where, your post shows in their feed.

/2 The weights, relative to a like (0.708)

-> reply, quote, DM share: ~7.1x.

-> follow: 5.6x. repost: only 1.4x.

-> a reply on an original post from someone you both follow: 28x.

-> copying the link: 28x.

/3 The weights apply to predictions, not counts

-> X's own code comment says reading "one report cancels 468 likes" is wrong, "because the weights apply to the predicted probabilities rather than raw counts".

-> a mutual's reply isn't worth 28 likes. it's weighted high because it's rare.

-> so you can't game it with volume. you have to make the rare action likely.

/4 Negatives weigh much more

-> report: -330x. mute: -83x. "not interested": -75x. block: -44x.

-> bookmarks have no weight at all.

/5 Time and reach limits

-> posts older than 48 hours are dropped before scoring.

-> posts from accounts the viewer doesn't follow are multiplied by 0.75.

-> accounts with 50K followers or fewer can get one fresh post lifted to ~16th place while it's under 2 hours old and under 200 views.

/6 The weights change, in public

-> X set copy-link to 0 on 13 Nov and put it back to 20 on 18 Nov.

-> a "Grok analyze" action was added on 4 Nov, at weight 0.

what I'm doing with this going into 2027:

-> every post ends with a question I actually want answered.

-> I build mutuals in my niche on purpose.

-> I write things people paste into Slack: data, checklists, frameworks.

-> I stay for the first two hours after posting.

-> I re-check the repo every Monday.

if you want my full "how to win on X in 2027" doc, built from the code,

reply "X\""""),
]
