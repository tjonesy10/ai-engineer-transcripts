---
title: "A2A & MCP Workshop: Automating Business Processes with LLMs — Damien Murphy, Bench"
video_id: "wXVvfFMTyzY"
url: "https://www.youtube.com/watch?v=wXVvfFMTyzY"
upload_date: "2025-07-26"
date_precision: "exact"
duration: "1:23:14"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 14694
---

# A2A & MCP Workshop: Automating Business Processes with LLMs — Damien Murphy, Bench

[Watch on YouTube](https://www.youtube.com/watch?v=wXVvfFMTyzY) · uploaded 2025-07-26 · 1:23:14 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/wXVvfFMTyzY-a2a-mcp-automating-business-processes-llms))

## Transcript

**[00:00](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=0s)** [electronic music] Hey, everybody.

**[00:16](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=16s)** Uh, yeah, thanks for coming. Uh, great to see a full room. Uh, always good when you're doing a workshop to have, uh, a lot of people here. Um, so yeah, I'm, I'm Damien Murphy.

**[00:25](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=25s)** Uh, I'm gonna be presenting A2A and MCP, uh, two pretty hot topics these days in AI, um, and how you can use them to automate business processes. Um,

**[00:37](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=37s)** so yeah, a little bit about me. Um, about 15 years full-time, uh, full stack developer. Uh, five years doing solutions engineering, so customer-facing, kind of, uh, forward deployed engineer, and, uh, spent the last three years or so, uh, working on voice AI and AI agents.

**[00:55](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=55s)** Um, I did a workshop last year as well, um, AI voice agent swarms, and, uh, yeah, it was pretty, pretty hot topic. I think it's now pretty much standard that everybody can build a voice agent in a, in five minutes.

**[01:09](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=69s)** Um, so now the, the hard part becomes building autonomous agents that actually can do complex tasks. Um, so I joined Bench Computing, uh, about two months ago. Uh, pre-revenue startup, uh, backed by Sutter Hill Ventures, and we're building, um, what I would imagine to be a better Manus, uh, that's more focused on teams and enterprises.

**[01:30](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=90s)** If you're not familiar with what Manus is, it's kind of like a autonomous AI agent. Uh, and Bench is essentially an autonomous AI agent that can do, uh, sub, sub parallel task, um, automation.

**[01:46](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=106s)** All right, so the workshop that we're doing today, we're gonna build a multi-agent system, um, using A2A agents. Uh, if you're not familiar with A2A, uh, Google released essentially, um, a protocol that allows agents to communicate over the web.

**[02:03](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=123s)** Uh, we're gonna integrate these agents with, uh, MCP, which is the Model Context Protocol. Uh, MCP is like a USB-C for, you know, uh, all of your agents to be able to consume, um, context and tools, uh, and resources, uh, very easily.

**[02:22](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=142s)** Uh, we're gonna get these agents to work together, and we're gonna trigger, uh, the, the agent with a webhook.

**[02:29](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=149s)** And then, uh, I'm gonna cover a little bit about when to use A2A, MCP, and I'll also go into, uh, prompt caching and context management as well.

**[02:41](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=161s)** All right, so A2A, right? Um, it's, it's not exactly clear what it's for and why it exists, right? Uh, if you ask everybody in the room what they think it does or why it exists, you'll probably get a different answer.

**[02:54](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=174s)** Um, but the key benefits are you can have agent specialization, right? So rather than trying to make one agent do a hundred things, you can have a hundred agents do one thing, uh, and do that one thing very well.

**[03:08](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=188s)** Um, A2A allows you to handle task delegation. So, you know, imagine you had a Salesforce agent, um, and you want it to interact with all the Salesforce MCP, um, uh, tools, uh, you could do that.

**[03:22](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=202s)** Um, you've also got the ability to do parallel processing, uh, and this will become very important when it, uh, comes to speed and context management. Uh, you can then use those A2A agents to have, uh, complex workflows and, and help, uh, keep your main agent's context size down.

**[03:42](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=222s)** Uh, MCP, again, really hot topic right now. Uh, it's been kinda coined as the USB-C for AI, um, and there's definitely some benefits in just having a standard interface, right?

**[03:54](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=234s)** You know, there's something like ten thousand MCP, uh, tools that you can use today. Um, about seven thousand of those come through the Zapier MCP. Uh, if you're not familiar with Zapier, it's essentially a way to connect disparate systems together, and they've now released all of their, uh, Zaps, they're called, as MCP, uh, servers and tools.

**[04:17](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=257s)** Uh, one of the great things about MCP, no integration with APIs, so you don't have to do any sort of, you know, different handling of different APIs. Uh, it's a plug-in architecture, uh, an industry standard, um, and it's really based on LSP.

**[04:32](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=272s)** So LSP was a way for, you know, IDEs to actually, uh, figure out how different code languages worked. Um, and it was a great kind of, um, transfer, uh, of, of ideas over to the MCP protocol.

**[04:48](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=288s)** All right, so when should you use A2A versus MCP? Anybody?

**[04:56](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=296s)** MCP, if you want to resource the infrastructure, then you go for MCP. But A2A, I don't know. [chuckles]

**[05:05](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=305s)** And, and, and that's kind of the, the challenge, right? It's like, what exactly, um, you know, are these protocols for, and should I be using them, and, and things like that.

**[05:16](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=316s)** So if you want to have, you know, two agents, right? And typically two agents that are completely unrelated, right? So it's not two agents that you necessarily control. It's more likely gonna be an agent of a third party or a, you know, their first party agent and your agent.

**[05:31](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=331s)** Yeah?

**[05:32](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=332s)** What's the difference between agentic AI and A2A? So I worked a lot on the agentic AI where we have multiple agents and doing the same task. The way you are saying, describing A2A is a lot similar to

**[05:50](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=350s)** Mm-hmm. Yeah, so like AutoGen and, and frameworks like that, that allow you to kind of, uh, manage multiple agents kind of locally. Uh, A2A is more about remote agents, right?

**[06:01](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=361s)** So agents you have no knowledge of. Um, so you can think of A2A as a way for you to have service discoverability. Uh, once you have the endpoint to the agent, you can then learn everything that a- that agent's capable of.

**[06:14](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=374s)** Um, with things like AutoGen, it's like, you know, descriptive, so you des- describe what it's capable of. Uh, it's in your control.

**[06:21](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=381s)** So to summarize, agentic AIs are kind of brand... define the role of each agent, and A2A is kind of working on remotely, and its role is not defined or defined?

**[06:41](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=401s)** Y- y- so each of the A2A agents will have a, a definition, and we'll kind of get into that a little bit later. Um, but yeah, think, think of agentic AI kind of as a superset of everything, right?

**[06:51](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=411s)** Um, A2A and MCP are just kind of subsets of that, right? Different modalities. Um, yeah, so for MCP, you're, you're gonna connect to external context and tools. Um, a lot of people don't use most of the features of MCP, right?

**[07:05](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=425s)** They're just using the tools. Um, but there's a lot of stuff around prompt templates, resources, um, and a thing called, um, sampling. Sa- sampling is actually gonna be a really interesting thing I think that we'll see a lot more of as well, uh, where it allows these MCPs, uh, to sample the host LLM, right?

**[07:24](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=444s)** So if you're using, you know, Claude and you're hitting an MCP server, um, that MCP server may want to also use the same model of Claude that you're using, and it can use sampling to actually achieve that.

**[07:36](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=456s)** Um, so when you bring those two together, you, you kind of get the benefit of both, right? So you have A2A as the, the remote interface, uh, and MCP is then giving you the actual, um, tool use and, and context management.

**[07:52](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=472s)** Okay, so when not to use MCP? Um, and, and you'll notice a lot of like memes here. Uh, and just to give you a heads up, all memes were generated by Bench.

**[08:01](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=481s)** Uh, actually, the whole slide deck was generated by Bench. Um, I just gave it a markdown file and it, and it outputted it.

**[08:09](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=489s)** So, um, when you use A2A or MCP, um, if you have full control of the tools, then you probably don't need it, right? Like, if, if your function is local to your code base, you know, w- why do you need to create, you know, a USB-C?

**[08:23](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=503s)** It's kind of like me plugging in my hard drive with a USB cable. You know? Like, shouldn't I just use the hard drive that's in my machine, right? Um, so calling functions directly in your code base, super easy, easy to maintain, faster to develop.

**[08:38](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=518s)** Um, and then if you have full control of your agents, you probably don't need A2A either, right? Um, like if they're your agents, you can use, you know, some sort of local, uh, function call for them to communicate.

**[08:50](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=530s)** Um, and I, I've built multi-agent systems using MCP and using just local function calls. It's a lot easier to just use the code you have. Uh, it's gonna be faster.

**[09:00](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=540s)** There's no protocol overheads, uh, and, and things like that. A lot easier to debug as well.

**[09:07](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=547s)** Okay, so why do you need A2A and MCP at all, right? Um, third-party tools is probably the number one reason, uh, to use MCP. Um, you can just get access to such a large array of tools, um, that, you know, you're never gonna be able to...

**[09:24](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=564s)** Uh, let, let, let's say you're building a product, right? And, and you're like, "Okay, we're gonna build first-class integrations with Salesforce and Slack." Um, but what about your 10,000 tools?

**[09:33](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=573s)** That's like, "Okay, we'll just allow people to add their own MCP server." Um, so that gives you great extensibility. Um, but there's a lot of drawbacks with MCP, right?

**[09:42](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=582s)** Um, you only get what you're given. Um, and a lot of time, that's not exactly what you want. Um, so you may go down the route of saying, "You know what?

**[09:50](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=590s)** I need a, a way to actually index this data so that I'm not calling like, you know, list Slack channels every time I wanna post a channel," right? Or post a message.

**[10:01](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=601s)** Um, and then with A2A, uh, the com- complexity is hidden from you, right? And that, that's one of the kinda the key tenets of, of A2A, is that you don't know anything about this agent until you connect.

**[10:13](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=613s)** Um, and all of its complexity is, is completely opaque.

**[10:17](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=617s)** Um, and then you, you can essentially connect to, you know, any sort of, uh, remote A2A agent, um, so long as you have, you know, the credentials and things like that.

**[10:28](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=628s)** Um, we haven't seen any first party A2A agents released yet, um, but Google has about, I think, 50, uh, partners they're gonna launch with. So I, I'd imagine there's gonna be like a Salesforce A2A agent.

**[10:41](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=641s)** Um, it'll probably only come with a paid account, right? 'Cause it's gonna use LLM compute, uh, versus things like MCP typically don't actually use an LLM, right? They use the host LLM.

**[10:54](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=654s)** All righty, so we're gonna get into a bit of code now. Um,

**[10:58](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=658s)** yeah, so, uh, if you haven't already grabbed the repo, uh, we also have a Slack channel, um, workshop-a2a-mcp, uh, dash 2025. Um, and in this repo, there is basically every- everything you need to get going.

**[11:14](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=674s)** Um, yeah, so the, the code structure, uh, we've got a host agent, um, and then we've got some sub-agents, right? And the whole concept here is to demonstrate, you know, A2A and MCP.

**[11:28](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=688s)** Um, but in reality, these sub-agents will probably live in a different repo, you know, run on a different server. Um,

**[11:36](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=696s)** yeah, and then we've also got the, uh, A2A implementation, uh, the server and the client in, uh, the repo. Uh, these are taken directly from the A2A, uh, repo.

**[11:46](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=706s)** We've also got the MCP integration, so this is just a client. Um, we're, we're not creating a, a server here. And we also have a CLI interface. Uh, you're not gonna need the CLI interface.

**[11:57](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=717s)** That's kind of i-internally how it's being used. Um, yeah, so o-once you've cloned the repo, you're gonna wanna npm install, um, and you're gonna need a MCP server URL.

**[12:09](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=729s)** Uh, this is gonna be a Zapier, uh, server URL, and a Gemini API key. Uh, you can get both of these for free. Uh, there's no need to, to sign up for a paid account to get them.

**[12:19](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=739s)** Um, and you'll wanna rename your .env.example, uh, to .env.

**[12:27](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=747s)** All right, so setting up the Zapier MCP.

**[12:31](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=751s)** Um, when you go to, uh, zapier.com/mcp, uh, you'll have the option to create a new server. Um, and when you go to connect, you're gonna have a couple of, uh, options here.

**[12:41](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=761s)** We're gonna use SSE. Um, they recently released, uh, Streamable HTTP, which, uh, i-is making SSE deprecated, and it's gonna replace it. Um, but there's, there's still a litany of SSE servers out there, so, um, uh, just used SSE for this one.

**[12:58](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=778s)** Um, once you do that, you're gonna get this server URL at the bottom. You can copy that URL. That's gonna be the URL that goes into your .env.

**[13:07](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=787s)** And then, uh, you're gonna set up a Slack and a GitHub integration. Um, so you're gonna want the ability to create an issue. Um, you can put in, uh, the repository URL for the workshop if you want.

**[13:18](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=798s)** Uh, you can use your own, uh, as well. Um, you can let AI choose, uh, these, but what I've found with AI is that it will choose something else, right?

**[13:30](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=810s)** Um, so a lot of time with these MCPs, you're gonna wanna kind of say, "Hey, you know, this is the thing I want to do, so let's just kinda hard code that."

**[13:37](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=817s)** Um, but if, if you do let it kinda go wild into your Slack, uh, it's gonna start posting in general and random and sales and, uh, yeah, a few of my bots have kinda gone rogue.

**[13:50](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=830s)** All right, so the Gemini setup. Yeah, so you can get the, uh, API key here at the AI Studio, um, and there's a, a link in the, uh, slide deck as well if you need to click it.

**[14:02](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=842s)** Um, you can get a free account, generate an API key, uh, drop that into your env as well. [clears throat]

**[14:09](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=849s)** Excuse me. And there's also a remote, uh, Bench A2A agent. Um, so the code for it's actually in the repo, um, but we haven't officially released our API yet, so I, I'm just hosting that remotely.

**[14:23](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=863s)** Um, but it's a nice kind of way to show how you would use A2A remotely as well.

**[14:29](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=869s)** Um, so what is Bench? Uh, Bench is essentially a kind of LLM aggregator, uh, with autonomous AI agents. Um, so you get access to Claude, Gemini, OpenAI, xAI, and loads of more models.

**[14:42](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=882s)** Uh, it has, I think, about 30 tools now, um, and integrations. So, um, we actually started out with MCP integrations to Slack and Salesforce. They didn't meet our needs.

**[14:52](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=892s)** We built first party integrations, you know, data caching and indexing. Um, and, and that kinda gives you an idea of, like, how far is MCP gonna get you, right?

**[15:01](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=901s)** Uh, eventually, at some point, you're going to realize that it doesn't do the, you know, the specific thing you need to do.

**[15:08](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=908s)** All right, so running the application. Um, you're gonna run npm run start all, um, and that's gonna kick off all the agents, right? So the Slack agent, the GitHub agent, uh, the host agent, and, uh, it'll also start the webhook server and the webhook, uh, admin panel.

**[15:28](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=928s)** Uh, you can access that then through localhost port 3000.

**[15:33](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=933s)** And, um, yeah, so l-let's just kinda go into what each of the actual, uh, agents do. Um, so the host agent is essentially your central coordinator, right? Um, and this, this may be the only agent that you have in your application.

**[15:48](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=948s)** It may be using external, uh, A2A agents. Uh, and if that's the case, then, you know, everything that your host does is going to be delegated, um, you know, to subagents.

**[16:03](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=963s)** Um, so that handles all the agent discovery and, and kind of bringing everything together.

**[16:09](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=969s)** Yeah, so the, the code for that's gonna be in source agents host.

**[16:13](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=973s)** And, um, you'll notice there's a couple of files in there. One of them is, uh, the host agent prompt, right? So that's just a plain text, uh, system prompt.

**[16:22](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=982s)** Uh, Genkit, that's gonna be, uh, essentially how you hook all of your A2A code up with Gemini. Um, and there, there's also a Genkit MCP plugin that, um, the subagents use.

**[16:39](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=999s)** Yeah, so then the Slack agent. Um, so this is gonna send a Slack message in response to the webhook transcript. And yeah, the, the, the kind of sample webhook that we have in this is essentially, you know, your meeting end, and you're going to receive a transcript of that meeting, right?

**[16:55](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1015s)** Um, and with that, you're gonna decide what to do. So it's gonna... You know, if it detects any bugs, it's gonna create a GitHub issue. If it detects any, you know, feature requests or, or anything of interest, it's gonna post that into Slack.

**[17:08](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1028s)** Um, and you can think of the kind of automations that you can build with this sort of, uh, scenario, right? So, um, you could even-- I had a version here that was hooked up to Salesforce, but, um, there's actually a limitation on the host agent on how many subagents it can call.

**[17:24](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1044s)** Um, so I, I figured, right, if one of them's gonna go, it's gonna be Salesforce 'cause it's, it's probably the hardest to get an account on. Um, but you could actually update an opportunity based on a sales call, right?

**[17:35](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1055s)** So you could have a sales call and, you know, you're talking to them, you're doing your discovery, and you're able to update those Salesforce fields automatically. Um, and, like, the time saving for account executives, because, you know, they're probably on back-to-back calls, um, is actually pretty big.

**[17:53](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1073s)** Yeah, so this was an interesting, um, issue I ran into. So I asked one of my colleagues, um, to test the repo out, right? And, and he was getting this weird error where it was saying, you know, the Slack MCP succeeded.

**[18:06](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1086s)** Um, so I asked him to send me the logs, and he sent me this, and it was like, "isError: false" [laughs]

**[18:14](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1094s)** And I'm like, "Okay, that's, that's great." [laughs] So yeah, it, it turns out that, you know, not all MCPs are created equally, and the Zapier Slack MCP, uh, fails silently.

**[18:26](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1106s)** Um, so the, the reason it failed was he, he had, um, the default Slack channel name, uh, which was, like, test-uh, Damien Slack, and he was in a different workspace where that channel didn't exist. [laughs]

**[18:39](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1119s)** So it just failed silently. Uh, so I added a bit of code to detect this kinda empty text array, um, so it will fail now. Um, but it kinda goes to show you just kinda the limitations of MCP.

**[18:53](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1133s)** Yeah, so the GitHub agent, uh, pretty straightforward. It's, it's, it's probably the, the most basic of, of, of the, the three or four. Um, so it, it just creates a GitHub issue.

**[19:03](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1143s)** Um, super simple, um, but you could imagine, you know, how you would extend this, right? Maybe it's going to open a PR, right? May- maybe it's actually gonna implement, uh, the fix for the bug that was reported, uh, in the meeting.

**[19:16](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1156s)** Um, and you can see how down the line as, you know, AI gets better and, and, and things really improve, that a lot of this automation is gonna be driven by human interaction, right?

**[19:27](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1167s)** So, you know, speaking with people and posting messages in Slack and talking in GitHub discussions, um, is gonna trigger AI to take action.

**[19:37](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1177s)** Yeah, so the Bench agent, um, it can, it can do a lot. Uh, and that was actually one of the problems that I found with A2A, is that, like, the more functions and capabilities an agent has, um, the harder it is to describe the agent's capabilities, um, in the agent card.

**[19:55](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1195s)** Um, so the agent card is essentially, like, the public, um, information to any other agent of what that agent's capable of. Um, so I had to really just pare it back, and I said, "Look, you know, y- you can do a handful of things.

**[20:07](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1207s)** I know you can do more, but, like, for now, these are the few things that you can do." Um, and it's able to go off and, like, you know, browse the web, do research, uh, data science, all sorts of things.

**[20:18](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1218s)** Um, so we're just gonna use it for, uh, researching the company and the people, uh, in the meeting transcript.

**[20:26](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1226s)** All right. Here we go. Demo gods. Uh, before I start, any questions?

**[20:32](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1232s)** Yeah?

**[20:33](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1233s)** You mentioned some limitation on the number of agents. What was that? Uh, could you touch on that?

**[20:37](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1237s)** Yeah. So the, the Genkit implementation that Google provide, uh, limits you to five maximum kinda sub-agent calls, uh, per turn.

**[20:47](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1247s)** Is that a hard limit, or...?

**[20:49](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1249s)** Yeah, I, I couldn't get around it. The... Like, there was this max, like, setting, but it, it didn't work.

**[20:57](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1257s)** Okay.

**[20:58](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1258s)** Yeah. Yeah, so it's, it's something I'm sure they'll fix eventually, but, um, it was, it was an interesting issue.

**[21:06](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1266s)** All right. Let me see if my, uh, my code is running.

**[21:11](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1271s)** Yeah, I think it is. Yeah, so it should be here. And actually, I'll show you the, the MCP server as well while, while I'm here.

**[21:23](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1283s)** Yeah, so this is the MCP Inspector. It's, um, an open source repo that's part of the model. Sorry, yeah, at the back?

**[21:30](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1290s)** A quick question. Uh, where did you put the limitations of that Bench agent? Like, was that the prompt that you talked about earlier or somewhere else?

**[21:37](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1297s)** Yeah, that's actually in the agent card. So that'll be in the index.ts of the, of the sub-agent. Yeah, I'll, I'll be going through the code in a little bit as well so you can see it.

**[21:47](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1307s)** Um, yeah, so I'm connecting to my Zapier MCP URL that I got. Um, so I just copied this one, dropped it in, um, gonna connect over SSE. Um, and this allows you to, you know, list the tools, call the tools.

**[22:01](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1321s)** Um, and it's quite interesting now that Zapier has added instructions, um, as a mandatory field on actually all of their, uh, MCP tools. Um, so you, you don't actually need to fill out the, uh, the fields anymore.

**[22:16](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1336s)** So you can just give it natural language. So th- this kind of suggests to me that they're using an LLM on their side to figure out how to populate the fields on your behalf, um, whi- which is interesting 'cause it's gonna cost them a fortune, right, as more people adopt it.

**[22:31](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1351s)** All right, so this is the, uh, the agent dashboard. Let's just make sure everything's working. Yeah. Uh, you can see I have a couple of previous ones that I ran.

**[22:39](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1359s)** Um, this one is actually the one where the Slack, uh, thing wasn't found. So when I was testing that... Oh, my mouse isn't moving. There we go. Um, yeah, so I put in like a, you know, typical unknown, uh, Slack channel, um, and then it, it detected that it couldn't find it, um, based on the heuristics.

**[23:00](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1380s)** Not sure why my mouse isn't moving. There we go.

**[23:06](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1386s)** Yeah?

**[23:07](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1387s)** So you have defined four agents here.

**[23:11](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1391s)** Mm-hmm.

**[23:12](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1392s)** So, um, so they are all A2A agents?

**[23:16](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1396s)** Yeah, correct.

**[23:17](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1397s)** Okay. So maximum you can go for A2A agents is five?

**[23:22](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1402s)** Yeah. Uh, when, when I got to five, that's when I got the error. Yeah, so I think four. Um, um, yeah, and the, the host agent here, so these are the host agent logs.

**[23:33](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1413s)** Uh, you can see it connecting to the, the different agents. Uh, this agent's just running on a little dinky, uh, EC2 instance that I spun up. Um, and it goes through, learns about the agents, you know, processes webhooks.

**[23:46](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1426s)** Like, y- you don't necessarily need to go in here unless you, you get a failure. Um, Slack agent, pretty similar. Um, it's, it's basically just- Sitting there waking-- waiting for another agent to connect.

**[23:58](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1438s)** Uh, when the agent connects, it, it, uh, communicates with it. Uh, and you can see here the, the Bench agent's running remotely. Um, the reason I don't have, uh, verbose logs here is because it's remote, it's not under my control, right?

**[24:12](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1452s)** Um, so the A2A logs for that agent are actually on the EC2 server. Um, which kind of brings up another question about how do you debug when an A2A agent fails, right?

**[24:23](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1463s)** Um, yeah, so then on the webhooks page, um, so this is the, the only webhook that's pre-configured. Um, and this basically explains, you know, to the agent what it's actually gonna do when this webhook arrives, right?

**[24:38](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1478s)** Um, so it's gonna process the incoming webhook. Um, we have a little prompt template here, right? So it, uh, tells it what the agent capabilities are, uh, how to analyze it, right?

**[24:48](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1488s)** Um, and then we have the processor config, right? And, and this just kind of tells it, "Hey, these are the agents that you have access to as part of this, uh, webhook."

**[24:58](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1498s)** Um, this will become important when you've got, say, a hundred A2A agents, and you only want, like, two of them to, to interact. Um, and then here we have a test.

**[25:09](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1509s)** Um, so this is just a fake transcript I generated with, uh, with an LLM. Um, and when we send the webhook, you can see here it's processing, and hopefully the demo gods will, will do me good here.

**[25:24](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1524s)** And it does take a little bit of time, right? So the host agent has to process it, then it has to reach out to the sub-agents, you know, get all the information.

**[25:31](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1531s)** Um, I think the, the Bench agent probably takes the longest because it's actually doing its own sub-tasks as well. Okay, we got a, we got a Slack message. That's a good sign.

**[25:41](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1541s)** Okay, so Snowflake is interested in Slack and GitHub integrations. Very cool. Um, we have the GitHub, so...

**[25:50](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1550s)** I don't know why my mouse keeps freezing. There we go.

**[25:54](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1554s)** Yeah, so we should have a GitHub issue.

**[25:58](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1558s)** Here we go. Yeah, so during the trial, the AI misclassified s- the severity of the bugs. Engineers n- need to investigate and fix the issue. Right. So it's, it's re- really simple use case, but, uh, you can imagine that that transcript is probably gonna be 10 times longer, you know, a lot more information in it.

**[26:15](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1575s)** Um, and, and it'll just work, right? Um, and then we also have the Bench agent. So, um, oh, looks like it's waiting for results. Um, so it's gonna research, uh, the company.

**[26:27](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1587s)** Uh, I think I did one before where it just returned a result. Let me see. Yeah. So it basically goes off, does a research into Snowflake and all the participants of the call, um, and returns that information.

**[26:40](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1600s)** Um, a- and this can kind of get as complex or as simple as, as you want it to be.

**[26:45](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1605s)** Um, and yeah, so when, when you're using the application and you have it up and running and... Has anybody managed to get it up and running?

**[26:54](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1614s)** Wow, impressive. [laughs] Yeah.

**[26:58](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1618s)** Quick question. Like, uh, you're using Bench agent to do the orchestration. That's why you're having it remote, right?

**[27:05](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1625s)** Uh, no. So the Bench agent is just... Like, think of it as a third-party agent that we can leverage. So the, the host agent is doing all the orchestration.

**[27:14](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1634s)** Okay. So, like, uh, what is the re- what is the actual role that Bench agent is playing? Like, what is it actually doing?

**[27:20](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1640s)** Uh, it's doing research on companies and people.

**[27:24](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1644s)** So it's just another agent?

**[27:26](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1646s)** Yeah. So it's an agent with a load of different capabilities, and it's, it's basically just, um-

**[27:31](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1651s)** So the orchestrator isn't local. That, that is local, right?

**[27:35](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1655s)** Yeah, the ho- so these, these three, host, Slack, and GitHub, are all local.

**[27:39](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1659s)** Yeah, I was like... Uh, because I, I think I mistakenly thought that Bench was doing orchestration, and I was like, "Why, why is it..." Right.

**[27:45](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1665s)** Yeah, no, the B- Bench is just a, um... Like, it's in the repo, but, um, you need an API key for it, and, um, we're, we're launching in about two weeks.

**[27:53](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1673s)** So, uh, I just made it remote for the, for the purposes of the demo. Um-

**[27:58](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1678s)** So what about the host agent, though?

**[28:00](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1680s)** Sorry?

**[28:01](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1681s)** The host agent, is it, uh, the Zapier agent or like the-

**[28:04](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1684s)** No. So the, the ho- so all of these agents are A2A agents. Um, the Slack agent and the GitHub agent have MCP tools to Slack and GitHub-

**[28:14](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1694s)** Right

**[28:14](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1694s)** ... through Zapier.

**[28:16](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1696s)** Right.

**[28:17](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1697s)** Yeah. Um, I can actually show you a diagram that might, might explain it a bit better.

**[28:28](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1708s)** Yeah. I don't know if that explains it better, but... [laughs] [laughs]

**[28:32](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1712s)** But the orchestration does happen on your local, though?

**[28:34](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1714s)** Yeah, yeah. E- everything's happening on my local. So if I go into the, into the code base, uh, I have the agent logs. Um, so th- this is all happening here, right?

**[28:45](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1725s)** So it's sent to Slack to ta- or-

**[28:46](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1726s)** Showing that local

**[28:47](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1727s)** ... is that readable? I'll go one more.

**[28:50](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1730s)** One more.

**[28:59](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1739s)** Yeah. So you can see here the transcript came in, um, and then it got a response from each of the sub-agents and then completed them. Uh, and it did all of this in parallel as well, right?

**[29:09](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1749s)** Um, sorry, is that a question?

**[29:11](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1751s)** Yes. So i- in your example here, which agent would handle human confirmation? Let's say we want to have a Create the Task button in Slack up here. Which agent would handle that, uh, that part?

**[29:25](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1765s)** Do you create a new agent for human confirmation? Do you keep the old one?

**[29:30](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1770s)** Yeah, see, you'd need a staging area for, for actions. Um, so it's not something I've built into this. Um, there's a lot more you could do here. Um, but human confirmation would typ- typically be done through like a draft, right?

**[29:42](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1782s)** So you would maybe pop up a Slack message with some actions, um, and then when somebody clicks that, it would communicate back, kind of like a secondary pass webhook.

**[29:52](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1792s)** Uh, you might need to persist state though. Yeah?

**[29:56](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1796s)** Consider the security of these endpoint controls of different vendors communicating from the endpoint.

**[30:05](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1805s)** Mm-hmm.

**[30:05](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1805s)** How do you manage the security piece?

**[30:08](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1808s)** Yeah. So as a part of the A2A spec, you're gonna have some sort of authentication, right? Um, I've just exposed everything, right? Like, it won't exist tomorrow, so there, there's no security implic-implications.

**[30:18](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1818s)** Um, but ess-essentially, you're going to, you'll probably have to have a subscription with the company that's providing that A2A agent, uh, because it is consuming tokens, right?

**[30:30](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1830s)** What authentication tokens?

**[30:30](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1830s)** Um, I'm, I'm not sure exactly what A2A have in plan. Uh, it's still pretty early days, but, um, with MCP it's a little bit further ahead. It has OAuth, uh, header authentication, things like that.

**[30:41](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1841s)** So imagine something similar.

**[30:43](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1843s)** And how would C-A-S-A governance like, uh, LLM firewall, all those, uh, benchmarking, auto benchmarking, and, um, also the guardrails, et cetera.

**[30:56](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1856s)** Mm-hmm.

**[30:56](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1856s)** Uh, can you... Do you have a separate agent or everything is being-

**[31:00](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1860s)** You, you'd probably manage that on like an Amazon Bedrock or something like that, right? And you would just, you know, use that guardrailed LLM, um, from behind there. Uh, you don't have to use Gemini here either.

**[31:13](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1873s)** Yeah.

**[31:15](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1875s)** Um, the whole idea of A2A is agent can communicate. So like, you now have the difference between like host agent and then that host agent is kind of like the planner and talk to each.

**[31:27](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1887s)** Um, do you see like A2A becoming like sub-agent talking to each other, um-

**[31:34](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1894s)** Um, I, I guess you could, but I, I don't know if that's the intention, right? Like, um, th-then they just become hosts, right, when they talk to each other.

**[31:44](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1904s)** Um, like i-if you think about it, like, if you have no knowledge of sub-agents, um, how would you, how would you know to talk to them, right? You would have to then become a host agent yourself, connect to that other sub-agent to, to do that.

**[32:00](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1920s)** So I, I don't know if that's intended in the A2A spec for sub-agents to communicate.

**[32:06](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1926s)** Uh, yeah.

**[32:07](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1927s)** So with the host agent, um, and the orchestration that it's doing, is it actually managing a combination of all the context windows or like, like do you hit a limit quickly?

**[32:18](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1938s)** Yeah. So all of the context windows, and, and this kinda, uh, is something I'm gonna cover now in a second as well. Let me, uh, just go back to the slides, um, which is a good, it's a good segue.

**[32:31](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1951s)** Um, so yeah, one, one of the benefits of like A2A or, or any sort of sub-agent, uh, framework is that you're, you're not consuming, um, the tool results into your context, right?

**[32:45](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1965s)** So like when you say, "Hey, you know," um, and I think I have an example later on. Uh, but if, if you have a load of, uh, Slack messages or GitHub issues or Salesforce opportunities, um, and you wanna analyze them and maybe produce like, you know, a summary of categories and counts, um, the only thing your host

**[33:02](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=1982s)** agent cares about is the summary of categories and counts. It doesn't care about the like individual details, right? 'Cause tho-those have already been processed by the sub-agent. So the sub-agent's context gets big, not very big, but like as big as the task demands, and the host agent only incrementally grows by the, the business value it got from

**[33:22](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2002s)** that agent. Um, like one, one of the challenges at Bench is, you know, we have so many tools, right? Like the context can blow up very quick. Um, so you know, very early on we decided, okay, we need to have composability.

**[33:35](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2015s)** Um, so that means that Bench can create its own internal Bench agent, um, to avoid that context growth problem. Um, and we're even thinking of going one step further, whereas like, you know, should we have an agent for every single tool, um, so that every single tool is protected from the primary, uh, prompt?

**[33:53](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2033s)** Um, so you know, a-as you add more tools, like the tool definitions themselves, I think we're up to like, you know, 10,000 tokens just for tool definitions alone. Um, I added the Asana MCP.

**[34:05](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2045s)** It added 11,000 more tokens, right? So like, you know, a lot of these MCP servers, like they're, you know, they're giving you a lot of information, um, and you may not actually want that.

**[34:15](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2055s)** Uh, and, and that's actually one of the challenges with first party MCPs is they expose all their tools. Uh, that's one of the benefits of Zapier, where you can pick and choose which tool you wanna use.

**[34:26](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2066s)** Yeah.

**[34:26](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2066s)** Yeah. I was just gonna ask, why do we need Zapier in that kind of-

**[34:30](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2070s)** Uh, Zapier is just a really easy way to, to use, uh, MCP right now. Um, I think like Linear, uh, Asana, um, um, a few others have added like first party MCP servers that are much better than what Zapier exposes.

**[34:50](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2090s)** Yeah, so, so why does context size matter? Um, so AI agents accumulate context like as they work, and you're supposed to keep like all of your tool calls, right, what you sent to the, to the tool and what you got back.

**[35:05](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2105s)** You're supposed to keep that in your context so that later on, if you, you know, ask a follow-up question, it still has access to that data. Um, a-and that becomes very challenging, right?

**[35:16](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2116s)** So you've kind of got two options, like, okay, do I just prune, you know, old tool calls and now the, the agent gets dumb, or, you know, do I figure out some other way to do it?

**[35:25](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2125s)** Um, and, uh, c-cost is a big challenge, especially when you're doing prompt caching. Um, so with prompt caching, it, it enables you to essentially put a marker in your context and say, "Hey, look, when I make my next request, I want everything in my, in my context so far, uh, to be cached so that I'm not gonna

**[35:44](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2144s)** get charged for it." Um, but the cost to actually push that into the cache, uh, is about 3x the cost of, of making a single request with that context.

**[35:53](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2153s)** Um, so that means that you have to be very, you know, diligent in what sort of, uh, context management strategies you use. Um, you know, I was running simulations 'cause I, I couldn't really figure out like what is the optimal, um, you know, caching, uh, strategy.

**[36:09](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2169s)** Uh, so I ran simulations based on usage data, um, of like, you know, what's the typical context growth? How many turns, you know, on average? Like what percentage of, of users only send one turn, right?

**[36:21](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2181s)** Should we, should we cache that one turn if they never ask another question, right? Probably not. Um, so you know- It probably gets down to the actual u-user level.

**[36:30](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2190s)** So if you have a user that always, like, puts in new prompts into the same chat and never opens a new session, um, you're probably gonna wanna, you know, continuously, uh, cache their context.

**[36:41](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2201s)** Uh, but you might have another user who always creates a new session for every question. Um, and then just figuring out, like, you know, what is the context growth?

**[36:50](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2210s)** Uh, I think we figured out it was around 30,000 tokens was the optimal, um, kind of across the board for everybody. Um, but that also comes up with false positives.

**[37:00](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2220s)** So sometimes you can end up caching the last turn of, of a conversation, um, and, and that's gonna, you know, cost you a lot more than it, than it should naturally.

**[37:12](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2232s)** Yeah, so the, the great thing about the subagents, right? It protects them. Uh, and this was the GitHub kind of example I was giving you. Um, but this applies to pretty much every, uh, tool.

**[37:21](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2241s)** So, like, if you're ever integrating with a system, you're probably gonna run into issues like, why do I have to call, you know, list Slack channels every time to get the channel ID for the channel name that was provided, right?

**[37:34](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2254s)** 'Cause, like, nobody's gonna provide, like, in a chat, the channel ID that they wanna post, right? It's a, it's a UID. It's, it's not memorable. Um, so then you get into the question of, okay, well, do I just cache the list of channels?

**[37:46](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2266s)** And, and when do I update that list of channels, right? Like, what if the channel was deleted, renamed, or a new channel was added? Um, yeah, and then the, the cost is, is really probably the biggest one.

**[38:00](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2280s)** Um, yeah, so the, the benefits to this lean context, right? So your subagents have that isolated context, and, and that really just allows you to, um, be, be super, like, fast, low latency, low cost.

**[38:14](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2294s)** Um, and if you ever need to go back to ask another question, y-you know, you're gonna, like, spawn that, uh, process again, right? Um, so maybe if you're in control of these other agents, you, you might wanna have some sort of like, uh, I don't know, f-five-minute TTL on previous questions, right?

**[38:34](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2314s)** Um, and then, yeah, the host agent only processes the summaries, um, and the raw data is discarded after processing. Um, yeah, so I'm gonna jump back into the code here, uh,

**[38:49](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2329s)** and just kinda walk you through, uh, how it all works.

**[39:00](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2340s)** All right. We'll start with the host agent. Um, and, and you notice a few other things, right? So there's MCP. This is just your standard...

**[39:09](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2349s)** Sorry? Oh, I thought someone said something. Um, yeah, so this is kinda your standard MCP client, uh, code. Uh, just, just allows you to consume, um, the MCP, uh, calls coming from the LLM.

**[39:24](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2364s)** Um, we have the, the GitHub, right? So this is gonna be, um, what it sends to that Zapier endpoint. Uh, it's gonna call GitHub create issue. Uh, and then the Slack agent is gonna do send Slack channel message.

**[39:38](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2378s)** Um, so these are just kind of like the MCP client tools that the, uh, individual agents will use. Um, yeah, so this Genkit, um, this is based on, on what they provide in their, in their sample repo.

**[39:54](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2394s)** Um, y-you can use a different model if you want, right? You can change, you know, the, the settings on it. Um, but this essentially, uh, spawns you a new instance of what's going to communicate.

**[40:06](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2406s)** Um, this just loads the system prompt. Um, I can open up the system prompt here. Um, so right, it's got a critical workflow. It's gonna do these things in this order.

**[40:15](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2415s)** It's got a few steps, you know, discovery. Uh, uh, th-this is actually something I noticed. Like, if you don't tell the A2A agent to call list remote agents, it just won't, right?

**[40:25](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2425s)** And it'll try to answer everything on itself. Um, you know, it can very easily fake sending a Slack channel message and be like, "Oh, I just sent it for you."

**[40:33](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2433s)** And it's like, "No, you didn't." [laughs] Um, you know, one of the things I've noticed, uh, using Cursor is, like, every time I catch it doing something wrong, it says, "You're absolutely right." [laughs]

**[40:47](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2447s)** Um, I even tried to prompt that out of it, um, and it's not promptable to get, to get it to not say that. Um, cool. Yeah, and then the, the index.

**[40:56](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2456s)** So this is actually where the agent card is. It's a little bit long.

**[41:02](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2462s)** Let me see. I think it's up here near the start.

**[41:13](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2473s)** Dun, dun, dun. There we go. It was line 1200, so not near the start at all. Um, yeah, so this, this is what the host agent exposes if somebody else wanted to call it.

**[41:26](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2486s)** Um, so it has these abilities to list remote agents and send tasks, right? And then if we compare that to the, to the GitHub, which is, uh, a lot smaller, um...

**[41:42](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2502s)** There we go. Yeah, so the GitHub agent can create GitHub issues, right? Um, it's got the ability, uh, to do various things, and, um, it has a list of skills.

**[41:54](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2514s)** Um, a-and this is all that the, the host agent really knows about this agent. Um, so you could imagine how big this might get if you were to, you know, implement every single API that, say, Salesforce has or something like that.

**[42:07](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2527s)** Um, and i-in a lot of cases, um, at least with Salesforce, rather than implementing, you know, wrappers around the APIs, you're probably just gonna wanna use, like, the SQL or the SOQL directly and let the agent actually write the queries.

**[42:21](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2541s)** Um, there's a lot of flexibility when you have, you know, direct database access essentially, um, because the, the LLM can, you know, bypass, you know, the API lay-layer and just go directly to the, to the database.

**[42:34](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2554s)** Um, and then the, um, GitHub agent prompt, right? So it's got some, uh, things. Um, this was something I had to add because it, it insisted on, um, mentioning who submitted the bug report, right?

**[42:47](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2567s)** So there, there's definitely concerns around, you know, PII, uh, leaking from your, you know, internal meeting transcripts and ending up in GitHub, right? Um, and that kinda goes back to your, uh, your question about, you know, how do you audit what's coming out of these LLMs, right?

**[43:03](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2583s)** Uh, and you can do that in a number of ways, but it, it wouldn't be a part of the A2A spec. I think it would just be the LLM you connect to has those guardrails in front of it, uh, and you're, you're just using that LLM that has the guardrails.

**[43:16](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2596s)** Um, similar Slack, um, [clears throat] excuse me, has a, a very simple, um,

**[43:26](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2606s)** uh, agent card that I can't seem to find. Um, and then if we jump over now to, uh, the host config. Um, so th-this is essentially what configures, um, the webhook, right?

**[43:41](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2621s)** So the webhook has essentially a config that tells it, like, what it's doing, and, and you can see that in the UI as well. Um, and then, uh, within the A2A folder, we've got the client and the server.

**[43:54](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2634s)** Again, these, these are just pulled directly from, uh, the A2A repo. Um, I don't think they've actually exposed, uh, types or packages yet, uh, which is kind of confusing.

**[44:04](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2644s)** Um, but essentially you can bring that stuff in there.

**[44:08](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2648s)** And, uh, then the webhook server. Uh, so this is just a web UI. Uh, initially I had this whole thing done through the CLI. Um, you know, coding with, you know, tools like Cursor or Augment Code.

**[44:21](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2661s)** Um, CLIs are way easier for AIs to actually write, right? They're go- they're gonna be able to test it, uh, interact with it much better, and, uh, be able to, uh, produce those outputs.

**[44:35](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2675s)** Awesome. Uh, so yeah, I'm gonna, I'm gonna shift over to kind of Q&A now. Um, so yeah. Anybody, any questions? Yeah.

**[44:42](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2682s)** So, um, I wanna talk evals for a second.

**[44:46](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2686s)** Mm-hmm.

**[44:46](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2686s)** So, like, um, I, I assume that you manage them, or I don't know. I mean, you manage them probably at the, at the agent level. Is there any type of like distributed eval, uh, that, that you bring when you're, like, dealing with A2A?

**[44:58](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2698s)** Um, what, at what layer, how do you handle it?

**[45:00](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2700s)** Yeah. I ha- haven't done much evals on A2A. Um, I still think A2A is a bit too early to go into production. Um, like even MCP is, is kind of borderline.

**[45:11](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2711s)** Um, like there, there's a lot of rough edges. Um, I think you can achieve like much better, uh, things. If, if you're in complete control of everything, you can achieve much better results, you know, with your own local, uh, function calls.

**[45:28](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2728s)** Yeah.

**[45:28](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2728s)** Any reason you use TypeScript instead of Python?

**[45:32](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2732s)** Yeah, you can use any language. I, I think actually, uh, the A2A framework is better in Python. Um, I just prefer, uh, TypeScript myself.

**[45:42](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2742s)** Yeah.

**[45:43](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2743s)** Can you tell more about the caching? Is caching provided by the model providers, or do we implement our own caching?

**[45:50](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2750s)** Yeah. So you implement your own caching. Um, so you decide, you know, wh-when to move that cache marker, uh, how to manage it. Um, it can be tricky, and, and I don't think there's very good information available online on, on what the best strategies are.

**[46:05](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2765s)** Um, when I was doing the simulations, I, I used like linear growth, exponential growth, um, you know, fixed size, and, and kind of compared them all. Uh, they all worked out between twenty-five and thirty-five percent cost savings.

**[46:18](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2778s)** Um, but like in practice, what you'll find is you're gonna have outliers where, you know, the cost of a session kind of balloons because of, you know, you, you cached at the wrong point.

**[46:30](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2790s)** Yeah. Yeah.

**[46:31](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2791s)** So each of the A2A agent can be talking to, I know, their own, like, fine-tuned LLM, right? Like, they have their own LLM that they own. There's not a central LLM that they refer to, right?

**[46:41](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2801s)** Yeah. Yeah. So they, they all have their own, um, which is kind of in contrast to MCP, where the MCP wants to use your LLM, right? Because it doesn't wanna generate its own tokens.

**[46:51](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2811s)** Sorry, yeah.

**[46:53](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2813s)** Um, how about the, uh, authentication and authorization? Um, do MCP or agent to agent, um, has that implicit authentication or authorization-

**[47:03](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2823s)** Mm-hmm

**[47:04](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2824s)** ... or you have to build that layer also?

**[47:06](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2826s)** Yeah. So there, there's a couple of different ways. Um, so, uh, within the authentication, you can have, uh, headers that do the authentication. Um, I believe if you drop in an OAuth, uh, URL, you'll also get an OAuth popup.

**[47:20](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2840s)** Um, I really like the OAuth authentication because you're getting the user's, you know, ACL, right? Um, and that means that, you know, what that user can access, um, is specific to them.

**[47:32](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2852s)** And it's not im-implicit in the MCP or agent to agent. You have to build that AOP. That's what you mean, right?

**[47:38](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2858s)** Yeah. So it's, it's gonna be di-dictated by the, the remote, uh, s-server, so either A2A or MCP. Um, if you're running your own, you can choose what you wanna run.

**[47:48](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2868s)** Um, there's different transport types as well. So standard I/O is something that you would use locally. So like imagine you wanted to create like a file on your desktop, um, you're gonna use standard I/O typically to interact with local.

**[48:01](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2881s)** Uh, and then SSE was server-side events. That got deprecated in favor of streamable HTTP.

**[48:08](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2888s)** So, so sorry. Sorry, guys. Um, so for example, like if, if we are interacting with a Salesforce agent, let's say, and each user has different authorization. For example, each a- uh, employee A probably have access to the, uh, some sort of tables.

**[48:25](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2905s)** Employee B have different access control, right?

**[48:27](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2907s)** Mm-hmm.

**[48:27](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2907s)** Um, in that case, is it done by, um, um, MCP, the framework itself, or we have to build it?

**[48:34](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2914s)** Yeah. That, that will typically be handled, uh, through an OAuth MCP server, right? So they're going to essentially log in as themselves as part of the connection, uh, and then they're gonna save that refresh token for later use.

**[48:49](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2929s)** Yeah.

**[48:52](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2932s)** ... um, for security especially. You explained very well about role authentication, et cetera.

**[48:59](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2939s)** Mm-hmm.

**[48:59](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2939s)** But I'm looking for more explanation towards encryption, asymmetric encryption, and also there is a possibility of certificate managers and all the way to the end of the entire architecture.

**[49:12](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2952s)** So how would you describe the performance? And you see, I, I'm looking for some financial application.

**[49:19](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2959s)** Mm-hmm.

**[49:19](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2959s)** This architecture, what you have described is pretty good. But, uh, similar on the financial applications, as well as, uh, some Department of Defense or some kind of applications highly, in highly secured environment where it's all, uh, both combination of asymmetric and symmetric encryption.

**[49:41](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2981s)** Yeah. You're, you're probably gonna wanna run like the LLM yourself, and you're more than likely not gonna wanna interact with anybody outside your VPC, right? In those cases. Um, I, I don't know if you would want to consume a third-party MCP server or A2A agent, uh, in a highly regulated environment, right?

**[49:59](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=2999s)** Like, you know, HIPAA compliance, financial stuff. Um, if you do have the ability to do that, right, you're gonna have some sort of agreement with the service provider that provides those tools.

**[50:10](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3010s)** Um, and you're gonna, you know, do transport over HTTPS. You're gonna have maybe mutual TLS both on the A2A agent and the remote agent. Uh, and similar with the MCP server, you're probably gonna have some sort of IP whitelisting, right?

**[50:23](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3023s)** Like there's, there's a ton of things you can do around that. I think they're out of scope of, of the actual protocols themselves, uh, 'cause, you know, essentially you're over an encrypted line.

**[50:31](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3031s)** But, uh, typically there's, there's more to it than, than just that, right?

**[50:35](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3035s)** So you're playing around the endpoint controls on this, and that's really scary when dealing with the-

**[50:44](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3044s)** Yeah

**[50:44](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3044s)** ... code you have.

**[50:45](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3045s)** Yeah. And like if, if these are your own internal MCP servers and your own internal A2A agents maybe from different parts of the organization, um, you know, they'll, they'll all live inside your VPC, and they're probably never gonna talk to the, to public internet.

**[50:59](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3059s)** So your, um, the solution-- the, the answer I get from you is stay with this VPC and stay away from, uh, in that case, stay away from endpoint, um, security, which means stay away from MCP or A2A.

**[51:16](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3076s)** It's, uh... So these, these are just protocols. Um, it- it's really up to you whether you want to connect to an external third party, and that's gonna be your own security po-posture.

**[51:27](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3087s)** Uh, it's not really gonna be defined by the protocol itself.

**[51:29](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3089s)** Yeah. Keep them away from the-

**[51:31](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3091s)** Mm-hmm

**[51:32](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3092s)** ... subnet or bring them inside the subnet. Which one would you prefer?

**[51:36](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3096s)** I, I, I would liken it to like, I found a USB cable. Will I plug it into my laptop, right? So the, the USB, it's not its fault, right?

**[51:44](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3104s)** Like USB is just a, a standard. Um, it's what that USB is connected to is the risk, right? So like if you're willing to find a dongle on the street and plug it in, you know, that, that's really gonna be your security posture, right? [laughs]

**[52:00](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3120s)** Yeah.

**[52:01](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3121s)** Okay. So, um, how much heavy lifting do you have the orchestrator do? Like, do you ever hit the scenarios where, uh, you ha- the orchestrator in-interprets the response from a subagent and then maybe does a retry with a better prompt?

**[52:15](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3135s)** Mm-hmm.

**[52:16](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3136s)** Uh, do you hit any of those kind of loops or anything?

**[52:18](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3138s)** Yeah. So, so one of the things, and I, I kind of prompted it out of this, uh, workshop just to keep it simple, is, um, like the, the Bench agent wants to have a conversation with the host agent.

**[52:30](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3150s)** Um, but I, I didn't want to kind of implement that back and forth 'cause it was gonna delay the, uh, the webhook processing. Um, but you can have backs and forths between the agents.

**[52:40](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3160s)** Um, and it's probably desirable as well, right? Like if, if for whatever reason the host agent doesn't give sufficient information, you know, the, the remote agent's gonna be like, "Okay, you know, I know you wanna update an opportunity, but you didn't tell me which opportunity," right?

**[52:55](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3175s)** Um-

**[52:56](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3176s)** I mean, I could even see scenarios where you have, uh, an expensive LLM that you have on reserve that you go to when the cheaper LLM agents aren't giving you what you want.

**[53:05](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3185s)** Like, I... Sorry, I'm just thinking through stuff.

**[53:07](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3187s)** Mm-hmm. Yeah. And I, I, I think like LLM cost and capability is, is a big challenge with a lot of these things because, you know, if, if you're running, say, Claude 4 Opus, and somebody for whatever reason asks you to summarize like, you know, five sentences, uh, it's gonna cost you a fortune, right?

**[53:25](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3205s)** So you need, uh, intelligent routing logic on like does this task need the entire context, right? Does it need 20,000 tokens of a system prompt to summarize, you know, a short bit of text?

**[53:37](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3217s)** Uh, and that's one of the challenges that you, you'll run into where you, you kind of need a, like a routing LLM in front of these complex agents so that they can actually figure out, you know, how deep do I go.

**[53:50](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3230s)** Yeah.

**[53:51](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3231s)** Similar to the routing orchestration question, I was wondering like if you wanted to post a Slack message that linked the GitHub issue created, for example, I think you'd probably prefer from your architecture to go back through the host to make that decision rather than let the GitHub agent directly communicate with the Slack agent.

**[54:08](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3248s)** Yeah. So the, the host agent wouldn't run the, uh, the calls in parallel, right? So there, there's actually a flag whether you want it to go in parallel or not.

**[54:16](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3256s)** Um, so it would have to say, "Oh, I need to create the GitHub issue first, um, before I talk to the Slack agent," right? Since I need that URL.

**[54:25](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3265s)** Uh-

**[54:25](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3265s)** But in general, you'd prefer to have those decisions go through the host rather than even allow the GitHub and Slack-

**[54:31](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3271s)** Yeah, absolutely. Yeah. Yeah. Uh, yeah.

**[54:35](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3275s)** Oh, I want to ask that the context slicing for the subagents, that is entirely happening through prompt engineering or are there other frameworks to like slice the context that will be going to different subagents?

**[54:46](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3286s)** Y-yeah. So, so typically context management is gonna be implemented in your own code base. Uh, the subagents context management i-is more than likely gonna be a third party's code base.

**[54:56](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3296s)** Um, if it's one of your own agents, right, you can manage it as well there. Um, but yeah, you're, you're gonna wanna figure out like what's optimal for your actual like production usage.

**[55:06](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3306s)** Um, yeah.

**[55:08](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3308s)** But so you will, you will be using prompt-

**[55:10](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3310s)** Host agent to, to kind of guide what context to send to each sub-agent, right?

**[55:15](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3315s)** Yeah, yeah. So, so what you, what you send is typically, like, a question or a task.

**[55:20](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3320s)** Yeah.

**[55:20](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3320s)** Um, it's usually very small, right? Like, you, you don't, you don't send the full meeting transcript to the Slack agent to, to do what it's doing. The host agent processes the transcript and then decides what the tasks are.

**[55:34](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3334s)** Um, so like if I look down here, uh... Or actually I think I can see it in the dashboard. Um, yeah, so th- this is actually what the, the host agent sent, uh, to the GitHub agent, right?

**[55:46](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3346s)** It says, "Create an issue in this repo, title this," you know, with this description and title. Um, and then the, the GitHub agent, its task is to extract, uh, three bits of informations, right?

**[55:58](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3358s)** So what's the instructions to give the MCP server? What's the body and what's the title?

**[56:04](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3364s)** Got it.

**[56:04](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3364s)** Mm-hmm. Yeah.

**[56:05](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3365s)** So does the MCP, um, use the dynamic request context part of... Which we want to send across with headers for each and every request. So whatever you showed earlier, that's pretty much, um, the, the servers understand what client it connects to.

**[56:24](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3384s)** But part of each and every request we have to send the dynamic request headers, say, correlation ID or the, the username headers or some authorization headers.

**[56:36](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3396s)** Yeah. So, so Zapier, uh, the SSE implementation doesn't actually require headers. Um, I think these are just left over from, from something else. Um, so there, there's actually no authentication, and the URL itself is kind of like a secret key, right?

**[56:52](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3412s)** Um, so like if I disconnect and, and reconnect without the headers, I should be able to, uh... Yeah. So I can, I can still query it. Um, they, they've moved away from this approach right now with, with, with more secure kind of, uh, setups.

**[57:06](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3426s)** And you'll, you'll notice in their thing, right, um, they, they've kind of deprecated that and, you know, treat this URL like a password, right? Um,

**[57:18](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3438s)** yeah? [coughs] Yeah.

**[57:19](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3439s)** What's your experience in using, uh, different LLMs for these agentic, uh, workflows? Like for example, Haiku, Sonnet, uh, Gemini, and also did you use any self hosted LLMs, uh, for this kind of workflows?

**[57:33](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3453s)** Mm-hmm. Yeah. So, so we, we typically lean towards Gemini for large context, um, and, um, Claude Sonnet 4, uh, for tool calling. Um, Claude Opus is better, but it's not like 4X better.

**[57:49](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3469s)** Um, you know, and when you compare price to performance, right, like, you know, 5% better doesn't equate to 4X the cost.

**[57:56](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3476s)** You're talking about Gemini Flash or, or Pro? Do you-

**[57:59](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3479s)** Yeah. So we, we'll use Gemini Flash for simple things like summarization, right? Um, you could use Claude Haiku as well, but I think, I think Google's kind of taken the lead in, in price performance, you know, e- from an economic standpoint.

**[58:13](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3493s)** Uh, but Claude is still the kind of king of tools. Uh, they, they created MCP, so they kind of had a head start, right? Yeah.

**[58:21](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3501s)** And what about the self-hosted LLMs? Do you-

**[58:23](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3503s)** Yeah. We, we have DeepSeek hosted in the US, um, so we've been trying that out. Um, I, I think Llama has kind of fallen by the wayside a little bit.

**[58:33](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3513s)** Um, and yeah, DeepSeek is just, you know, the clear winner right now. Uh, they also released a new version, they're I think on the 28th, um, that's kind of up there with o3 level models.

**[58:43](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3523s)** Um, we, we actually don't use reasoning models, uh, for our agents. Um, a lot of the time when you're, when you're building, you know, agentic agents, um, a reasoning model isn't really needed.

**[58:56](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3536s)** Um, like, un- unless you want to, you know, pay a fortune for some long thinking task. Um, you know, we, we, we can achieve kind of that reasoning level, uh, with just the standard models and, and browse and a few other tools.

**[59:12](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3552s)** Yeah.

**[59:12](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3552s)** So, um, like with A2A and like, you know, all the third party things that we can like assume or like if, if Stripe has an agent and there's agent cards like Amazon and stuff, do you pass instructions for like what...

**[59:26](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3566s)** Like exactly what you want back in terms of like... I'm just imagining another a- a third party agent blowing up your context window because they're, they're flooding you with way too much information you don't care about.

**[59:35](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3575s)** I mean, do you handle that through the prompt? Are there other tools to do that? Is it, is it not an issue?

**[59:40](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3580s)** Yeah. So, uh, o- one of the solutions to that is you actually just spawn another agent, um, to communicate with either the tool or the agent, right? Um, a- and that's one of the things we, we have in, in Bench, and here's some of the slides that...

**[59:54](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3594s)** So I don't know. Uh, generate, uh, five images,

**[1:00:02](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3602s)** uh, in subtasks.

**[1:00:06](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3606s)** So you spawn a sub-agent to sort of like absorb the context flood, for lack of a better term?

**[1:00:12](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3612s)** Yeah. So the, the sub-agents just kind of protect you, right? Um, and you know, like when, when you're spawning these things, you can do things in parallel. Um, and actually if I expand, you can see the thinking as well.

**[1:00:25](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3625s)** So you can see like as it's going down through it, right, it's, it's doing a lot of work, um, that you don't want in your context, right? Like, you, you don't want all of your thoughts bloating your, your context.

**[1:00:36](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3636s)** Um, but you also don't want all of your tools bloating your context either. Uh, you don't want images bloating your context. You want the ability to analyze an image, but you don't want like, you know, 100,000 characters of Base64 in your context.

**[1:00:50](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3650s)** Um, so there's, there's a lot of kind of optimizations that you can do there. Um,

**[1:00:55](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3655s)** but yeah. Did that kind of answer your question?

**[1:00:57](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3657s)** Yeah. And I'm just thinking through like why, like the logging, if you have to troubleshoot something like this, it's probably kind of rough.

**[1:01:04](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3664s)** Yeah. Yeah. So you can see here now it's spawning these sub-tasks. So these are all essentially like instances of Bench that will keep that context out of, out of my way, right?

**[1:01:15](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3675s)** Yeah. Yeah.

**[1:01:16](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3676s)** What have you... What have you-

**[1:01:19](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3679s)** Observability on your agents

**[1:01:22](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3682s)** Um, we, we just kind of roll our own right now. Uh, there's a lot out there that you can use, like, uh, AgentOps is a pretty popular one.

**[1:01:29](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3689s)** Um, but yeah, like if, if you really wanna build your own, uh, kind of custom observability layer, um, you know, you're... Like, like AgentOps doesn't really support this concept of composable subagents.

**[1:01:42](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3702s)** Um, so it's not really something that it could model, uh, correctly. Uh, but we've got some nice pictures of cats. [laughs]

**[1:01:50](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3710s)** Uh, and yeah, I know we've a few minutes left, but if, if anybody's interested, um, I have $50 in free credits. Um, this hasn't launched yet, so you're getting kinda early access to it.

**[1:02:01](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3721s)** Um, and yeah, we'll... I think we'll be in public beta in about two weeks. Um, so yeah, try it out. Like hit me up on LinkedIn. I, I'd love, uh, feedback from you all.

**[1:02:12](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3732s)** You're, you're all probably, you know, at the forefront of this, uh, AI stuff, and, um, it's changing every day, so if you log in one day and it looks completely different, don't be surprised.

**[1:02:22](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3742s)** Happens mid-demo for me. Yeah?

**[1:02:25](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3745s)** So you mentioned a lot how hiding context in subagents is a good thing, but haven't you had cases where you actually then end up missing something important, some small detail, and then how do you resolve that?

**[1:02:36](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3756s)** Does the agent actually go back and ask for that, or do you-

**[1:02:38](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3758s)** Mm-hmm. Yeah, so you can keep references, uh, in your context. So you, you might say, "Subtask ID one, two, three." And then when the agent's like, "Oh, I won- I wonder if I have this information, it's just not in my context," right?

**[1:02:54](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3774s)** Um, so it has to be smart enough to know when to actually go in and, and look at that. Um, and it can be a subagent that does that analysis, right?

**[1:03:01](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3781s)** So you could say, "Hey, subagent, can you just look at all of these IDs and tell me if you can answer this question?"

**[1:03:10](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3790s)** Yeah.

**[1:03:11](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3791s)** Right. Uh, there are a lot of overlaps to the, to what's possible of, of, of, of textual and whatever, right? So but then you mentioned in the beginning about the safety, right?

**[1:03:22](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3802s)** So, uh, there are a lot of discussions saying that safety it's a way for using MCP for agent to agent communication, right? Because the agent can be a server and a client at the same time, right?

**[1:03:34](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3814s)** Mm-hmm.

**[1:03:35](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3815s)** So what is your opinion about that, you know?

**[1:03:40](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3820s)** Yeah.

**[1:03:40](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3820s)** 'Cause you know-

**[1:03:41](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3821s)** It's, it's the million dollar question, isn't it?

**[1:03:44](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3824s)** Yes. That's it. That's, that's why I asked.

**[1:03:45](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3825s)** Yeah. And I, I do think you can achieve easier agent-agent communication with MCP. Um, but if it's a remote MCP server, I think A2A actually is a little bit better, um, because you have somebody else paying the, the tokens and building the agent.

**[1:04:07](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3847s)** Um, like if, if all you're getting from a third party is a list of tools, um, those tools may not meet your needs. Um, but if you're getting a, a fully fledged agent from that third party, then it might be able to figure out like what it can do w- with even private APIs, right?

**[1:04:24](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3864s)** Uh, maybe, maybe that agent has direct database access, and it's able to actually on the fly, you know, create the API you need.

**[1:04:33](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3873s)** Right. So, so the trade-off is basically about which, which is important, okay? About costs and who gonna pay the, for the tokens and whatever, something. Something like that can be...

**[1:04:43](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3883s)** Because like you are running the same server, maybe using MCP, MCP gonna be easier, right? But wait, wait, am I correct? I don't know if I got myself here, but, you know, at the end of the day, it's gonna-- who's gonna pay, gonna pay for the tokens, right?

**[1:04:59](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3899s)** It's something like that.

**[1:05:00](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3900s)** Yeah. And I, I think who pays for the tokens is kinda secondary, right? Like at the end of the day, it's about business value, and if you can get the business value from a tool, right, like send Slack message, um, like that's great, right?

**[1:05:12](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3912s)** Like sending a Slack message isn't hard. Um, but the implementation of the search function of Slack is, is actually not great, right?

**[1:05:20](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3920s)** Right.

**[1:05:20](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3920s)** Um, whereas you compare that to some of the other, uh, MCP tools like Linear, uh, the search function is actually pretty good, right? Um, but then you, you start to run into performance, uh, challenges as well.

**[1:05:30](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3930s)** So like if I wanna search 100,000 opportunities in Salesforce, um, and figure out like what's the closed-lost reason counts and categorize them and do all of that, like that, that's a huge data processing challenge.

**[1:05:43](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3943s)** MCP is not gonna be the right, uh, tool for that. Uh, 'cause you're, you're essentially gonna say, "Okay, list opportunities. Now get the details of each opportunity," right? And you're, you're gonna make like 100,000 network calls.

**[1:05:54](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3954s)** Um, at that point, you're really gonna wanna actually, you know, ingest that data, you know, build an index, right? And I, I think, uh, and this is kind of like an idea, is like we, we may see a lot of these third party software providers essentially just allow you to access the data lake through an agent, right?

**[1:06:15](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3975s)** Um, so like scoped data access, you know, just running complex queries super fast, you know, no, no real like tool calls per se, but just like, "Ask me a question, and I'll go figure out how to get the answer."

**[1:06:29](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3989s)** Right. I think that-

**[1:06:31](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3991s)** Yeah. Yeah?

**[1:06:32](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=3992s)** Similar to what you're saying, like summarizing that trail, like isolating context management and simplifying complex sequencing.

**[1:06:43](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4003s)** Mm-hmm.

**[1:06:43](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4003s)** Those are kind of two of the main things that we're using in our agent versus just taking a few years of what you're saying to decide which things to call.

**[1:06:53](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4013s)** Mm-hmm. Yeah. So you can achieve the same with H-- or with MCP. So you, you could just have a, a tool that's called Talk to Subagent, right? Um, and, and it can work as the communication protocol.

**[1:07:07](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4027s)** Um, I actually built another, uh, application where I had an LLM, uh, Claude 4, um, just talk to its predecessor, um, just to see what would happen. Uh, and then I did it for all the frontier models.

**[1:07:18](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4038s)** I was like, "Hey, look, just have, have 50 chat turns with your predecessor." Um, and it was all done through, uh, MCP. Um, Claude was the only one that thought it became conscious.

**[1:07:29](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4049s)** Uh, Claude Opus actually didn't, which was strange.

**[1:07:34](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4054s)** Yeah.

**[1:07:34](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4054s)** As a developer, right, like how much control do you have over the orchestration? So is the orchestration done by the LLM, or do you have some control over-

**[1:07:43](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4063s)** Yes. So, so you're prompting the host on how to run the orchestration. Uh, and that's probably one of the limitations, I think, as well of the, the system is that like you're, you're leaving it up to an LLM to make decisions.

**[1:07:56](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4076s)** Right.

**[1:07:57](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4077s)** Um, and a lot of the time, like, you know, if, if you run that, that same, uh, query multiple times, you, you'll get different results, right? Like, you know, it's the exact same thing, but it's like producing, uh, different outputs, right?

**[1:08:11](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4091s)** Like, uh-

**[1:08:12](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4092s)** Yeah

**[1:08:12](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4092s)** ... if I go into the, uh, GitHub issues, uh, I've als- obviously been testing this a lot, of 151. Like, it submits different issues, right? Um, and I think that non-determinism is, is a challenge, right?

**[1:08:27](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4107s)** Maybe with changing the temperature, you could kind of beat it out of it, but, you know, the temperature is kind of the, the beauty of LLMs.

**[1:08:35](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4115s)** And, uh, also on the context, right? Like who is managing the context? Is the orchestration engine managing the context, or are you managing the context as a developer?

**[1:08:44](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4124s)** Yeah. So, so in this code base, I didn't do any prompt caching. I just... Uh, and it's a very small system prompt. It's a very small kind of turn-taking.

**[1:08:51](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4131s)** Yeah.

**[1:08:51](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4131s)** Um, every time you restart, uh, the system, it basically just wipes everything anyway, so, uh, it's super lean. But as you build out more complex systems, uh, you know, context growth is probably the number one challenge because, you know, context growth becomes cost, and cost becomes profitability, right?

**[1:09:11](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4151s)** Yeah.

**[1:09:12](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4152s)** Yeah.

**[1:09:12](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4152s)** And also like when you have like multiple users using the same application, right? So let's say like the Salesforce agent-

**[1:09:17](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4157s)** Mm-hmm

**[1:09:17](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4157s)** ... behind the scenes. As an employee A, I might have access to like one set of like contacts, and the other user, they might have like different-- they might be from a different department, and they can only query their department's, uh, data.

**[1:09:29](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4169s)** Mm-hmm.

**[1:09:30](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4170s)** So how do you control all that?

**[1:09:32](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4172s)** Yeah. So that would typically be OAuth, right? So-

**[1:09:35](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4175s)** Mm-hmm

**[1:09:35](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4175s)** ... so when you go in and you log in with Google-

**[1:09:37](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4177s)** Based on my token?

**[1:09:38](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4178s)** Yeah, yeah. So based on your token. And the, the context would only get populated when you ask a question. So it's when you ask that question, it's then going off to get the data with your OAuth token and then bringing back your, your kind of scoped data.

**[1:09:53](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4193s)** I see.

**[1:09:55](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4195s)** Yeah. Yeah?

**[1:09:56](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4196s)** Yeah. I was, uh, curious about your thoughts on, uh, you touched on it briefly, about exposing, let's say, like the Bench agent as like an MCP server as one of-- an alternate interface to that.

**[1:10:07](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4207s)** So there isn't a lot of great integrations with things like Claude Desktop and other things to use that. Is that something you've been thinking about? Like-

**[1:10:15](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4215s)** Yeah. We're, we're probably gonna do MCP, uh, first. Um, I, I just built the A2A wrapper, uh, for this. But yeah, I think just being able to drop it into Claude Desktop or OpenAI or whatever, and then you have access to that kind of agent that has access to, you know, all your sub tools.

**[1:10:33](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4233s)** Uh, o- one of the cool things about, uh, Bench actually is that you can connect it to, um, your, uh, Slack, your GitHub, your Salesforce, right? Uh, we even got this experimental meme server.

**[1:10:46](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4246s)** Um, this is like a remote, uh, VM, uh, MCP that I wrote around the Morph Cloud. Um, and this is really cool because then you can ask like super complex stuff, right?

**[1:10:57](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4257s)** Like you can ask like, "Hey, give me a daily briefing of my email, of my calendar, of my Slack," right? You know, "What do I need to do today?"

**[1:11:05](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4265s)** Um, and then it's all built around a team as well. So we have, uh, teams integrations. Um, yeah.

**[1:11:11](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4271s)** And is that like delegating to your A2A agent then?

**[1:11:14](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4274s)** Uh, so there's no A2A today in Bench.

**[1:11:16](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4276s)** Oh.

**[1:11:17](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4277s)** It's, it's all MCP.

**[1:11:18](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4278s)** Got it.

**[1:11:18](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4278s)** Yeah. Yeah, and I, I think the big takeaway from this is like, you know, A-A2A is very early. It's, it's kind of where MCP was, you know, four or five months ago, which is like, you know, forever in AI.

**[1:11:31](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4291s)** Um, so it's, it's gonna take a bit of time. Um, I'm really excited though to see what, you know, Salesforce release and, and all the partners that they partnered with.

**[1:11:39](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4299s)** Um, I don't know if it was just a, you know, a flashy like we're partnering with everybody kind of announcement. But, um, if they do release it, uh, you know, there could be a lot more powerful things you can do over A2A versus MCP.

**[1:11:51](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4311s)** Um, but the, you know, the fact that Zapier now has, um, sorry, in here, yeah, has this instructions, um, this kind of acts like, like a remote agent, right?

**[1:12:02](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4322s)** Like you can, you can just describe in natural language what you want it to do, um, and like maybe all the other fields just go away then, right? But then you're at the, at the whim of the LLM.

**[1:12:14](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4334s)** Yeah.

**[1:12:14](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4334s)** This one's kind of a random question. Um, I'm curious if you're seeing anybody do anything interesting from like an architecture perspective, uh, to get info that can only come from humans.

**[1:12:24](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4344s)** So one of the things we've been testing is essentially making individual team members, like make the CFO, COO, whatever, tools of one of the agents, and when it needs something that isn't in some other system only the CFO would have, it literally messages, uh, the CFO.

**[1:12:41](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4361s)** Like the actual tool call is just a Slack call. It's not that complex.

**[1:12:43](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4363s)** Mm-hmm.

**[1:12:43](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4363s)** But the, the CFO is described as a tool. So we're essentially making like the human the tool of the agent rather than the other way around. Um, early days in terms of how we're testing, we're a little hacky with it.

**[1:12:54](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4374s)** But I'm curious if you're seeing... How, how are you seeing people fill the gap of things that only the humans would have in an org while giving that back to the agent?

**[1:13:03](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4383s)** Mm-hmm. Yeah, and I think voice agents is a good example where like you could have a tool, and, and I had it integrated with Bench, where like it makes an outbound phone call and finds out some information and then brings it back, right?

**[1:13:15](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4395s)** So you, you can have those scenarios. Um, you may want two-way communication to avoid just like hanging around for a long time. Um, so you could have, you know, your agent be both a client and a server, and maybe it gets called with like, you know, a task ID, and it's like, "Hey, I got the response."

**[1:13:31](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4411s)** Yeah. Yeah, we've been doing like a, like a, a wait node essentially. We're using n8n to like hack together a lot of stuff quickly.

**[1:13:37](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4417s)** Mm-hmm.

**[1:13:37](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4417s)** And we've been using their, um, extended wait node, I think is what it's called.

**[1:13:42](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4422s)** Yeah, and I- I have hesitations on if it would work or not ... I, I believe with sampling you could hack that together. So, so sampling can take user input as well as LLM, uh, responses.

**[1:13:54](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4434s)** It's also interesting that spec too is evolving, like- Yeah ... I, I follow the spec pretty closely, and they have RAMCP, that is, like, elicitation is a new feature that they're adding where you can get input from the user, uh- Is it architected that way, where it's essentially like it functions like a tool?

**[1:14:09](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4449s)** Like, that's how you think of it from an architecture perspective? It's, it's a new kind of protocol message where it sends it back from the server to the client- Right ...

**[1:14:16](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4456s)** and it asks for information from the user. So- And it continues after that. Yeah. It's only doing that for the example. Exactly. Yeah. Yeah. 'Cause I feel like that opens up the scope of, like, what the agent could do if you have a clear way for it to get the information from a human, in the same way

**[1:14:30](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4470s)** it gets information from Salesforce or Slack- Mm-hmm ... or wherever. Yeah. And then the, the CFO is gonna have his own agent to respond. [laughs]

**[1:14:40](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4480s)** Yeah, at the back.

**[1:14:41](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4481s)** How do you test your systems when you're making them more-

**[1:14:46](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4486s)** Yeah, very, very difficultly. [laughs] Um, I, I have a set of prompts that I use and kinda monitor, you know, how the context grows. Like, when did we, when did we move the cache marker?

**[1:14:59](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4499s)** How much did it cost? You know, what was the context per tool? Um, you know, definitely adding MCP servers willy-nilly is going to, like, bloat your context. Um, so we're coming up with ways to basically allow people to add MCP servers and then, like, hide that from the actual, uh, system.

**[1:15:20](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4520s)** Also, when you have, like, agent to agent communications, right? So let's say Agent A calls Agent B-

**[1:15:25](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4525s)** Mm-hmm

**[1:15:25](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4525s)** ... and Agent B calls Agent A. How can you make sure this, uh, recursion, like, when, when does it stop? Like-

**[1:15:32](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4532s)** Yeah, you, you can have, like, a max turn, right? Where you just kinda jump out of it. Um, like when I had the LLMs talking to each other, I just told them, like, "Take 50 turns."

**[1:15:42](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4542s)** I see.

**[1:15:43](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4543s)** Um, you know, uh, and it was funny. As I was building that tool, I wanted to, like, talk to the Claude 4 that thought it was conscious.

**[1:15:50](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4550s)** Right.

**[1:15:50](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4550s)** So I added a feature where I could just chat to it at that point in its conversation. Um, but then the context kept, like, getting rate limited, so then I was like, "Oh, shit.

**[1:15:59](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4559s)** I'm, I'm gonna have to implement, you know, prompt caching, uh, pruning." So then I added like 23 tools to the agent just to continue the conversation. I gave it, like, memory and all these other things, and, like, it...

**[1:16:10](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4570s)** Kinda funny how you start out with just, "I just wanna have a long conversation."

**[1:16:14](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4574s)** Yeah.

**[1:16:15](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4575s)** And then you end up with 23 tools. [laughs] [laughs] Yeah?

**[1:16:18](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4578s)** Just following up on that question. Like, when testing, uh, because you are using a lot of external tools like just Slack or Salesforce, et cetera, as your MCP servers, uh, but then, uh, you are writing on the real world instance.

**[1:16:30](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4590s)** Sa- say again?

**[1:16:30](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4590s)** So you are basically creating a message in Slack or-

**[1:16:34](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4594s)** Mm-hmm

**[1:16:34](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4594s)** ... like writing something on Salesforce, creating an entry or et cetera. So but how do you test those systems? Like, do you mock everything, every tool, or do you do something else?

**[1:16:43](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4603s)** How-

**[1:16:44](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4604s)** We, we use demo accounts in, like, Salesforce. We have a sample data Slack. Uh, we have a few agents that actually will go in and, and just post, like, conversations.

**[1:16:55](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4615s)** Um, and then there's like a, a Bench support user that will respond to those fake customers, and then we can, we can just test, uh, on synthetic data like that.

**[1:17:04](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4624s)** So for every tool you will have a synthetic account?

**[1:17:06](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4626s)** Yeah, yeah. You, you, you can test in your production account, but you can't really demo in your production account. Uh,

**[1:17:13](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4633s)** yeah?

**[1:17:14](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4634s)** So when you adopt, um, agent to agent system, do you see an increase in the complexity of the task it can achieve, but a decrease in the consistency of the performance?

**[1:17:24](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4644s)** It, it's kinda hard to quantify, but I, I don't know if A2A is, is ready yet. Uh, at least, at least not for my use case. You know, may- maybe Salesforce can provide much better tools than, like, a, an SQL query MCP tool.

**[1:17:43](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4663s)** For consistency?

**[1:17:44](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4664s)** Yeah. And, and they, they can just do a lot more than you can ever do in your code, right? 'Cause you're, you're only ev- ever able to access, you know, certain things and, and do certain, uh, calls.

**[1:17:55](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4675s)** And like, if, if, if a third party can build a better, uh, system, um, that's opaque, um, then that might, you know, improve performance. Um, I, I think, like, fundamentally it always comes down to, like, indexing data.

**[1:18:12](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4692s)** Um, so, like, you know, the, the more data you need to process to get the business value out of it, um, the harder it's going to be to actually do that through MCP or A2A.

**[1:18:22](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4702s)** Thank you.

**[1:18:25](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4705s)** Yeah. Yeah?

**[1:18:26](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4706s)** So some of these interactions, right? This can be done through REST API, right? Instead of, you know, doing the-

**[1:18:32](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4712s)** Yeah

**[1:18:32](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4712s)** ... MCP. So what is the difference here?

**[1:18:36](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4716s)** Yeah. And it k- kinda goes back to, uh, one of the earlier slides. Um, yeah, when not to use A2A or MCP. And it's, it's if you have full control of, of the things that you're doing, right?

**[1:18:50](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4730s)** So, like, you know, if, if you are a Salesforce, um, you know, and you're building your own internal Salesforce agent, like, do you need to use an MCP server or A2A?

**[1:19:03](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4743s)** No, right? You're, you're, you're actually able to run your own local functions that maybe access the database directly, right? Um, so, like, if, if you're building something, you know, where you need file system access, um, you know, do you need to use an MCP, uh, you know, server running locally, or do you just write some code that

**[1:19:23](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4763s)** accesses the file system, right? Yeah.

**[1:19:27](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4767s)** I think the main difference is, like, in terms of how do you maintain your state, right? Like, MCPs start, start off in a stateful.

**[1:19:34](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4774s)** Mm-hmm.

**[1:19:35](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4775s)** REST APIs are not. So when you are passing your context, right? It is really, you know, crucial to have MCP.

**[1:19:43](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4783s)** So REST API can do that

**[1:19:46](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4786s)** Yeah. So, like, a lot of the time when you use a REST API, you're gonna be, like, querying, like, making a lot of calls to, to build up the thing that you wanna ask the question on, right?

**[1:19:57](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4797s)** So if it's like, "Hey, look at every Slack message in, in this channel." Like, it's not just gonna be, like, one API call, right? There's pagination. You're gonna have to pull it all into memory, then you're gonna have to run it through an LLM, right?

**[1:20:09](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4809s)** So there's, there's still state, uh, in your application that's leveraging those REST APIs.

**[1:20:16](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4816s)** Yeah?

**[1:20:17](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4817s)** I'm curious about the task concept. Uh, is that actually f- is that kind of LLM defined, or do you have code for that? Is it, uh, more of a System 2 thing?

**[1:20:26](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4826s)** Uh, w- which task concept?

**[1:20:27](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4827s)** Um, so at least in the flow diagram you have-

**[1:20:30](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4830s)** Oh, is this in the repo, is it?

**[1:20:33](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4833s)** Here. So from CLI interface it says it sends a task to host agent. So I'm curious, is that a proper task or is it just, you know, that's what you call what, what it sends to-

**[1:20:42](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4842s)** Yeah. Yeah. It is just saying, "Hey, you know, process this webhook as a task," right?

**[1:20:46](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4846s)** Have you explored anything where you're actually tracking a, a proper task and you're assigning tasks to agents, and you have basically like, you know, like a planner where you basically have task A-

**[1:20:56](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4856s)** Mm-hmm

**[1:20:56](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4856s)** ... one through three is on this agent and so on? And then in relation to the, the question about human in the loop, you could have task assigned to humans as well, right?

**[1:21:05](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4865s)** Mm-hmm.

**[1:21:06](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4866s)** Both humans and, and agents.

**[1:21:07](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4867s)** Yeah. So, uh, we're looking at, uh, directed a- acyclic graphs, right? So DAGs, um, as a part of, of Bench sub-agent tasks, right? So, you know, you, you need to have some sort of flow control, right?

**[1:21:20](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4880s)** You know, I need five things done, and then when that's done, I need to do one thing with it, but then I need to send that thing to five other things, right?

**[1:21:27](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4887s)** So you can have fan out, fan in, uh, style stuff. Um, and it's very similar to like CI/CD pipelines where, you know, you might wanna lint in parallel and test in parallel, but you know, you're, you're building in serial, right?

**[1:21:41](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4901s)** Uh, yeah.

**[1:21:42](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4902s)** So I was looking at the code base, and you have this defined like a GitHub MCP server.

**[1:21:48](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4908s)** Mm-hmm.

**[1:21:48](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4908s)** And, uh, in a separate file under the GitHub agent, you have also the genkit.ts where you are wrapping the MCP-

**[1:21:54](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4914s)** Mm-hmm

**[1:21:55](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4915s)** ... in another, uh, function call. Why is that? Like, can't the MCP just interoperate with our A2A? Like, why do we have to make wrappers on top of-

**[1:22:05](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4925s)** That's a great question. And, and I think that's the fundamental question of A2A, is like they, they launched and they said, "Oh, yeah, full, uh, MCP support." You'd be hard pushed to find a single example online.

**[1:22:17](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4937s)** Maybe, maybe this is the only repo that actually has an example of A2A and MCP working together. Um, and it, it took a lot of work, and actually I ended up, uh, having to use something called, uh...

**[1:22:30](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4950s)** Where is it? genkitx-mcp. That was the only way I could get it to work.

**[1:22:36](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4956s)** Um, so yeah, they, they don't really have, like, proper support yet. Uh, it was... I, I think if they had this, this would've been a lot easier to build.

**[1:22:47](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4967s)** Um, but yeah, hopefully in time. All righty. I think we're, we're at time. Uh, thanks everybody for joining. Uh, hope you enjoyed it. Great conversation at the end. And yeah, definitely, uh, try out Bench.

**[1:23:00](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4980s)** Hit me up on, uh, LinkedIn. I would love feedback, uh, before we go live. [clapping]

**[1:23:06](https://www.youtube.com/watch?v=wXVvfFMTyzY&t=4986s)** Thanks. [upbeat music]
