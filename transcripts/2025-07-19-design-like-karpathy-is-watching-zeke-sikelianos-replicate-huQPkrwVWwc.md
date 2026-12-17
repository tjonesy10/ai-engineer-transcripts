---
title: "Design like Karpathy is watching — Zeke Sikelianos, Replicate"
video_id: "huQPkrwVWwc"
url: "https://www.youtube.com/watch?v=huQPkrwVWwc"
upload_date: "2025-07-19"
date_precision: "exact"
duration: "19:26"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3141
---

# Design like Karpathy is watching — Zeke Sikelianos, Replicate

[Watch on YouTube](https://www.youtube.com/watch?v=huQPkrwVWwc) · uploaded 2025-07-19 · 19:26 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/huQPkrwVWwc-design-like-karpathy-is-watching))

## Transcript

**[00:00](https://www.youtube.com/watch?v=huQPkrwVWwc&t=0s)** [upbeat music] How many of you know who Andrej Karpathy is?

**[00:18](https://www.youtube.com/watch?v=huQPkrwVWwc&t=18s)** Raise your hand. Okay, maybe half of you. Raise your hand if you are not Andrej Karpathy.

**[00:26](https://www.youtube.com/watch?v=huQPkrwVWwc&t=26s)** Just trying to gauge audience participation here. Okay, so I got 80% there, something like that. Got a lot of Andrejs in the room right now. Um, raise your hand if you work at Replicate.

**[00:37](https://www.youtube.com/watch?v=huQPkrwVWwc&t=37s)** All right, so if you wanna talk to any Replicate folks, there's, there's your group right there. All right, so, um, for those who don't know who Andrej Karpathy is, I will jump into that and explain that.

**[00:47](https://www.youtube.com/watch?v=huQPkrwVWwc&t=47s)** Um, these are my, uh-- There's a GitHub repo that corresponds to this, um, these slides, so if you wanna grab that, this will... I'll put this slide up at the end too, so you can, um, track down any URLs or anything that I mention in the talk.

**[01:03](https://www.youtube.com/watch?v=huQPkrwVWwc&t=63s)** Uh, my name is Zeke. I am Zeke on GitHub, um, Zeke on X as well, um, and I work for Replicate. So, uh, Replicate is a cloud platform that lets you run AI models with an A-API.

**[01:17](https://www.youtube.com/watch?v=huQPkrwVWwc&t=77s)** So we have, um, you know, open source models like all the great Fla- FLUX models from Black Forest Labs, but we also have, you know, proprietary models from Anthropic, OpenAI, Google, et cetera.

**[01:32](https://www.youtube.com/watch?v=huQPkrwVWwc&t=92s)** Um, and of course, you can also run your own custom public and private models on Replicate as well. So let's get to the point. Who is Andrej Karpathy? Well, he's an AI res-- he's an AI researcher who's worked at all these big, uh, companies and organizations, Google, OpenAI, Tesla, OpenAI, Eureka Labs.

**[01:53](https://www.youtube.com/watch?v=huQPkrwVWwc&t=113s)** Um, Eureka Labs is his new thing, uh, an educational, uh, platform. Uh, but most importantly to me, he is a YouTube educator and does some really amazing talks that are highly accessible that explain how AI and machine learning works for general audiences.

**[02:11](https://www.youtube.com/watch?v=huQPkrwVWwc&t=131s)** Um, he coined the term vibe coding a few months ago, and of course, that's taken the world by storm. We're all really interested in that now, and subscribes to the idea that the hottest new programming language is English.

**[02:23](https://www.youtube.com/watch?v=huQPkrwVWwc&t=143s)** Um, kind of a hot take. Um, he also wrote something called the Software 2.0 Manifesto, which was, um, now seven years ago, kind of a eternity in machine learning time.

**[02:35](https://www.youtube.com/watch?v=huQPkrwVWwc&t=155s)** Uh, basically predicting this world in which, uh, machine learning models would write code for us, um, and that it would be-- they would be better at it than, than humans.

**[02:46](https://www.youtube.com/watch?v=huQPkrwVWwc&t=166s)** And so of course, here we are. Um, so today I wanna talk about MenuGen. So MenuGen is, um, an app that Andrej created recently at a... I think he was at a hackathon doing like a, a vibe coding experiment.

**[03:00](https://www.youtube.com/watch?v=huQPkrwVWwc&t=180s)** So MenuGen is basically this, uh, web app where you take photos of a menu at a restaurant that's all in a text format, and it generates image representations of the contents of the menu for you.

**[03:15](https://www.youtube.com/watch?v=huQPkrwVWwc&t=195s)** So if you don't know what the words mean, or English isn't your first language, or you just like to see tantalizing photos of food that may be good, um, that was the idea behind it.

**[03:28](https://www.youtube.com/watch?v=huQPkrwVWwc&t=208s)** So he was actually able to build this app, which he described as an exhilarating and fun escapade as a local demo, but a bit of a painful slog as a deployed real app.

**[03:39](https://www.youtube.com/watch?v=huQPkrwVWwc&t=219s)** So you've probably-- many of you have probably experienced this, where you are working on something locally, you have it running on your machine. "Oh, cool. It really works. It's amazing."

**[03:48](https://www.youtube.com/watch?v=huQPkrwVWwc&t=228s)** And then you try to deploy it to, you know, Vercel or Cloudflare or something like that, and that's where a lot of the, the pain begins. Um, so we're gonna talk about that.

**[03:58](https://www.youtube.com/watch?v=huQPkrwVWwc&t=238s)** So, um, Andrej kind of wrote this blog post about the experience of creating MenuGen, um, and saying, "You know, I was able to make this thing, publish it, get it online, uh, add payments for it, and it's a working, functioning app that people can pay for, and it was super fun to build."

**[04:19](https://www.youtube.com/watch?v=huQPkrwVWwc&t=259s)** However, he kind of rakes all these different companies over the coals because of the sort of developer experience challenges of working with all of them. So for me, it was cool because it was like, okay, Replicate is mentioned among all these big hotshot companies like OpenAI and Vercel, um, but we also all have work to do to

**[04:37](https://www.youtube.com/watch?v=huQPkrwVWwc&t=277s)** improve our products to make them better. So here's a blurb about kind of what he, what he experienced when he started using Replicate API. So the LLM's knowledge of Replicate was outdated.

**[04:51](https://www.youtube.com/watch?v=huQPkrwVWwc&t=291s)** The docs on Replicate were out of date. Um, there were changes in the API. He experienced rate limiting, and it was harder to get started with a new legitimate paid account.

**[05:04](https://www.youtube.com/watch?v=huQPkrwVWwc&t=304s)** So this is kind of embarrassing, but it's also kind of like an opportunity to fix our product and make it better and really listen to, you know, the kind of voices that are loud and correct about the problems with our products.

**[05:19](https://www.youtube.com/watch?v=huQPkrwVWwc&t=319s)** So what can Replicate do better? Um, one of them is embracing llms.txt. llms.txt is this thing where you can, uh, basically, uh, modify your website or your API or existing services to, um, render text-based or Markdown-based versions of your documentation in a format that is friendly for language models to

**[05:43](https://www.youtube.com/watch?v=huQPkrwVWwc&t=343s)** consume. Um, more friendly than like the HTML contents of a webpage. So he said, "Tired: elaborate docs pages with fancy color palettes, branding, animations, transitions, dark mode. Wired: one single docs Markdown file and a copy to clipboard button."

**[06:02](https://www.youtube.com/watch?v=huQPkrwVWwc&t=362s)** So it sounds simple, um- And maybe not the most glamorous thing, but it is actually the thing that your language models want to consume. So in response to this, we added a new feature on the Replicate website where you're viewing any model page.

**[06:16](https://www.youtube.com/watch?v=huQPkrwVWwc&t=376s)** You have a button to copy the contents of that page, uh, as Markdown for a language model, or to send the page directly to Claude to have an interaction with the contents of the model page to learn more about what the model can do.

**[06:33](https://www.youtube.com/watch?v=huQPkrwVWwc&t=393s)** Similarly, we added that support for linking to ChatGPT. You basically just say, "I'm on a model page," you jump into ChatGPT, and you start having a conversation about the model.

**[06:43](https://www.youtube.com/watch?v=huQPkrwVWwc&t=403s)** So it's a lot more interactive than just going to a webpage and reading and trying to find the most relevant content.

**[06:52](https://www.youtube.com/watch?v=huQPkrwVWwc&t=412s)** Of course, we also just dump the Markdown here too. So if you're using a pro-- a tool like Cursor or Windsurf, grab this content, put it into your editor, and it knows how to run this model.

**[07:03](https://www.youtube.com/watch?v=huQPkrwVWwc&t=423s)** So next thing. This was not necessarily from the blog post, but this is from s-- I'm grabbing some quotes from recent, uh, tweets from Andrej Karpathy. So LLMs don't like to click, they like to curl.

**[07:17](https://www.youtube.com/watch?v=huQPkrwVWwc&t=437s)** So love it or l- love it or hate it, curl is, um, a tool that is here to stay. It's developed. It's been around for, I don't know, since the '90s maybe.

**[07:29](https://www.youtube.com/watch?v=huQPkrwVWwc&t=449s)** Um, it's installed on everyone's machine, and it is b- basically a standardized way to be able to make API calls without any specialized tooling. So let's look at this curl command.

**[07:41](https://www.youtube.com/watch?v=huQPkrwVWwc&t=461s)** Maybe it looks ugly, right? It's-- There's a lot of syntax. It's not, it's not glamorous, but it covers everything that you or that a language model needs to know about how to make an I- API request.

**[07:53](https://www.youtube.com/watch?v=huQPkrwVWwc&t=473s)** What is the HTTP method? What is the JSON payload? How do you send your credentials? What kind of response type do you want? Do you wanna make a blocking request or a, an asynchronous request?

**[08:06](https://www.youtube.com/watch?v=huQPkrwVWwc&t=486s)** What is the API endpoint? That's all covered in this one little line of code, and this is exactly the kind of thing that LLMs wanna consume. If you give this content to an LLM, it now knows how to make API requests to your service.

**[08:19](https://www.youtube.com/watch?v=huQPkrwVWwc&t=499s)** So it's really powerful. So we have a tool called Cog at cog.run, which is an open source tool that you can use to package machine learning models in production-ready Docker containers.

**[08:32](https://www.youtube.com/watch?v=huQPkrwVWwc&t=512s)** It creates a standardized API around your model, um, with standard inputs and outputs using OpenAPI. So we took all of Cog's documentation and stuffed it into a single llms.txt file at cog.run.

**[08:47](https://www.youtube.com/watch?v=huQPkrwVWwc&t=527s)** And what you can do with that is drop it into your editor

**[08:52](https://www.youtube.com/watch?v=huQPkrwVWwc&t=532s)** on an existing project. Let's say you've cloned some open source Cog model, and you're like, "I don't even really know how this code works, but I wanna change it."

**[09:00](https://www.youtube.com/watch?v=huQPkrwVWwc&t=540s)** You open up the model, you drop a reference to that llms.txt, and

**[09:06](https://www.youtube.com/watch?v=huQPkrwVWwc&t=546s)** your editor knows how to consume that content, bring it into context, and use it to write code.

**[09:14](https://www.youtube.com/watch?v=huQPkrwVWwc&t=554s)** So pretty powerful stuff. All right. So the primary audience of your thing, your product, service, library, et cetera, is now an LLM, not a human.

**[09:28](https://www.youtube.com/watch?v=huQPkrwVWwc&t=568s)** This might be, like, a tough pill to swallow, but I think it's the world that we're in right now.

**[09:34](https://www.youtube.com/watch?v=huQPkrwVWwc&t=574s)** Um, so if you've been at this conference for a couple days, you've probably heard everybody talking about MCP, right? It's, like, such a big deal. But what even is it?

**[09:43](https://www.youtube.com/watch?v=huQPkrwVWwc&t=583s)** Like, how many of you actually feel like you really know what MCP is?

**[09:49](https://www.youtube.com/watch?v=huQPkrwVWwc&t=589s)** Okay. I like the honesty here. Like, there's, like, eight hands going up. Okay. So I'm gonna explain this for you, hopefully. So OpenAPI is this thing where you write a JSON schema that defines the behavior of your HTTP API.

**[10:06](https://www.youtube.com/watch?v=huQPkrwVWwc&t=606s)** It's basically just a giant JSON file that says, "Here are the paths, here are the endpoints, here are the query parameters, here's the payload for the body. Here's how you run this thing.

**[10:17](https://www.youtube.com/watch?v=huQPkrwVWwc&t=617s)** Here's how you create a prediction. Here's how you get your predictions. Here's how you search," all that sort of stuff. And it's just one big, giant JSON file that describes your whole behavior of your API.

**[10:29](https://www.youtube.com/watch?v=huQPkrwVWwc&t=629s)** So we have that on Replicate, and when you go to our HT- HTTP API page, all the content on this page is generated from that schema. So we just have a template that renders it all out as a human-friendly representation of how to use our API.

**[10:45](https://www.youtube.com/watch?v=huQPkrwVWwc&t=645s)** Here's an example where you can search for models. So here's where the M- MCP part comes in. So MCP is basically a way of taking an OpenAPI schema

**[10:58](https://www.youtube.com/watch?v=huQPkrwVWwc&t=658s)** and stuffing it into a format where a language model knows what to do with it.

**[11:04](https://www.youtube.com/watch?v=huQPkrwVWwc&t=664s)** So we now have an MCP server for Replicate, which you can install very easily. You basically open up Claude Code, for example. Claude Desktop, not the web app.

**[11:17](https://www.youtube.com/watch?v=huQPkrwVWwc&t=677s)** Um, go into your developer settings, add this tiny little line of JSON,

**[11:22](https://www.youtube.com/watch?v=huQPkrwVWwc&t=682s)** and all of a sudden, Claude now knows how to do everything that the Replicate API can do, and it has an API token. So you didn't have to install any software.

**[11:33](https://www.youtube.com/watch?v=huQPkrwVWwc&t=693s)** All you had to do is go get a token from the Replicate website, and Claude takes care of the installation of the MCP server locally. And now you can see on this page,

**[11:46](https://www.youtube.com/watch?v=huQPkrwVWwc&t=706s)** you can actually have an interaction with Claude

**[11:50](https://www.youtube.com/watch?v=huQPkrwVWwc&t=710s)** where it's able to run API requests on Replicate for you. So there's a few factors here. There's-- You can use this for discovery, so you don't know how to use the product yet, and you wanna know what it's capable of.

**[12:04](https://www.youtube.com/watch?v=huQPkrwVWwc&t=724s)** Or you wanna use a language model to do searches for you. Or you wanna start, um, kind of scaffolding out the beginning of a project

**[12:14](https://www.youtube.com/watch?v=huQPkrwVWwc&t=734s)** And you want your language model to help you with that. So that's exactly what MCP is for. It's a way of connecting

**[12:21](https://www.youtube.com/watch?v=huQPkrwVWwc&t=741s)** tools to your language model so that it can do all sorts of powerful things. And I wanna emphasize here that

**[12:29](https://www.youtube.com/watch?v=huQPkrwVWwc&t=749s)** at Replicate, all we really had to do to make this possible was invest in having an OpenAPI schema that was very well written, very well documented, that, um, covered everything that our API is capable of doing, and the process of turning that into an MCP server that can then connect with tools like Claude, uh, GitHub Copilot, and

**[12:52](https://www.youtube.com/watch?v=huQPkrwVWwc&t=772s)** Visual Studio Code. Um, and now, actually, I think OpenAI added MCP p- support to their agents SDK earlier this week. So MCP is just gonna be all over the map, and it's a way to really accommodate language models helping you do things.

**[13:09](https://www.youtube.com/watch?v=huQPkrwVWwc&t=789s)** So, um, this is sort, sort of a note to self, uh, for the things that we got wrong for Andrej and the things that we wanna fix. Some of them we've already addressed, as I showed in this talk.

**[13:21](https://www.youtube.com/watch?v=huQPkrwVWwc&t=801s)** Some of them we still need to get right. So maybe kind of a no-brainer, accept payments. Okay, so Andrej went on the website, he signed up for an API key, he entered his credit card info, uh, in Replicate, you know, basically legitimate user.

**[13:39](https://www.youtube.com/watch?v=huQPkrwVWwc&t=819s)** And then he started hammering Replicate with API requests to generate images of French toast. And

**[13:45](https://www.youtube.com/watch?v=huQPkrwVWwc&t=825s)** whatever-- for whatever reason, the way he was doing it, he was making a ton of API requests, and he triggered some kind of abuse mechanism in our website that said, "Oh, well, this user's only existed for one hour, and they've already sent us 1,000 requests.

**[13:57](https://www.youtube.com/watch?v=huQPkrwVWwc&t=837s)** Something must be wrong." So we blocked him. And this isn't something you wanna do, right? You wanna let your power users come to your product, dive right in. They know what they're doing, they know what they want, and don't get in their way.

**[14:11](https://www.youtube.com/watch?v=huQPkrwVWwc&t=851s)** Luckily, uh, our CEO saw this, you know, blog post from Andrej and immediately contacted him and, you know, unblocked his account. But not everyone has the power of being able to write a blog post and have everybody in the world see it and know about it.

**[14:26](https://www.youtube.com/watch?v=huQPkrwVWwc&t=866s)** So the lesson here for us is Replicate should accept, um, payments for credit. So if I go on a website, I should be able to say, "Here's 500 bucks.

**[14:38](https://www.youtube.com/watch?v=huQPkrwVWwc&t=878s)** Let me go nuts, do whatever I want, and don't ban me." So we're working on that. We're gonna fix that. Uh, next, document your shit. Literally just when you ship features on your product, don't just merge the pull request and walk away.

**[14:55](https://www.youtube.com/watch?v=huQPkrwVWwc&t=895s)** It's not done until it's documented and the world knows about it, and an LLM can consume the content and put it to use. So always document everything, especially now that LLMs are in charge.

**[15:10](https://www.youtube.com/watch?v=huQPkrwVWwc&t=910s)** We're still in charge, but you know what I mean. Um, okay, so feed the machines. Uh, basically, it's just a matter of, um, producing content in forms that language models can understand and consume more easily than traditional HTML web pages.

**[15:27](https://www.youtube.com/watch?v=huQPkrwVWwc&t=927s)** Use boring technology. So this means, um, if a technology has been around for a long time, SQL. SQL statements have been around since,

**[15:37](https://www.youtube.com/watch?v=huQPkrwVWwc&t=937s)** hmm, I don't know, longer than some of us have been alive. That means that the language models know how to, how to write SQL because they've encountered so much of it.

**[15:47](https://www.youtube.com/watch?v=huQPkrwVWwc&t=947s)** So when you're building products, be sure to keep in mind that your language models are gonna have a better chance of writing these-- this software and using it if it's a well-established technology that doesn't change a lot.

**[16:03](https://www.youtube.com/watch?v=huQPkrwVWwc&t=963s)** And lastly, practice good API hygiene. This means when you're writing your HTTP service and you're designing what the JSON response should look like, keep in mind that it's probably going to be going into the context window of a language model now that has limitations.

**[16:21](https://www.youtube.com/watch?v=huQPkrwVWwc&t=981s)** So instead of dumping a JSON payload response that has everything about all the models under the sun, consider making it a more small, slimmed down,

**[16:34](https://www.youtube.com/watch?v=huQPkrwVWwc&t=994s)** information-dense version of what an LLM wants to see.

**[16:41](https://www.youtube.com/watch?v=huQPkrwVWwc&t=1001s)** That's all I got. [audience applauding] Thank you. It looks like I've got

**[16:48](https://www.youtube.com/watch?v=huQPkrwVWwc&t=1008s)** two minutes if anybody has questions. Maybe. No questions. Okay, I answered everything. Here we go.

**[17:03](https://www.youtube.com/watch?v=huQPkrwVWwc&t=1023s)** Do you have any recommendations that were good at getting a jump start on, uh, generating your docs for your API? I know that the scalar.com or, um, you're helping build through that.

**[17:13](https://www.youtube.com/watch?v=huQPkrwVWwc&t=1033s)** Just like quick hot tips on that.

**[17:15](https://www.youtube.com/watch?v=huQPkrwVWwc&t=1035s)** Yeah, the question is, what are some recommendations for generating docs? So first thing to do, just start by generating your own AP- OpenAPI schema. Write schemas in YAML or JSON that describe the behavior of your API.

**[17:29](https://www.youtube.com/watch?v=huQPkrwVWwc&t=1049s)** There's a ton of tools out there. Um, there's Doxasaur- Docusaurus, there's, uh, Read the Docs, there's ReadMe dot... What is it? Readme.com. There's a whole bunch of these services that know how to take an OpenAPI schema and turn it into not only documentation, but also, you know, SDKs, um, clients in different programming languages, all that stuff.

**[17:53](https://www.youtube.com/watch?v=huQPkrwVWwc&t=1073s)** Yeah.

**[17:54](https://www.youtube.com/watch?v=huQPkrwVWwc&t=1074s)** Are some of the main ways that you're thinking about, uh, discovery or distribution in light of what you mentioned, like the LLMs being in charge and making the purchase decision, uh, in the future potentially?

**[18:04](https://www.youtube.com/watch?v=huQPkrwVWwc&t=1084s)** Uh, yeah. So the question was, are we thinking about discovery as the LLMs start to make purchasing decisions? Was that it?

**[18:09](https://www.youtube.com/watch?v=huQPkrwVWwc&t=1089s)** For like, uh, inform us on purchasing decisions and eventually, yeah, maybe even the whole sort of-

**[18:15](https://www.youtube.com/watch?v=huQPkrwVWwc&t=1095s)** I think the key to that is making sure that our API, um, has really good search capabilities and that a lot of the information that users need to make informed decisions is actually available via API.

**[18:26](https://www.youtube.com/watch?v=huQPkrwVWwc&t=1106s)** So for example, with Replicate models right now, um, the pricing is currently something that you have to go to the webpage to look at, either on the pricing page or on the individual model pages.

**[18:37](https://www.youtube.com/watch?v=huQPkrwVWwc&t=1117s)** If we expose pricing, um, you know, as a JSON structure that our API can consume, that a public user can consume, then it becomes a lot easier for you to do something like jump into a session with Claude and say, "Oh, look, I'm ev- of-- evaluating all the video models.

**[18:52](https://www.youtube.com/watch?v=huQPkrwVWwc&t=1132s)** I'm looking at, you know, Imagen and, or, uh, you know, Veo and Kling and MiniMax and all the other things that are, that are out there. Show me a comparison of which models are the most expensive, which ones are the fastest, which ones can produce the highest quality output, et cetera."

**[19:08](https://www.youtube.com/watch?v=huQPkrwVWwc&t=1148s)** And if the language model has access to the structured data to answer those questions, then it's gonna be a lot easier to make those decisions.

**[19:18](https://www.youtube.com/watch?v=huQPkrwVWwc&t=1158s)** All right. Thanks, y'all. [outro music]
