---
title: "Building Agents (the hard parts!) - Rita Kozlov, Cloudflare"
video_id: "j_TKDweOsYE"
url: "https://www.youtube.com/watch?v=j_TKDweOsYE"
upload_date: "2025-07-23"
date_precision: "exact"
duration: "21:12"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3702
---

# Building Agents (the hard parts!) - Rita Kozlov, Cloudflare

[Watch on YouTube](https://www.youtube.com/watch?v=j_TKDweOsYE) · uploaded 2025-07-23 · 21:12 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/j_TKDweOsYE-building-agents-hard-parts))

## Transcript

**[00:00](https://www.youtube.com/watch?v=j_TKDweOsYE&t=0s)** [on hold music] Hello, everyone.

**[00:16](https://www.youtube.com/watch?v=j_TKDweOsYE&t=16s)** Uh, I'm Rita. I'm the VP of Product for, um, Cloudflare's developer platform, so Workers and Durable Objects. Thank you for the shout-outs. Um, I always like to start by talking a little bit about, um, Cloudflare's mission, and especially our mission for developers.

**[00:33](https://www.youtube.com/watch?v=j_TKDweOsYE&t=33s)** And I saw a couple hands here in terms of number of people that used Cloudflare Workers before. Um, but actually, if you're sitting in this room, whether you've signed up for Cloudflare directly or not, um, you've a hundred percent used Cloudflare before because about twenty percent of internet traffic flows through Cloudflare.

**[00:53](https://www.youtube.com/watch?v=j_TKDweOsYE&t=53s)** Um, so if you've ordered an Uber recently, um, or, uh, or maybe even ordered some food, um, you've absolutely used Cloudflare. Um, but aside from Cloudflare's CDN, DNS, DDoS services, we do also offer, um, services to developers, including functions that you're able to run, storage, compute, AI inference, um, spanning many, many things.

**[01:15](https://www.youtube.com/watch?v=j_TKDweOsYE&t=75s)** And our, uh, our vision for developers is to make it as easy as possible for someone to bring their idea to life from the moment that they write their first line of code to deploying it to production, to making it live for the first user, to the millions that come after that.

**[01:33](https://www.youtube.com/watch?v=j_TKDweOsYE&t=93s)** Um, so that, that's what I do. It makes my job really exciting to wake up in the morning and see what developers are going to build.

**[01:42](https://www.youtube.com/watch?v=j_TKDweOsYE&t=102s)** Um, now, if, if you're in this room, I, I don't need to tell you that AI is as big a technological paradigm shift as, um, uh, as cloud, mobile, or social before it.

**[01:54](https://www.youtube.com/watch?v=j_TKDweOsYE&t=114s)** Um, I think everyone here is already convinced of that. But it is interesting to see just how quickly things are moving because I think that it's a good reflection of how quickly things are about to move next.

**[02:06](https://www.youtube.com/watch?v=j_TKDweOsYE&t=126s)** So, um, I realize that I gave a talk about a year ago, um, where I was pulling up some s- some stats and looking at where we were at.

**[02:14](https://www.youtube.com/watch?v=j_TKDweOsYE&t=134s)** And so a year ago, um, about forty-four percent of developers were using AI as a part of their day-to-day, um, to, to help them write code. Uh, and, um, Gartner was predicting that about, uh, by, by twenty-thirty, about fifty percent of knowledge workers would be using AI to augment their work.

**[02:34](https://www.youtube.com/watch?v=j_TKDweOsYE&t=154s)** Um, and the, these numbers seem ex- really, really low now, right? Like, um, today, um, over seventy-five percent of knowledge workers use AI to augment their work. Um, so this is already surpassing the twenty-thirty estimates that were given, and more than seventy-six percent of developers use AI as a part of their development process.

**[02:55](https://www.youtube.com/watch?v=j_TKDweOsYE&t=175s)** And, um, I, I, uh, I think that honestly, from the time that this report was pulled to now, that number has grown even more. Um, the other interesting thing was that about a year ago, when we were talking about, um, when we were talking about workloads, we were primarily talking about workloads in AI that involved training.

**[03:15](https://www.youtube.com/watch?v=j_TKDweOsYE&t=195s)** Um, and we predicted then that workloads were going to shift towards inference, and again, we've been seeing that unfold. So we, we saw that with OpenAI's o1 model, which is shifting more and more from training to post-training and inference.

**[03:32](https://www.youtube.com/watch?v=j_TKDweOsYE&t=212s)** We saw a similar thing actually with DeepSeek, who optimized training so much that more and more energy is spent on the inference part of it. But let's talk about what's next.

**[03:42](https://www.youtube.com/watch?v=j_TKDweOsYE&t=222s)** So, um, after training and inference comes, I think, actual automation, and, uh, I know there's been a lot of talk about agents the past couple days, but this is the reason that this is so exciting, is that we have the opportunity to not just, uh, to not just augment people's work, right?

**[04:00](https://www.youtube.com/watch?v=j_TKDweOsYE&t=240s)** You've been able for some time now to go somewhere like ChatGPT and ask it like, "Hey, help me draft up an email." But what's really, really powerful is to be able to go and say, "Hey, I have a campaign I want to run.

**[04:13](https://www.youtube.com/watch?v=j_TKDweOsYE&t=253s)** Grab me a full list of the customers that I talked to this week at the conference. Uh, then draft me up the email. Then actually, I do wanna review it before it goes to a customer, so do send it to me for approval, and then ping me when the customer responds."

**[04:28](https://www.youtube.com/watch?v=j_TKDweOsYE&t=268s)** Um, and, and so these are exactly the types of agentic workflows that I think we're going to see more and more that are really going to unlock that next level of productivity.

**[04:39](https://www.youtube.com/watch?v=j_TKDweOsYE&t=279s)** And we're already starting to see these agents out in the wild and really meaningfully impacting businesses. Um, so some businesses are seeing, uh, twenty percent revenue increases already as a part of starting to adopt agents as a part of sales automation.

**[04:55](https://www.youtube.com/watch?v=j_TKDweOsYE&t=295s)** Um, some businesses are seeing ninety percent faster response times to support when using AI agents. Um, and in general, uh, people are seeing about fifty to seventy-five percent time savings when using agents.

**[05:06](https://www.youtube.com/watch?v=j_TKDweOsYE&t=306s)** So agents are going to be even more meaningful, but are already reshaping the way that we work.

**[05:14](https://www.youtube.com/watch?v=j_TKDweOsYE&t=314s)** Um, okay, but, uh, you want to build an agent. Where do you start? What, what all goes into building an, an agent?

**[05:22](https://www.youtube.com/watch?v=j_TKDweOsYE&t=322s)** The way that I like to think about agents really comes down to these four components. So first, you have the client. You have the interface that the agent is going to be interacted through with a human, right?

**[05:34](https://www.youtube.com/watch?v=j_TKDweOsYE&t=334s)** Um, then you have the AI, the reasoning piece, the, the thinking part that's going to come up with the logic of, what are we about to execute? What are we gonna do next?

**[05:44](https://www.youtube.com/watch?v=j_TKDweOsYE&t=344s)** Now, the thinking part needs now its executive branch, right? It needs a way to go and execute on the actions that it decided that it was going to take.

**[05:54](https://www.youtube.com/watch?v=j_TKDweOsYE&t=354s)** And then, so that's the workflows, and then workflows also need access to tools. So it's not just enough to be like, "Okay, I'm gonna go and do this." They need access to the tools to actually take the actions.

**[06:06](https://www.youtube.com/watch?v=j_TKDweOsYE&t=366s)** So let's run through a quick example of what would it look like, that CRM agent that I was just showing, if I were to go and build something that helps me contact people that I talk to, what would that look like?

**[06:19](https://www.youtube.com/watch?v=j_TKDweOsYE&t=379s)** So the first part is if I wanted to have something that works over voice where I can be like, "Hey, do this for me," um, you need something that connects over WebRTC.

**[06:27](https://www.youtube.com/watch?v=j_TKDweOsYE&t=387s)** Um, you then need a speech-to-text model to translate what you said, um, back,

**[06:34](https://www.youtube.com/watch?v=j_TKDweOsYE&t=394s)** um, back into text. Um, alternatively, we're all familiar with chat UIs, right? So you need somewhere to host that. Um, then ideally, uh, you're using, um, some sort of gateway to do caching and to run your evals to make sure that as you're iterating on the overall process, that things are getting better and better.

**[06:52](https://www.youtube.com/watch?v=j_TKDweOsYE&t=412s)** Um, and then you need to send that response to an LLM that's going to do the thinking part and come up with the rest of the plan.

**[07:00](https://www.youtube.com/watch?v=j_TKDweOsYE&t=420s)** From there, you need a workflow agent. Um, so that's what's going to keep track of what actions have been executed and what actions need to take place next. And then, again, you need to connect to, uh, your tools.

**[07:13](https://www.youtube.com/watch?v=j_TKDweOsYE&t=433s)** It can be a web browser, it can be an API, it can be an internal service that you need to connect to, or it can be a vector database if you need to grab additional knowledge that, that, uh, that, that, um, agent needs, uh, access to.

**[07:27](https://www.youtube.com/watch?v=j_TKDweOsYE&t=447s)** Sometimes you're also going to need a human in the loop to verify some of these actions that you're taking.

**[07:35](https://www.youtube.com/watch?v=j_TKDweOsYE&t=455s)** So how do you build an agent? I'm actually going to go backwards here and start with the tools part. Um, and most recently, uh, there's been a lot of talk about MCP.

**[07:47](https://www.youtube.com/watch?v=j_TKDweOsYE&t=467s)** So the, the amazing thing is that Anthropic introduced this new standard back in November, and I think the, the really interesting thing about it is that it really got people thinking about, okay, how do we expose, uh, how do we expose APIs to LLMs in a way that allows us humans to talk to LLMs over natural language?

**[08:09](https://www.youtube.com/watch?v=j_TKDweOsYE&t=489s)** Um, but, but I think that the, uh, the real missed headlines of MCPs was actually that LLMs became really, really good at tool calling. This, this wasn't so much the case a few years ago if you tried to play around with tool calling, but, but now they are.

**[08:24](https://www.youtube.com/watch?v=j_TKDweOsYE&t=504s)** And so we have this new standard for how you can actually write out your code in a way that's going to be, um, incredibly easy to consume by any, uh, by any MCP client.

**[08:37](https://www.youtube.com/watch?v=j_TKDweOsYE&t=517s)** And so the, again, really cool thing about MCP is that it does respect a traditional client-server architecture where you're able to have that conversation back and forth, and importantly, have more than one client that connects to the MCP server.

**[08:51](https://www.youtube.com/watch?v=j_TKDweOsYE&t=531s)** Um, so these are some of the core concepts that go into MCP. MCP servers generally have, uh, resources, prompts, tooling, and sampling. Um, resources can be anything from file contents and database records.

**[09:04](https://www.youtube.com/watch?v=j_TKDweOsYE&t=544s)** Um, prompts actually help you define how you want someone else to interact with your agent, because you can actually prompt your agent probably better than anyone else can. If there are any nuances, um, a- about how your system works, you want to build that into it as much as possible.

**[09:22](https://www.youtube.com/watch?v=j_TKDweOsYE&t=562s)** Um, then you wanna give it access to the actual tooling, right, and connect those queries with the tools. Um, and then last but not least, sampling. Um, I actually think it...

**[09:31](https://www.youtube.com/watch?v=j_TKDweOsYE&t=571s)** I, I haven't seen anyone using sampling in production yet in an MCP server, was the interesting conclusion that I came to as I was preparing this talk. But, but the idea is to actually allow you to kind of use shorthand with your, uh, with your LLM and allow it to, um, kind of complete some of the thinking

**[09:48](https://www.youtube.com/watch?v=j_TKDweOsYE&t=588s)** behind it. Um, so, but, but building MCP does come with some tricky parts, and I, I think the trickiest parts of that is, first of all, the, the transport protocol, um, over SSE and WebSockets, the OAuth part, and the memory part.

**[10:04](https://www.youtube.com/watch?v=j_TKDweOsYE&t=604s)** Um, but I'm gonna share a cheat code with everyone here, um, so, um, get ready. Uh, I'm gonna, like, flash it real quick. Oh, you missed it. [laughs]

**[10:14](https://www.youtube.com/watch?v=j_TKDweOsYE&t=614s)** Um, uh, no, I'm just kidding. Uh, so Cloudflare has, uh, Cloudflare has, uh, an SDK called Agents that you can install that will actually give you a lot of this functionality out of the box.

**[10:26](https://www.youtube.com/watch?v=j_TKDweOsYE&t=626s)** Um, so we released Agents SDK a few months ago, and yes, it has the same name as the one that OpenAI, OpenAI just released a few days ago as well.

**[10:35](https://www.youtube.com/watch?v=j_TKDweOsYE&t=635s)** Um, but, uh, and the two actually work, uh, play with each other really, really well. But, um, I'll tell you a little bit about what it does, and, and you can, um...

**[10:43](https://www.youtube.com/watch?v=j_TKDweOsYE&t=643s)** So you can use, uh, Agents SDK, first of all, to ru- run MCP servers, and it comes with a class built in called McpAgent that allows you to host your remote MCP servers with OAuth, with, uh, transport, with HTTP streaming all built in.

**[11:00](https://www.youtube.com/watch?v=j_TKDweOsYE&t=660s)** Um, so if, uh, if you're one of those people that never wants to touch OAuth again, um, this allows you to do that. Um, the really cool thing is that it has state management built into it because Cloudflare has this primitive called Durable Objects.

**[11:15](https://www.youtube.com/watch?v=j_TKDweOsYE&t=675s)** And so, uh, Durable Objects, the idea is basically, it's kind of like a serverless function, but with state attached directly to it. So if you've ever wanted to, um, write some code, but then save the state of it without ever having to set up a database or anything like that, this is a really, really great way to

**[11:32](https://www.youtube.com/watch?v=j_TKDweOsYE&t=692s)** do it and makes it really easy to build these MCP servers. Um, it comes with real-time WebSocket communication, so that makes the whole chat interface thing really, really easy.

**[11:42](https://www.youtube.com/watch?v=j_TKDweOsYE&t=702s)** React integration hooks, so you can build, uh, you can integrate it into your front end really easily, and basic chat capabilities. So let's walk through what it would actually look like to deploy an MCP server on Cloudflare.

**[11:57](https://www.youtube.com/watch?v=j_TKDweOsYE&t=717s)** Um, so first, I can define my MCP class that extends McpAgent, which I was just talking about, and this MCP server is going to be kind of like a Goodreads, uh, server that's going to recommend different books to us.

**[12:13](https://www.youtube.com/watch?v=j_TKDweOsYE&t=733s)** So, uh, uh, we're going to set an initial state that's empty, but then I can add different... Uh, I can give it a tool, uh, that's called addGenre, so I can start to specify my preferences.

**[12:26](https://www.youtube.com/watch?v=j_TKDweOsYE&t=746s)** I'm a big Patricia Highsmith fan, so I can say, you know, I really like, uh, thrillers, and it's going to, it's going to save it and persist it for future interactions.

**[12:37](https://www.youtube.com/watch?v=j_TKDweOsYE&t=757s)** And so when I then ask it, um, for... I, I can then have a separate tool called getRecommendations that's going to get book recommendations, and, uh, you can have, uh, so we were talking about, uh, MCP prompts before.

**[12:52](https://www.youtube.com/watch?v=j_TKDweOsYE&t=772s)** You can have a personalized promp- prompt for recommending books to someone who likes the genres, right? Um, and has read the books that you've previously specified that you read.

**[13:03](https://www.youtube.com/watch?v=j_TKDweOsYE&t=783s)** And so it's a really good way to get these personalized recommendations, and every time that you inter- interact with this tool, it's going to persist the memory over every single time, so the recommendation are going to ke- keep getting better and better.

**[13:16](https://www.youtube.com/watch?v=j_TKDweOsYE&t=796s)** And because this MCP server is standalone and can be interacted with through various, uh, through various clients, the memory is actually going to persist regardless of the tool that you're using to call into it.

**[13:30](https://www.youtube.com/watch?v=j_TKDweOsYE&t=810s)** Um, now, why is this great? Um, it's amazing because traditionally you would have to separately set up a database, manage connections, handle scaling. There would be added latency in the setup, um, versus with McpAgent, because the memory part is built into it, um, you don't have to do any of that, and it's going to scale automatically.

**[13:49](https://www.youtube.com/watch?v=j_TKDweOsYE&t=829s)** It's going to run close to your AI agent, and you don't really need to think about infrastructure at all. You just get all of that out of the box.

**[13:57](https://www.youtube.com/watch?v=j_TKDweOsYE&t=837s)** Um, you can actually... So we have a blog post up. You can go and deploy your first MCP server today. It's really, really easy. There is literally a Deploy to Cloudflare button.

**[14:07](https://www.youtube.com/watch?v=j_TKDweOsYE&t=847s)** Takes, um, less than a minute to get your initial MCP server up and running. Uh, and what's been really cool is working with some of the brands that we respect so, so much and seeing companies like Atlassian, Asana, Stripe, Intercom building their own MCP servers in this exact way, so you're actually going down a really, really well-trodden

**[14:27](https://www.youtube.com/watch?v=j_TKDweOsYE&t=867s)** path here. Okay, so that was the tools part. Um, so let's, uh, keep working backwards from, from there. So we're, we're giving our agents access to tools, but now we need a coordination component, right?

**[14:40](https://www.youtube.com/watch?v=j_TKDweOsYE&t=880s)** Um, a workflow that's going to maintain a state not through just that one tool interaction but through the entire chain with perhaps a human in the loop.

**[14:52](https://www.youtube.com/watch?v=j_TKDweOsYE&t=892s)** Um, so human-in-the-loop workflows require long, uh, re- require you to have really, uh, long-running tasks that sometimes need to talk to an LLM. It might be a reasoning LLM that takes several minutes to come up with a response, um, and similarly, if you're talking to a human in the loop, a human could take minutes, hours, days, months

**[15:13](https://www.youtube.com/watch?v=j_TKDweOsYE&t=913s)** to respond, uh, and so you need something that's going to be able to come back and resume its flow after that task is completed. Um, you also still need to consider things like WebSocket servers, state persistence, retries, horizontal scaling.

**[15:26](https://www.youtube.com/watch?v=j_TKDweOsYE&t=926s)** These things can get quite tr- quite tricky. So again, let's walk through a real use case that, uh, we built out with a customer. Um, there's a company called Knock.

**[15:35](https://www.youtube.com/watch?v=j_TKDweOsYE&t=935s)** They do notification management, and they needed to provision, uh, an, an agent that would do, um, approval when, uh, you, you could request a new credit card, right? And then, you know, your boss needs to go and approve it through, you know, it can be, um, an email, Slack, um, in-app, uh, notification.

**[15:56](https://www.youtube.com/watch?v=j_TKDweOsYE&t=956s)** So what do we need to do in order to do that? Um, first we need to allow users to request a new card through a chat interface. Uh, so you can see that here we're importing useAgent from, um, the, from the Agents React library, and then we're gonna have, uh, we're, we're going to create a new instance

**[16:16](https://www.youtube.com/watch?v=j_TKDweOsYE&t=976s)** of chat that's going to have all of these things instantiated on our behalf, and this is all part of Agents SDK. Um, then we need to give it an ability to issue cards through this, um, issueCard action, um, but we need to wrap it in the requireHumanInput tool in order to delegate that piece to Knock.

**[16:36](https://www.youtube.com/watch?v=j_TKDweOsYE&t=996s)** So, um, we want to make sure that the issueCard tool is always, always requires the human input.

**[16:44](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1004s)** Um, then we need to invite Knock to send our approval notifications and defer the tool call to issue the card until there's approval, right? Um, so we have a tool call to get a new card provision, but we want to stall that on the actual approval.

**[17:02](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1022s)** Um, so you can see that in here, um, where we're going to route the messages to approve something.

**[17:11](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1031s)** Um, now, once, once something is approved, we need to then route it back to the appropriate agent, and this is going to automatically be handled by the Durable Object and in- instantly routed to the correct agent back.

**[17:24](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1044s)** Um, so you can see in here, um, that I'm going to find the user ID from the tool call for the calling user, um, and then I'm gonna be able to look it up, so I can get the agent by name by the user ID in here, and so then if it's an existing agent, we're gonna route

**[17:42](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1062s)** it to the correct Durable Object and make sure that we're handling it, um, with a correct, uh, webhook.

**[17:49](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1069s)** We then need to resom- resume the paused tool call, issue the card, and let the user know that the card was approved, right? Um, so in here, if we received an approved status, then we can move on with the deferred, uh, tool execution, uh, that, that we, uh, that we defined earlier.

**[18:07](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1087s)** And then last but not least, we need to make sure the duplicate actions don't occur, right? So if two things happen out of sync, we can't approve the card twice, uh, or we can't provision the card twice.

**[18:19](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1099s)** Um, and so this is where, again, that state management becomes really, really important. Um, and we're able to store all of this directly in the state here, um, so you can see if, um, you know, the, if the card has been request- requested or processed already, and then if it's been approved, we're gonna set the status, so

**[18:39](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1119s)** when a new webhook comes in, we can't reapprove the same exact one. Um, so we talked about, uh, we talked about tools, we talked about workflows. Um, next you need the, uh, the reasoning piece of this, and need to choose the dif- the right model to run this.

**[18:56](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1136s)** Um, I'm actually going to skip this part because there's an entire conference that's dedicated to this today, um, of people that are going to cover this way better than I will.

**[19:06](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1146s)** Um, actually, Logan's talk this morning about everything that's happening with Gemini was really, really good. There's a bunch of people talking about evals. Um, but then, uh, but then you need, you still need a client in order to connect to your server, right?

**[19:19](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1159s)** And, and again, this is the really beautiful thing about MCP, is that once you've built out your MCP server once, uh, you can have, uh, you can truly meet your users where they are.

**[19:31](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1171s)** Um, and realistically, the nice thing is you actually, you don't have to build a UI yourself at all. Um, if your, if your users are developers, most likely they're already using Cursor.

**[19:43](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1183s)** Uh, and so now that Cursor supports remote MCP servers, you just import your MCP server and have your clients be able to interact with it. Similarly, Claude and ChatGPT, they both support remote MCPs, so your users, again, can start using your agents instantly directly through there.

**[20:03](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1203s)** But you can also build your own app and your own MCP client, and I think this is where you can build really, really interesting agentic workflows when you do have more control over both the client and the server, uh, a- and connecting these two pieces together.

**[20:19](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1219s)** And not only that, but your app doesn't actually have to be limited to just being a user interface. It can also talk to your MCP a- uh, your MCP client over voice, um, especially with, um, some of the Cloudflare tools that we have built out, uh, that help translate WebRTC to WebSocket in a way that really, uh,

**[20:39](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1239s)** makes it easy to build out these applications, because the MCP client can easily understand those connections.

**[20:47](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1247s)** So yeah, how do you build an agent? Um, these are the four different pieces you need, your client, your AI, your workflows, your tools. Um, and if you wanna get started and don't know where to start, I really, really highly recommend the Agents SDK.

**[21:01](https://www.youtube.com/watch?v=j_TKDweOsYE&t=1261s)** You'll be able to get up and running in just a few minutes. Um, yeah, so thank you. [outro music]
