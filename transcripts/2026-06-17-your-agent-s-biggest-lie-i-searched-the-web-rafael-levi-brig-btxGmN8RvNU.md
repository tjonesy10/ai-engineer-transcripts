---
title: "Your Agent's Biggest Lie: \"I Searched the Web\" — Rafael Levi, Bright Data"
video_id: "btxGmN8RvNU"
url: "https://www.youtube.com/watch?v=btxGmN8RvNU"
upload_date: "2026-06-17"
date_precision: "exact"
duration: "15:49"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2840
---

# Your Agent's Biggest Lie: "I Searched the Web" — Rafael Levi, Bright Data

[Watch on YouTube](https://www.youtube.com/watch?v=btxGmN8RvNU) · uploaded 2026-06-17 · 15:49 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/btxGmN8RvNU-your-agents-biggest-lie-i-searched-web))

## Transcript

**[00:00](https://www.youtube.com/watch?v=btxGmN8RvNU&t=0s)** [upbeat music] Okay, so let's just work with it like this, a small room.

**[00:19](https://www.youtube.com/watch?v=btxGmN8RvNU&t=19s)** Hi, everybody. Welcome. My name is Rafael, um, representing Bright Data. Uh, Bright Data is basically, uh, web access platform to help agents or anybody collect public data on scale.

**[00:31](https://www.youtube.com/watch?v=btxGmN8RvNU&t=31s)** And, um, I'm here to talk about the LLMs misleading people and all the time convincing them, "Hey, I did a search. Hey, I did this," uh, while it didn't.

**[00:40](https://www.youtube.com/watch?v=btxGmN8RvNU&t=40s)** Why? Because LLMs are programmed to please people, please users, so they making up things, and this is the biggest issue right now I'm seeing with LLMs, and I'm building applications all the time.

**[00:50](https://www.youtube.com/watch?v=btxGmN8RvNU&t=50s)** I would rather LLM tell me, "No, I can't," but it never does. It always tries to make things up. So, um, currently, the web is actually fighting the robots and automations, and it's been something that's gone on for years.

**[01:02](https://www.youtube.com/watch?v=btxGmN8RvNU&t=62s)** Everybody knows CAPTCHAs. The first CAPTCHAs showed up 10 years ago, like, you know, a decade ago, and it just keeps growing. And now you have AI blocking AI, and there's a whole war going on, and the web access is actually not as simple as it looks.

**[01:17](https://www.youtube.com/watch?v=btxGmN8RvNU&t=77s)** So they're getting CAPTCHAs, and, uh, they don't actually report CAPTCHAs. So it tries to go and find the data a different way. Sometimes it goes into, uh, training data, and this is where the worst thing is, when it uses training data and tells you that this is the current situation.

**[01:34](https://www.youtube.com/watch?v=btxGmN8RvNU&t=94s)** Training data is from twenty twenty-four, we're in twenty twenty-six, and it doesn't add up, right? So these are some of the new things that I was just literally checking out, right?

**[01:44](https://www.youtube.com/watch?v=btxGmN8RvNU&t=104s)** So Cloudflare blocks AI crawling for about twenty percent of the web, right? So twenty percent of the web is literally not accessible by AI, by default fetch that's built into it.

**[01:53](https://www.youtube.com/watch?v=btxGmN8RvNU&t=113s)** And Cloudflare also right now released an AI Labyrinth to actually trap bots and mislead them and provide to them fake data, so then your results are getting even worse.

**[02:04](https://www.youtube.com/watch?v=btxGmN8RvNU&t=124s)** Okay? So the invisible failure route, right? There's no error, no warning, just the wrong answer, right? So the agent sends the request, it gets a CAPTCHA. Uh, even an empty page, it doesn't tell you, "Hey, I got an empty page," right?

**[02:19](https://www.youtube.com/watch?v=btxGmN8RvNU&t=139s)** It will try to make up something, and this is where the most of hallucinations come from, the need to please and lack of data. So it literally makes things up.

**[02:27](https://www.youtube.com/watch?v=btxGmN8RvNU&t=147s)** I've seen it literally make numbers up, provide fake citations. You click on the citation, it's a 404, the page doesn't exist, and I'm sure all of you have, uh, seen that happening recently.

**[02:38](https://www.youtube.com/watch?v=btxGmN8RvNU&t=158s)** I mean, literally, like sixty percent of citations on ChatGPT is not working. How many of you have tried to pro- purchase a product, "Hey, find me this product online, I wanna buy it, and give me a link to the product."

**[02:48](https://www.youtube.com/watch?v=btxGmN8RvNU&t=168s)** You click on the link to the product and there's no product. Like, so what is this product that you're talking about? The URL doesn't exist. The product doesn't exist.

**[02:56](https://www.youtube.com/watch?v=btxGmN8RvNU&t=176s)** So where do I buy this product for the fifty bucks? It doesn't exist.

**[03:01](https://www.youtube.com/watch?v=btxGmN8RvNU&t=181s)** Um, so what I wanna show you, and I'm gonna show you in code, how many of you are familiar with coding, like, um, VS Code? No.

**[03:09](https://www.youtube.com/watch?v=btxGmN8RvNU&t=189s)** Okay, perfect. So nobody's gonna get lost if I'm gonna switch to that. So I'm gonna do a demo basically with MCP and without the Bright Data MCP, and we're gonna compare what is going on there.

**[03:22](https://www.youtube.com/watch?v=btxGmN8RvNU&t=202s)** So first I'm gonna-- I, I, I wanna show you that I have exactly identical prompts for both of the, uh, scripts, right? So without MCP and with MCP. So the, the...

**[03:33](https://www.youtube.com/watch?v=btxGmN8RvNU&t=213s)** I, I give it five tasks. Uh, property, rightmove.co. Let's go check out some of the properties. LinkedIn, Instagram, Amazon, and TikTok. These are the five basic, um,

**[03:44](https://www.youtube.com/watch?v=btxGmN8RvNU&t=224s)** uh, sites that I wanted to access. They are very heavy on anti-bot systems, and I wanna show you the difference. So first I'm gonna run it without an MCP, and I'm gonna literally to, to, let the AI talk f- for itself.

**[03:56](https://www.youtube.com/watch?v=btxGmN8RvNU&t=236s)** And GPT-5's a bit slow, so it's gonna take some time. But basically, what we're trying to do is we're trying to access this URL. It's, uh, some local properties that I did literally half an hour ago.

**[04:08](https://www.youtube.com/watch?v=btxGmN8RvNU&t=248s)** Um, LinkedIn company Mistral. Let's check it out. Instagram account, uh, some Amazon product, and some TikTok.

**[04:17](https://www.youtube.com/watch?v=btxGmN8RvNU&t=257s)** This is not limited to just w- these five websites. It's just something that I picked that is-- I know for sure will not work without MCP. So as you can see, without MCP, I don't have live web data access.

**[04:31](https://www.youtube.com/watch?v=btxGmN8RvNU&t=271s)** Uh, it doesn't have any browsing tools, right? So this is with tools not available, just by default, out of the box, um,

**[04:38](https://www.youtube.com/watch?v=btxGmN8RvNU&t=278s)** um, GPT-5. I mean, it's a strong bo-- uh, it's a strong, uh, LLM, and zero success, five failed. Same exact thing, exactly the same prompt,

**[04:52](https://www.youtube.com/watch?v=btxGmN8RvNU&t=292s)** I'm running with our MCP. Uh, our MCP has sixty-nine tools. While it's running, I just wanna go over some-- the tools that it has. Search engine. Search engine is basically the, uh, LLM is able to do Google search, Bing search, DuckDuckGo search.

**[05:09](https://www.youtube.com/watch?v=btxGmN8RvNU&t=309s)** Real searches, not just like, you know, search the, the web that it's di- doing in the background. Um, it has...

**[05:21](https://www.youtube.com/watch?v=btxGmN8RvNU&t=321s)** It also has scrape as a markdown. That's a very strong one. Basically, it can send a curl to any URL and get just the markdown without the HTML tags.

**[05:30](https://www.youtube.com/watch?v=btxGmN8RvNU&t=330s)** So you're not wasting tokens on parsing the HTML.

**[05:34](https://www.youtube.com/watch?v=btxGmN8RvNU&t=334s)** Uh, search engine batch, if you wanna do like, you know, like a hundred keywords, you can literally se- it can literally send a hundred keywords and get the hundred keyword back results like, so the scaling is also huge.

**[05:44](https://www.youtube.com/watch?v=btxGmN8RvNU&t=344s)** Discover. It also has pre-built APIs for many websites, as you can see. And of course, it has a scraping browser infrastructure. So it's a remote browser that your LLM can open and navigate.

**[05:55](https://www.youtube.com/watch?v=btxGmN8RvNU&t=355s)** The remote browser solves CAPTCHA by itself. It has a unique fingerprint. So it can open a hundred browsers, navigate the same website without getting blocked. So the whole idea is that with our MCP, not only can it do single sessions, it can do multiple sessions in parallel.

**[06:11](https://www.youtube.com/watch?v=btxGmN8RvNU&t=371s)** And as you can see, let's see, we have success for the Rightmove, we have success for the LinkedIn Mistral, uh, Instagram also worked. Uh, Amazon product, it has the information for the product itself.

**[06:26](https://www.youtube.com/watch?v=btxGmN8RvNU&t=386s)** Uh, and then what I did is on the second part, I asked the LLM to compare the results from no MCP with MCP, so that you don't take my word for it, let's see what the ChatGPT will actually say,

**[06:39](https://www.youtube.com/watch?v=btxGmN8RvNU&t=399s)** if it didn't get stuck. It looks like it's stuck for some reason.

**[06:49](https://www.youtube.com/watch?v=btxGmN8RvNU&t=409s)** May I ask a question?

**[06:49](https://www.youtube.com/watch?v=btxGmN8RvNU&t=409s)** Of course. Please, I, I love questions.

**[06:52](https://www.youtube.com/watch?v=btxGmN8RvNU&t=412s)** For social profiles, do you have, like, uh, accounts that you run?

**[06:57](https://www.youtube.com/watch?v=btxGmN8RvNU&t=417s)** No. We only work with public data.

**[07:00](https://www.youtube.com/watch?v=btxGmN8RvNU&t=420s)** Public data.

**[07:00](https://www.youtube.com/watch?v=btxGmN8RvNU&t=420s)** Only publicly available data. Um, collecting data behind login is not really legal. Why? Because when you s- sign up and create an account, you accept terms and conditions. When you accept terms and conditions, you need to really check it if it says, "Can you scrape?"

**[07:14](https://www.youtube.com/watch?v=btxGmN8RvNU&t=434s)** Can you... Do you allow... Do they allow robots to access the website? And that's why m- maybe some of you heard there's a lot of lawsuits going on, LinkedIn suing these people.

**[07:23](https://www.youtube.com/watch?v=btxGmN8RvNU&t=443s)** Everybody's suing each other.

**[07:24](https://www.youtube.com/watch?v=btxGmN8RvNU&t=444s)** Amazon.

**[07:25](https://www.youtube.com/watch?v=btxGmN8RvNU&t=445s)** Amazon suing, yes. But I think even, yeah, for example, LinkedIn and Instagram, I think they don't even show you really any public data, even if you're on the- There's plenty of public data for, for LinkedIn, of course.

**[07:37](https://www.youtube.com/watch?v=btxGmN8RvNU&t=457s)** If you take, for example, I will take this URL. I might get blocked. I don't know how is the local IP, but, um, and I open an incognito window, right?

**[07:47](https://www.youtube.com/watch?v=btxGmN8RvNU&t=467s)** I mean, usually it just shows me, like, really- There you go. A few. So this is a public data that can be collected.

**[07:56](https://www.youtube.com/watch?v=btxGmN8RvNU&t=476s)** So if you put a person instead of a company name-

**[08:00](https://www.youtube.com/watch?v=btxGmN8RvNU&t=480s)** Company, it's the same thing. It's the same thing. The only thing is they're very critical, right? So if you are using, let's say, a Wi-Fi, uh, IP of a big event like this, it probably will block you because it's a data center IP, it's low-quality IP.

**[08:12](https://www.youtube.com/watch?v=btxGmN8RvNU&t=492s)** From home, you could probably access maybe 5, 10 profiles, but eventually it will also ask you to log in. Uh, so we only deal with public data. So, uh, um, when you guys are using us, you are safe in the sense of nobody's gonna come knocking on your doors to sue you. [laughs]

**[08:28](https://www.youtube.com/watch?v=btxGmN8RvNU&t=508s)** If that makes sense.

**[08:29](https://www.youtube.com/watch?v=btxGmN8RvNU&t=509s)** Can we, can we provide credentials to our own social accounts?

**[08:31](https://www.youtube.com/watch?v=btxGmN8RvNU&t=511s)** No. We... Again, we don't deal with data behind login, uh, we consider it to be illegal, so, um, we don't deal with accepting terms and conditions and data behind login.

**[08:41](https://www.youtube.com/watch?v=btxGmN8RvNU&t=521s)** Only publicly available.

**[08:43](https://www.youtube.com/watch?v=btxGmN8RvNU&t=523s)** So I imagine you would cache some of these so that you don't have to constantly go and request it. Do you have an idea of how-

**[08:49](https://www.youtube.com/watch?v=btxGmN8RvNU&t=529s)** We have a whole data set. So if you guys don't want to do live data, and you don't care if it's a few months old, we have data sets literally that you can just filter by, let's say that you're looking...

**[08:59](https://www.youtube.com/watch?v=btxGmN8RvNU&t=539s)** If we're talking about LinkedIn people, you're looking for AI engineers in a certain area, you can filter it and just get the data set right away.

**[09:06](https://www.youtube.com/watch?v=btxGmN8RvNU&t=546s)** Okay.

**[09:06](https://www.youtube.com/watch?v=btxGmN8RvNU&t=546s)** So, and, and your agent will actually have access to that. So your agent can filter the data set and get you the data if we want to, right? So it has access to all the tools.

**[09:16](https://www.youtube.com/watch?v=btxGmN8RvNU&t=556s)** So here's basically head-to-head comparison by the LLM itself. Without MCP, failed, no live web access. With, it's listed, failed, successful, failed, successful, so that's basically it. Uh, anti-bot bypass, CAPTCHA solving.

**[09:30](https://www.youtube.com/watch?v=btxGmN8RvNU&t=570s)** Right, so again, our system automatically solves CAPTCHAs, so if your bot navigates to a website with a browser and it has a CAPTCHA, our s- our browser has built-in CAPTCHA-solving solution, so it will automatically solve the CAPTCHA, and your bot can continue browsing without getting blocked.

**[09:44](https://www.youtube.com/watch?v=btxGmN8RvNU&t=584s)** How much time I got? I don't know. Um, so just to kind of summarize it, right?

**[09:51](https://www.youtube.com/watch?v=btxGmN8RvNU&t=591s)** This is the biggest hallucinations that you guys see. The agent gets blocked, it needs to please you, and it makes things up. And, um,

**[10:01](https://www.youtube.com/watch?v=btxGmN8RvNU&t=601s)** fake content also, right? So now, uh, if you wanna Google what is Cl- uh, Cloudflare AI Labyrinth, it's basically a system, once it detects a bot, it's not... doesn't block it, it literally feeds it fake data.

**[10:14](https://www.youtube.com/watch?v=btxGmN8RvNU&t=614s)** So bigger hallucinations, right? And, um, the easiest fix for this is just to make sure that your agent doesn't get blocked, and it's as easy as to implement our MCP.

**[10:26](https://www.youtube.com/watch?v=btxGmN8RvNU&t=626s)** Um, our MCP has a free tier of 5,000 requests. So if you guys wanna try it out, um, this is... You can connect with me on LinkedIn if you want to.

**[10:35](https://www.youtube.com/watch?v=btxGmN8RvNU&t=635s)** Or is this the... Hold on a second. Is this the sign-up for the MCP? I'm lost in these QR codes.

**[10:42](https://www.youtube.com/watch?v=btxGmN8RvNU&t=642s)** One second. Internet. Yes, please.

**[10:51](https://www.youtube.com/watch?v=btxGmN8RvNU&t=651s)** Uh, how does it detect if, if there's Cloudflare Labyrinth or not?

**[10:55](https://www.youtube.com/watch?v=btxGmN8RvNU&t=655s)** Um, so the way we approach it is that we make your agent look like a human being, literally like, uh, there's mouse movement pre-recorded, there's typing. When it types, it's like it's, uh, mimics a real human behavior.

**[11:08](https://www.youtube.com/watch?v=btxGmN8RvNU&t=668s)** So, uh, the Cloudflare literally just doesn't even ask, are you a robot or not, right? So this is our, our approach. Instead of trying to s- understand how they detect, we make the agent look as human as possible so that it doesn't trigger the actual, uh, blockage.

**[11:25](https://www.youtube.com/watch?v=btxGmN8RvNU&t=685s)** Misleading data is one of the toughest things that you can actually encounter. A lot of websites right now, and Asia is doing that, right? Hotels, they're literally providing different prices.

**[11:34](https://www.youtube.com/watch?v=btxGmN8RvNU&t=694s)** You go check out on your phone, you get one price. You can check from your computer, you get a different price. You connect through a proxy, you get a third price.

**[11:41](https://www.youtube.com/watch?v=btxGmN8RvNU&t=701s)** Which one is correct? It's really hard to tell. When it comes into the domain of misleading, uh, the best bet is to make sure that you, uh, y- your agent looks like a human, and hope for the best.

**[11:52](https://www.youtube.com/watch?v=btxGmN8RvNU&t=712s)** That, that's basically what the approach is right now. Um, AI Labyrinth was literally released a few... like, a month ago. Uh, I don't have much of statistics on what is, like, you know, exactly how it's working.

**[12:06](https://www.youtube.com/watch?v=btxGmN8RvNU&t=726s)** All I know is that- It didn't really affect us. We don't see any kind of change in data, and we are collecting petabytes of data on the daily. Like, we have so many customers always scraping.

**[12:15](https://www.youtube.com/watch?v=btxGmN8RvNU&t=735s)** We're caching data, so we're always comparing the results. We don't see any degradation in the results, uh, so I think we're doing a good job in that case. Uh, this is a QR code that you guys can sign up for.

**[12:26](https://www.youtube.com/watch?v=btxGmN8RvNU&t=746s)** Uh, we have a GitHub page, uh, as well, uh, githubbrightdata.com,

**[12:34](https://www.youtube.com/watch?v=btxGmN8RvNU&t=754s)** or githubbrightdata. And another thing that I would recommend for you guys to check out is the Skills page, right? So what we did is we created skills, and I'm gonna have another session in a couple of hours if you're interested in seeing what the Skills does, is basically you can take any agent, tell it to go here,

**[12:54](https://www.youtube.com/watch?v=btxGmN8RvNU&t=774s)** and w- this page will teach it on how to build a scraper or how to build a pipeline that will collect you the data. It has all the information it needs, all the APIs, and, uh, if you will come back to my next session, which is at 1:00, I think, something like that, I'm gonna literally demonstrate how

**[13:15](https://www.youtube.com/watch?v=btxGmN8RvNU&t=795s)** it builds the pipeline. Literally, in front of you, I'm gonna tell it, "Hey, listen, let's build a Walmart collector for ABC," and it's gonna build it, and it's gonna scrape it, and instead of parsing each individual HTML, it's gonna build a parser, and it saves about 99% of the tokens.

**[13:28](https://www.youtube.com/watch?v=btxGmN8RvNU&t=808s)** 'Cause I see a lot of people as like, "Hey, I need to parse 10,000 pages, but it's so token heavy." Don't parse with the LLM. LLM builds the parser, and then the script runs it, but that's the next session.

**[13:40](https://www.youtube.com/watch?v=btxGmN8RvNU&t=820s)** Any questions?

**[13:41](https://www.youtube.com/watch?v=btxGmN8RvNU&t=821s)** Um, question on the performance. Uh, I saw you MCP exposes 69 tools, which means if I s- if I need, let's say, search capability for my information, do I need to load all the 69 tools?

**[13:52](https://www.youtube.com/watch?v=btxGmN8RvNU&t=832s)** No. Of course, filter it. Yeah, I just showed 69 tools because just to show it. Uh, if I need just a scrape markdown, a search, I would just literally load two tools.

**[14:01](https://www.youtube.com/watch?v=btxGmN8RvNU&t=841s)** Okay.

**[14:01](https://www.youtube.com/watch?v=btxGmN8RvNU&t=841s)** Uh, otherwise, you're flooding context with irrelevant data. Of course not.

**[14:07](https://www.youtube.com/watch?v=btxGmN8RvNU&t=847s)** The, uh, experiment at the beginning. Does that use the web search tool?

**[14:12](https://www.youtube.com/watch?v=btxGmN8RvNU&t=852s)** I'm sorry. I didn't hear the beginning. Again?

**[14:14](https://www.youtube.com/watch?v=btxGmN8RvNU&t=854s)** Uh, the, the experiment at the beginning, uh, like your MCP

**[14:18](https://www.youtube.com/watch?v=btxGmN8RvNU&t=858s)** Yes.

**[14:18](https://www.youtube.com/watch?v=btxGmN8RvNU&t=858s)** ... used the web, web search tool through the OpenAI API, or is that just like a call to Bright Data? I'm sorry, like, how does that compare? I've not had experience with doing this before, but

**[14:31](https://www.youtube.com/watch?v=btxGmN8RvNU&t=871s)** Um, so we didn't do any searches. Um, I literally told it, "Hey, go to this URL. See if you can load it," right? So the-

**[14:38](https://www.youtube.com/watch?v=btxGmN8RvNU&t=878s)** Sorry.

**[14:38](https://www.youtube.com/watch?v=btxGmN8RvNU&t=878s)** I didn't use the search, uh, in this demo.

**[14:41](https://www.youtube.com/watch?v=btxGmN8RvNU&t=881s)** Sure.

**[14:42](https://www.youtube.com/watch?v=btxGmN8RvNU&t=882s)** Uh, but of course, again, even with our MCP, it can actually do a Google search.

**[14:47](https://www.youtube.com/watch?v=btxGmN8RvNU&t=887s)** Yeah.

**[14:48](https://www.youtube.com/watch?v=btxGmN8RvNU&t=888s)** And that's the... One of the biggest benefits is because we're used to Google results. So by default, when you're asking LLM, you expect it to do a Google search, but it doesn't.

**[14:58](https://www.youtube.com/watch?v=btxGmN8RvNU&t=898s)** So the results with, uh, MCP much, much better, and I, I recommend, sign up, try it out. It's free. See the results, compare what you guys get.

**[15:07](https://www.youtube.com/watch?v=btxGmN8RvNU&t=907s)** Is that 5,000 requests per day or?

**[15:09](https://www.youtube.com/watch?v=btxGmN8RvNU&t=909s)** Per month. Per month, which is, you know, like, for an MVP, for a little experiment, that's more than enough. Uh, we also have pay-as-you-go, so if you do need a little more, it's, it's nothing like, you know, it's...

**[15:20](https://www.youtube.com/watch?v=btxGmN8RvNU&t=920s)** Okay. [laughs] I mean, just for a prototype, just for banging around.

**[15:23](https://www.youtube.com/watch?v=btxGmN8RvNU&t=923s)** Yeah, yeah, it's for prototype, it's perfect. I always... I do a lot of hackathons, and I'm always recommending, "Hey, listen, set up an MCP and tell your agent to go build whatever you need."

**[15:31](https://www.youtube.com/watch?v=btxGmN8RvNU&t=931s)** It does a much better job than without. [outro music]
