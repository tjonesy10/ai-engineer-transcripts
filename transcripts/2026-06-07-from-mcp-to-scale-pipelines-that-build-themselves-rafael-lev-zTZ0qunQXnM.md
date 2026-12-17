---
title: "From MCP to Scale: Pipelines That Build Themselves — Rafael Levi, Bright Data"
video_id: "zTZ0qunQXnM"
url: "https://www.youtube.com/watch?v=zTZ0qunQXnM"
upload_date: "2026-06-07"
date_precision: "exact"
duration: "25:26"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3969
---

# From MCP to Scale: Pipelines That Build Themselves — Rafael Levi, Bright Data

[Watch on YouTube](https://www.youtube.com/watch?v=zTZ0qunQXnM) · uploaded 2026-06-07 · 25:26 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/zTZ0qunQXnM-from-mcp-scale-pipelines-that-build-themselves))

## Transcript

**[00:00](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=0s)** [upbeat music] All righty, let's dive into it.

**[00:17](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=17s)** So, uh, in the previous session, I, I don't know how many of you were here, but I talked about how MCP gives access to LLMs to websites that are behind, uh, CAPTCHA, bot detection systems, and so on.

**[00:30](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=30s)** And in this session, I wanna talk about, um, how do you actually collect data on scales with LLM? Because a lot of times I'm seeing on Reddit and other social media is like, "Oh, I need to scan ten thousand products," but that's so many tokens if I need to parse everything with LLM.

**[00:44](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=44s)** So obviously you don't do that, right? So

**[00:49](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=49s)** the whole session is how do you build pipelines, right? With LLM. Instead of telling, "Hey, LLM, can you go and, uh, parse this for me?" Build a scraper that's gonna parse it for me, and I will demonstrate how easy it is, uh, with our skills, right?

**[01:03](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=63s)** So Bright Data has skill sets that actually teaches your LLM on how to build a pipeline. With our MCP, it can actually extract HTML so that it knows what are the selectors that it needs to parse, and so on.

**[01:16](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=76s)** So, um, the scrape tax, right? Write the scraper. Uh, I don't know, how many of you actually wrote scrapers before?

**[01:25](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=85s)** Okay, so you know the headache when all of a sudden things are missing, data is missing, you gotta wake up. I don't know if you guys did it for clients, and clients are like, "Oh, my God, there's no..."

**[01:33](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=93s)** So basically that's what used to be. You write a scraper, and you maintain it. As a matter of fact, sometimes you maintain it more than it, it takes, it takes you to write it, right?

**[01:41](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=101s)** So everything, especially if the website is constantly changing or its selectors, or if it's a React website, it gets really complicated, right? So an agent, it, it, it solves all that headache, right?

**[01:54](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=114s)** It can explore with our MCP. It understands what the data is needed. It writes the scraper, and actually runs it and executes it and maintains it. As a matter of fact, I do collections on a daily basis, and I have every thirty minutes, I have an LLM clients pool, uh, spools up.

**[02:09](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=129s)** It checks what the data is collected, make sure that everything is fine. Everything's fine, it shuts down. If, for example, there's a, um, always set a validation for data, right?

**[02:18](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=138s)** Let's say a data point is, uh, missing some-something, your agent fixes it, five minutes. You don't have to wake up in the middle of the night.

**[02:27](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=147s)** Uh, so let me demonstrate. So for this demo, I wanna use Claude Code. I don't know how many of you use Claude, if you're using Codex or whatever it is.

**[02:37](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=157s)** I prefer Claude Code. I like how it...

**[02:40](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=160s)** I like it. It does a great job. So the way that you build scrapers now, and it's ridiculous because, you know, back in the day it took weeks to set it up.

**[02:49](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=169s)** We created a Bright Data, like GitHub page, right? brightdata/skills. Here, basically, your agent has everything that it might need, okay? Um, scrape builders, best practices, how to... E-everything. Everything that it needs in order to build a scraper.

**[03:05](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=185s)** And what I wanna show is, uh, first of all, uh, let's...

**[03:11](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=191s)** I'm gonna start simple. Go to build me a scraper, and I wanted to record it because I thought it was gonna take a long time, but now it takes literally like three minutes.

**[03:21](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=201s)** Build me a scraper, uh, two inputs, keyword search, max pages for walmart.com. Everybody's familiar with Walmart. Walmart has a very aggressive anti-bot systems. Anybody try to scrape it, um, it just doesn't work.

**[03:40](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=220s)** But through Bright Data- The website name is wrong. I think the volume, it might be remote. It will figure it out, but you're, you're right. Let's just correct that.

**[03:54](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=234s)** walmart.com. Um, run a search for headphones. Collect three pages.

**[04:08](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=248s)** Uh, so what it's gonna do right now, it's gonna go to our GitHub. It's gonna get all the skill set that it needs, how to build scrapers. Then it's gonna go, uh, with the MCP that's already connected to the Claude.

**[04:18](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=258s)** It's gonna extract the HTML from the page. Uh, it's gonna find all the selectors that it needs, and it's gonna build you a scraper. And, uh,

**[04:29](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=269s)** so right now you can see a scrape_as_markdown is basically extracting the, the, the, the text, right? So for the skills, we don't need the HTML, we just need the text.

**[04:38](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=278s)** Uh, scrape_as_markdown is a part of the MCP, of Bright Data MCP. Uh, Bri-- Uh, the MCP has five thousand requests for free, so if anybody wants to try it, you guys can try it for free.

**[04:48](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=288s)** Um, you will need to just open an account with Bright Data, which it doesn't cost you anything. And

**[04:58](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=298s)** let it do its thing. So why is this better than having an LLM parse every single page, every HTML? It's... I'm, I'm literally, afterwards I'm gonna ask it to tell you how many, how much tokens it saves.

**[05:12](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=312s)** So for the three pages, I've done this before, it saves about a million tokens just to, from building the scraper, uh, and using a script to parse the HTML.

**[05:23](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=323s)** And, um, even if you are not doing any scraping for production, but let's say that you wanna find the be-best headphones for the money, right? It used to be you go to Google, you go to some CNET where they, uh, compare everything.

**[05:38](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=338s)** But here you can use the we- the marketplace reviews. So I can tell it, like, "Hey, hey, um, scan the five pages. Find me the best, uh, reviewed headphones."

**[05:48](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=348s)** So it could be even useful for you as a personal, in, in a personal way, right? So instead of it getting blocked, it can actually find you things that you need on websites that are behind Cloudflare.

**[06:00](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=360s)** Oh, I forgot to delete the old one.

**[06:05](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=365s)** No, no. Stop, stop, stop. Hold on a second.

**[06:09](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=369s)** Delete the old scraper. Scr- scraper. I totally... I was testing it, and I totally forgot to clean up.

**[06:20](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=380s)** Uh, let's do a different website. Pick a website. What's a popular marketplace in, uh, that's aggressive in blocking in UK?

**[06:28](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=388s)** Amazon.

**[06:29](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=389s)** Amazon, it's, uh, not that aggressive. You'll be surprised. I can scrape it with data center IPs. What's a popular website that everybody uses here?

**[06:37](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=397s)** Very. Very.

**[06:39](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=399s)** Ve-

**[06:39](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=399s)** V-E-R-Y.com [door squeaking]

**[06:43](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=403s)** V- Very?

**[06:47](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=407s)** Very.

**[06:47](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=407s)** Like that?

**[06:49](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=409s)** [REDACTED:url]

**[06:50](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=410s)** Y.com?

**[06:50](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=410s)** Yeah.

**[06:53](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=413s)** Oh, that's UK?

**[06:55](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=415s)** Yeah.

**[06:55](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=415s)** Okay, perfect. So this way, I don't f- I don't wanna... Stop it. New session.

**[07:04](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=424s)** Uh, uh, uh, that's that. Let's do that.

**[07:11](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=431s)** Where's the new session? Oh, there it is.

**[07:20](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=440s)** Really? What is wrong with my paste? Okay.

**[07:34](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=454s)** Uh, it's clothing store?

**[07:36](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=456s)** Uh, it's general. Headphones, you name it.

**[07:38](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=458s)** Okay, so let's do headphones again, the same thing, right? So I don't know, I've never used this website. I've...

**[07:46](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=466s)** L- Clean test. No cheating. [laughs] Um, so, so what else does this give you? So again, market research.

**[08:01](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=481s)** Um, for example, I was looking for a new apartment, right? I was wanting to move a house. So with a Claude code, with Bright Data, I set up a listener, literally just telling, "Hey, listen, build me a scraper that will run every half an hour.

**[08:15](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=495s)** When in this area, there's a, a house, private house under this price, notify me." That's all I did. In a few days, I got a notification, and now I live there.

**[08:24](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=504s)** So these things are not only useful on a scale where, you know, oh, I need to scrape millions of records, but even for your personal use. It's so easy these days.

**[08:35](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=515s)** Claude Code does an amazing job, right? I know, uh, Codex does a great job as well, but I prefer Claude Code because, I don't know, it just, um, gives me less headache.

**[08:45](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=525s)** Codex sometimes takes me on a wild goose chase.

**[08:49](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=529s)** Um, how many of you have used vibe coding?

**[08:54](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=534s)** It's, it's amazing. Why not, right? Anybody can build anything now. Um,

**[09:00](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=540s)** so did you build it? I've got the structure, the search parameters, and with third version, let me build... Oh, okay, it's building a scraper. Um,

**[09:07](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=547s)** this used to take, I don't know, if f- you're having a good day, maybe a full day, maybe a day and a half, right? You need to go check out the selectors, figure it out.

**[09:16](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=556s)** It used to be interesting and fun, but you don't need to do that anymore. So what I'm sh- trying to show you guys is that

**[09:24](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=564s)** with our MCP, with our infrastructure, we have over 150 million IPs. Uh, with our unlocking technology, where we-- if the- if it needs to run a remote browser, so if you wanna...

**[09:37](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=577s)** It can actually write you a browser automation. Uh, the browsers are running on our system. So I can literally right now open a thousand browsers on this laptop that are running on our servers, and they can go do things, whatever you need it to.

**[09:50](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=590s)** So it already got 90 products. Okay, it just needs to fix the Unicode because it's in pounds.

**[10:05](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=605s)** Eh, uh-uh, uh-uh, almost done.

**[10:08](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=608s)** Can you also, um, go into details about the MCP, or is that-

**[10:12](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=612s)** Sure. I did it in a previous session, but while it's loading, let me tell you. So basically, the MCP gives you, uh, a agent 66 tools. Uh, some of them is basically, um, we have a system where it can send a cURL to any URL, and our system will literally get the HTML back.

**[10:28](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=628s)** It will solve a CAPTCHA if needed and send it with a token. It will, uh, it, it knows exactly what headers and cookies the website needs. So basically, it will make sure that the server thinks it's a browser and serve the HTML back.

**[10:39](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=639s)** So your agent can literally send cURLs, pull data without any questions. It can pull a full HTML. It can pull just a scrape_as_markdown. Markdown, it's, it's to save tokens, right?

**[10:49](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=649s)** You just want the text of the page. You don't care about the HTML tags.

**[10:54](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=654s)** It doesn't like the pound. Come on, you can do it.

**[11:00](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=660s)** Um, so that's number one. Second, we have about 500 different APIs pre-built for different domains. So instead of actually getting a Markdown, you can actually get a JSON of the product.

**[11:11](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=671s)** For example, for Amazon, we have pre-built API. You can listen... Uh, when you add your agent, it can be like, "Okay, go and check on Amazon something." It doesn't even need to build a scraper.

**[11:19](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=679s)** It can literally just send the, uh, the request and get the data back. Um, on top of that, remote browser infrastructure and, uh, anything that needs, uh, anything that your agent needs to access the web, it has, right?

**[11:33](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=693s)** So you don't get blocked. While this is running, I wanna show you, for example,

**[11:38](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=698s)** uh, tell... Wait, do Walmart, do a search for headphones without

**[11:48](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=708s)** MCP. What?... So I'm telling it, "Go to Walmart, do a search for headphones, and tell me what is the first result without the Bright Data MCP."

**[11:59](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=719s)** Uh, it's gonna do a fetch, which is gonna get blocked.

**[12:07](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=727s)** Product security verification screen. Robot or human, obviously, right? That's, that's the first thing.

**[12:13](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=733s)** Now do the same with Bri-- Um, oh my God.

**[12:27](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=747s)** So now it's using scrape_as_markdown. It's doing a search. It's only pulling the text. It's not pulling the HTML, just the text itself.

**[12:45](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=765s)** Always, when you do a live, it slows down. [laughs] The time is like [exhales]

**[12:51](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=771s)** It's more people clicking the bots than you.

**[12:55](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=775s)** Oh, actually it could be. It could be opening a browser and actually holding the button. You know, the Walmart has, like, one of those click and hold, and it needs to hold it for, like, thirty seconds, so it could be doing that right now.

**[13:05](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=785s)** So, uh- People are capturing right now. We, we have built a CAPTCHA-solving solution. Like, we literally have in-house... We have AI solving CAPTCHAs and

**[13:16](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=796s)** moving, clicking things, and like, wow, it's perfect. So it already got

**[13:22](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=802s)** first result, blue headphone. Uh, basically, there you go. It already has the results of the headphones without robot or human, with full product list and name. Uh, so we here already have output.

**[13:36](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=816s)** Tell me, if you were to do this manually, how ma- how much more tokens have you used? How many did you save? Let's just give it a breakdown, and this is probably the biggest issue, right?

**[13:53](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=833s)** Tokens is expensive. I'm going through millions and millions of tokens a day. I used to go more, but I, I optimized it. So, um, all of you are looking, how do we save money on LLM?

**[14:04](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=844s)** How do we waste less tokens of web access? And, um, Bright Data has the solution. Instead of parsing the full HTML, create a scraper. Uh, instead of using, um, you know...

**[14:15](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=855s)** Okay, it pulls the HTML and it extracts the data. It builds the scr-- uh, the parser.

**[14:22](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=862s)** But it's working very slow right now. I feel like everybody's vibe coding. So basically, here's the breakdown, right? What do we have here?

**[14:31](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=871s)** The big screens output [mumbling] parsing ninety products would...

**[14:37](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=877s)** Input tokens, output tokens, total save. So it's about a sixty-two percent save of tokens. This is not a high number. This website, I guess, uh, it has, uh, maybe a structured, um, HTML, I'm not sure.

**[14:55](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=895s)** But this is what I wanted to show you. And the best thing about it is that it will maintain it. If it breaks it, it will fix it. I can set up a loop, right?

**[15:03](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=903s)** So for example, in Claude, I can set a schedule. Every thirty minutes, you do and run and check something, and this is what we are giving you guys, okay?

**[15:10](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=910s)** With our MCP, your agent has access to all the web, uh, without getting blocked. No CAPTCHA will stop it. No robots, anti-bot systems will stop it, and, uh, you have no headaches of that.

**[15:23](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=923s)** I don't know how many of you have... You guys probably dealt with blocking, right? When you build a scraper, it gets a little complicated. So this kinda removes all the headache for it.

**[15:33](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=933s)** Um, any questions? Where is the code? Excuse me? The code, the code to generate the scraper, right? Uh, what is- Oh, I can... If you, you wanna see the code?

**[15:45](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=945s)** I mean, it's here. We have the scraper. Let's check it out.

**[16:03](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=963s)** So it's using API Web Unlocker. This is the same thing as a scrape_as_markdown with an MCP. It sends a simple request and gets the data back.

**[16:12](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=972s)** This is the parser that it built. I mean,

**[16:22](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=982s)** it looks pretty good. This is the, the schema that it built for the output.

**[16:28](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=988s)** It's doing a keyword search. It has the max page, right? So I asked for two inputs, the keyword search and how many pages to scrape.

**[16:38](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=998s)** And hold on. Let's see, let's see. We can run it through here as well. Where's the variables? API key, zone key. [humming]

**[16:52](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1012s)** Let's run it. Do another run on laptops. What are the two pages results? [clears throat]

**[17:04](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1024s)** And now you kinda control it. Like, you don't even need to run it, right? It will trigger it for you. It will maintain it for you. Um, you can create a script that will automatically do all of this.

**[17:14](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1034s)** I prefer the visual interface for dem-demonstration. Sometimes, you know, like, looking at our code, it's a little more complicated. But right now, basically, I can ask it any questions.

**[17:23](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1043s)** It will actually run the script, so it's not wasting tokens. To execute the script, maybe, like, sixty tokens, right, right now. So it's gonna literally get all this data for a hundred tokens, and then you can do whatever.

**[17:34](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1054s)** You can ask it questions about it, but now we're working with a JSON. A JSON is much more token efficient than any markdown or any other file, right?

**[17:44](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1064s)** Slow than usual. Can I ask, can you, can you do this on all-- with authorization site as well? Uh, no. We only talk, we only deal with public data.

**[17:58](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1078s)** So behind login, it's, um, it's private data. And, and, uh, just, you know, just a heads-up. If you create an account, you accept terms and conditions of the website.

**[18:08](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1088s)** Always check terms and conditions of the website. If they say, "Don't scrape," "Don't use robots," and you do, then that company can actually sue you, and this is happening, uh, you probably heard in the news all the time.

**[18:18](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1098s)** LinkedIn is suing them. Everybody's suing each other because- They, the data right now is like the new gold, the oil, right? Everybody's trying, like, "Oh, this is my data."

**[18:27](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1107s)** Elon Musk took over Twitter, locked it down. That's it. Literally, like, the, it used to be so open, and now it's all locked in. A few accounts that you can actually scrape.

**[18:36](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1116s)** So we're seeing this on every single level.

**[18:41](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1121s)** Very slow today. Um, so yes, also same thing. If you accept, uh, there's like a terms and ag- like, if you do a search and there's a checkpoint, I accept terms and conditions, always be careful with that.

**[18:52](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1132s)** So we only deal with public data, so nothing behind login. We don't accept terms and conditions, and we actually won a few lawsuits. We were sued by Meta. We were s-sued by Elon Musk a month after he took over, and, uh, the judge said it's very simple.

**[19:07](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1147s)** Public data is public data. It doesn't matter how you collect it, doesn't matter what you do with it, it's public. You know? It's like walking on the street, you write down the prices on the counter, and then you sell it to somebody.

**[19:18](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1158s)** It's public data. It's available. You can do whatever you want with it. Okay? So,

**[19:24](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1164s)** as usual, it gets stuck on a live demo, but

**[19:28](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1168s)** we can, we can run this manually. Oh, my God.

**[20:00](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1200s)** What the... I was setting a variable, it's doing this.

**[20:05](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1205s)** It's not gonna work. It's from that batch.

**[20:16](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1216s)** What am I missing? Still stuck? Oh, okay. It's done. Okay, so here we got, we got...

**[20:28](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1228s)** Let's see. How many tokens, how many tokens did you spend on getting the- these?

**[20:43](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1243s)** So even if you're not bui- building pipelines for any, um, you know, big companies, and you don't need to sc- for personal use, I always have the MCP connected.

**[20:51](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1251s)** I don't ask the, you know, LLM to go do. I always ask, build a script that can later on be used by it. It's using its own script to save the tokens.

**[21:10](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1270s)** Literally, like, we're talking about 1,000 tokens here. If, uh, you know, if, if it needs to s- go through the JSON, it's like 10,000 tokens. We're talking about, like, literally pennies compared to what it would be to actually scrape it.

**[21:22](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1282s)** Any more questions? How about this? Anybody has problems with actually getting data?

**[21:30](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1290s)** No, no question. Ev- everybody is like, "Oh, yeah, I'm not sharing my problems. I have no problems." And then they go home and like, "Oh, I do have a problem."

**[21:37](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1297s)** But in any case, listen, we have a booth. If you don't, if you wanna talk in private and you have questions about data or access or LLM, feel free.

**[21:45](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1305s)** I'm always willing to help. Um, we can connect on LinkedIn, by the way, guys, if you want. Let me just summarize a few things what we did here. So, um, self-healing pipeline.

**[21:56](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1316s)** When you have, when your agent actually has access to a blocked website and you're working... I mean, the MCP is mostly useful in about 20% of the, of the domains, right?

**[22:06](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1326s)** The ones that have Akamai, Datadome, Cloudflare, those heavy protected domains. They are the usually the most juiciest one, right? Like real estate or, uh, big e-commerce places. Uh, with our MCP, it has access to it.

**[22:19](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1339s)** If it has access to it, it can build a scraper. If it can build a scraper, it can maintain the scraper. This is basically the whole thing that I wanted to show you.

**[22:25](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1345s)** That in Bright Data, we have all the tools that your agent might need to explore, to build and maintain, uh, a pipeline, right? So if you wanna set up a listener for an apartment and you're looking to move into a cheaper place, or maybe you wanna book a table in a restaurant where it's always packed, and literally,

**[22:45](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1365s)** I, I, I have a listener right now waiting for two months already. Everybody's, like, booking right away. So as soon as a spot opens, it will automatically book a spot for me.

**[22:52](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1372s)** It can be very useful in just kinda like even, even the small things, personal things, right? I'm not talking about just enterprise scale, where I need to download a million records, okay?

**[23:01](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1381s)** But having access to all the websites, it's, it's, it's important. So apart from scraping, can you also do actions on the website? Yes. Of course. Fill a form. Fill up a form, submit it as well, yes.

**[23:15](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1395s)** The only thing you can't do is log in,

**[23:19](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1399s)** right? So if you have, um, let's say you need to perform a search, right? You cannot generate the URL, you need to click button. Let's say flights. You wanna check flights availability, Skyscanner or something like that, right?

**[23:30](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1410s)** The URL is usually a hash, and you can't, uh, do anything with it. So yes, LLM can spawn a browser, remote browser. Even if it's a geo-restricted site, it can be like, "Okay, I want IP from the United States."

**[23:41](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1421s)** So it's open a browser with the United States IP, and then it goes and clicks things, fills it up, and so on. The beauty of it is that our browser will mimic real human behavior.

**[23:50](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1430s)** So when your agent clicks, it's not a teleportation. There's a mouse pre-recorded, like a real human being moving it. When it types, it will type a little slower, speed up, like maybe even mistake, and so on.

**[24:00](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1440s)** So we have pre-recorded typing, we have pre-recorded mouse movements. So if the website has a tracker that's constantly sending to the server what the user is doing, it will look like a real human being.

**[24:10](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1450s)** Doesn't matter what your agent, even if it's a low, like, um, uh, for browsing agents, um, I'm never use the top models, right? For example, if with Claude, a Haiku model is more than enough for browsing.

**[24:20](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1460s)** If it's being masked that it's a real human, it works just fine.

**[24:27](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1467s)** Um, so that's pretty much it. If you guys wanna connect on LinkedIn, feel free. I'm always willing to help. If you have any questions regarding how to get data, if you have problems with accessing anything, feel free to message me.

**[24:40](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1480s)** I feel like there's been so much more than 15 minutes. I love it. It's the second time I'm doing a speech and I got, like, half an hour instead of 15 minutes.

**[24:46](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1486s)** It's amazing. Um, now's the time if you have any questions, discussions.

**[24:55](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1495s)** No, nothing. Great. Okay, guys, I guess I will conclude this session on this. Uh, feel free to come to the booth on the third floor if you have more questions, and, um,

**[25:04](https://www.youtube.com/watch?v=zTZ0qunQXnM&t=1504s)** let's keep the public data public. [laughs] Thank you. [clapping] [outro music]
