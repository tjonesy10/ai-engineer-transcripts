---
title: "MCP: Origins and Requests For Startups — Theodora Chu, Model Context Protocol PM, Anthropic"
video_id: "x-8pBqWiTzk"
url: "https://www.youtube.com/watch?v=x-8pBqWiTzk"
upload_date: "2025-06-18"
date_precision: "exact"
duration: "17:45"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3022
---

# MCP: Origins and Requests For Startups — Theodora Chu, Model Context Protocol PM, Anthropic

[Watch on YouTube](https://www.youtube.com/watch?v=x-8pBqWiTzk) · uploaded 2025-06-18 · 17:45 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/x-8pBqWiTzk-mcp-origins-requests-startups))

## Transcript

**[00:00](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=0s)** [upbeat music] All right.

**[00:15](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=15s)** Hello, everyone. Who's excited to chat about MCP today? [cheering] [clapping]

**[00:20](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=20s)** Okay, we can, we can work on that. We can get it a little bit better by the end of this talk. Uh, but I'm Theo. I am a product manager at Anthropic, work on MCP.

**[00:30](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=30s)** Uh, prior to this was also a startup founder, uh, working in the AI space. Um, couple fun facts about me because everyone says make yourself a little bit more personable, uh, is, uh, I like playing poker, mostly losing money at poker, not, uh, making money at poker.

**[00:45](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=45s)** Uh, and I also really like coffee. So, uh, if you're, you know, a huge coffee fan, um, and wanna talk about the best coffee in San Francisco, hit me up after the talk.

**[00:57](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=57s)** But you didn't come here to talk about me. You came here to learn about MCP, so let's talk about MCP. I, I was told not to say MCP is the best thing since sliced bread, uh, which I won't say, but mostly because I don't actually think it's the best thing since sliced bread.

**[01:15](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=75s)** Uh, my goal here today is to really walk you through the origin story of MCP, why we launched it, uh, give you a better sense of, you know, where it can actually help you in your workflow, uh, and then ultimately give you a sense of the types of questions that I'm frequently hearing where I think there's a

**[01:35](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=95s)** lot of value to build in the ecosystem. I'll let you decide for yourself whether or not it is actually the best thing since sliced bread.

**[01:44](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=104s)** So scrolling all the way back to, uh, mid last year, the co-creators of MCP, David and Justin, had this idea. Uh, they were seeing that, you know, classic two engineers in a garage style, they were seeing that they were constantly copying and pasting context from outside of the context window into the context window.

**[02:07](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=127s)** So you're doing your workflow and suddenly you're remembering that there was a Slack message that was really important, that had a lot of context that you could just copy in.

**[02:15](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=135s)** Um, so you're constantly kind of copying things back and forth from Slack. Maybe you're copying things in from Sentry, your error logs. Uh, but they were kind of realizing, hey, it would be so great if Claude or l-- any LLM could just kind of climb out of its box, reach out into the real world, and bring that

**[02:35](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=155s)** context and those actions, uh, to the model. And so the genesis of MCP was really around this big question of, uh, not just context, but model agency. How do you actually give the model the ability to interact with the outside world?

**[02:53](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=173s)** And so as they started thinking about this, uh, they came to the conclusion that it had to be an open source standardized protocol in order for this to make sense, uh, at scale.

**[03:06](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=186s)** And the reason is, of course, as you all know, if you wanna build an integration, uh, and the, you know, the, the actor, uh, or the client in this case that has to, uh, leverage that integration is a, is using a closed source ecosystem, then you need maybe a BD or partnerships, uh, angle with that client to

**[03:26](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=206s)** actually get access to the team to integrate with them. You then have to align on the right interface, and then you get to actually build the thing itself. Um, and so the idea here was that model agency was the biggest thing that was stopping, uh, LLMs from actually reaching the next stage of usefulness and intelligence as we

**[03:46](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=226s)** saw that reasoning models were becoming, uh, more and more the future, that tool calling was getting better. We really wanted to make sure that we were making it possible for everyone to get involved in that ecosystem and actually allow, uh, the models to, again, have agency.

**[04:04](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=244s)** Uh, so they form a small tiger team internally, uh, work on this protocol and launch it at our company Hack Week in, uh, November of last year. And this was really the first turning point of MCP.

**[04:18](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=258s)** It went viral, as you can imagine. Engineers from various teams were working on building MCPs to automate their own workflows. They were working on MCPs to, uh, automate other teams' workflows.

**[04:31](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=271s)** Uh, this was really kind of a cool moment to see how it went from, again, like two engineers in a garage, all the way to, uh, this is a major moment and turning point where we think we actually unlocked some, uh, true value for, for other people.

**[04:46](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=286s)** And so we ultimately ended up open sourcing, uh, MCP in November of last year, and that's when, uh, we introduced it to the rest of the world.

**[04:55](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=295s)** But as most builders know, uh, when you build something zero to one, you think the launch moment is going to be really impactful, but it actually usually is not.

**[05:05](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=305s)** Uh, at launch, most people were saying things like, "What's MCP?" Or even worse, or maybe, you know, rightfully so, "What's MPC?" Uh, and more often than not, we got this question of, "I don't really understand why you need a new protocol.

**[05:22](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=322s)** I don't really understand why it has to be open source. Can't models call tools already?" Uh, this was the slew of questions that kind of came, uh, again and again for probably from the era of November all the way even to, uh, early, uh, early this year.

**[05:40](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=340s)** And it really took, uh, making it possible for builders to kind of get their hands dirty, uh, with building MCPs to automate their own workflow for, for, uh, for this to take off.

**[05:54](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=354s)** And so the next turning point, uh, as Henry alluded to, was when Cursor kind of adopted MCP and after that a lot of other coding tools also adopted MCP, um, VS Code, uh, Sourcegraph, uh, et cetera.

**[06:09](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=369s)** We had a lot of coding IDEs, um, start adopting MCP, and that's really where w-- that, uh, next stage of momentum came in where agent, uh, agency was given to builders to actually build, uh, MCPs for themselves.

**[06:24](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=384s)** And more recently, we've seen, uh, kind of another turning point where Google, Microsoft, OpenAI, uh, and many others have, uh, also adopted MCP. So really excited to see this kind of become more and more, uh, the standard.

**[06:38](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=398s)** But ultimately, uh, standards, uh, become standards because they are actually useful to builders. And so, uh, I, uh, kind of want to ask all of you to, to keep us honest, um, contribute when you see, you know, issues with, uh, the way that the, the protocol is built today.

**[06:56](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=416s)** Uh, or, uh, if you, uh, even wanna take that one step further and submit a PR directly to the GitHub repo and, uh, fix the issue, that'd be even better.

**[07:06](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=426s)** Um, but our goal here is really to make it maximally useful for, uh, for you all and for, um, model providers. So, uh, thank you for, for your help in even getting us to the point where I can be speaking on stage, uh, about this, uh, less than one year later.

**[07:23](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=443s)** So just to get a little bit deeper into, uh, what we were solving for at the start of building MCP is again, this kind of idea of, of model agency.

**[07:34](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=454s)** Um, and part of that means, uh, agents is kind of the direction that, that we think is, is going to be the future. That's no surprise to anyone in this room.

**[07:43](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=463s)** You are probably going to hear the word agent said in every talk, if not almost every talk. Uh, but the way that we think about agents is that you are giving the model, or you're rather depending on the model's intelligence to choose actions and decide, uh, what to do.

**[08:03](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=483s)** Uh, in the same way that, you know, maybe when you talk to a human and you ask them, uh, for a response, you don't know exactly what the response is, but based on your understanding of maybe the task that you've given them, your hope is that they are going to give you the right response.

**[08:18](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=498s)** And, uh, we want to kind of enable that world where you're, uh, uh, depending on the model's intelligence scaling over time. So, uh, that leads to principles in how we actually build the protocol itself.

**[08:34](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=514s)** Uh, recently we, uh, launched the support for Streamable HTTP, which, uh, changes the, the transport from SSE. Uh, and as you all might know, Streamable HTTP is, is more the-- uh, enables more bidirectionality.

**[08:49](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=529s)** And so that was, uh, a very controversial decision actually. But, uh, if you're keeping agents in mind as the future, it makes a lot of sense because you wanna make sure that agents can kind of communicate with each other.

**[09:00](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=540s)** The other thing that we believe, uh, is that there will be a lot more servers than there are clients. Uh, this-- we could be totally wrong on this. Uh, I would love to see where the future plays out.

**[09:13](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=553s)** But because we think that there will be a lot more servers than there are clients, uh, we optimized for server simplicity and for the server, uh, server builders to have better tooling.

**[09:25](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=565s)** And that does mean when we have to make a trade-off between client complexity or server complexity, we tend to optimize for pushing the complexity down to the client. So apologize in advance to client builders, uh, but it was an intentional decision.

**[09:39](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=579s)** Again, uh, would, would, uh, be curious to see if, if this plays out, uh, the way that, that we thought it would.

**[09:47](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=587s)** So I'm gonna speed run through, uh, uh, some project updates, mostly because other talks are going to go much more in detail here. Um, but last six months, we launched, uh, ability for, uh, folks to build remote MCPs.

**[10:01](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=601s)** We fixed Auth [chuckles], which we got wrong initially. Thank you. Uh, I know that was a huge, huge thing that, that we got wrong initially, but it is now fixed, uh, in the draft spec.

**[10:12](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=612s)** And so would love folks to, you know, continue helping to push on, on these things that they see don't match their mental model. Uh, this was actually fixed via a series of, of people from the community jumping in to work on saying, "Hey, this is how, you know, uh, Auth works with identity providers, and here's how we

**[10:33](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=633s)** can update the protocol." So very much a community, uh, community effort. Um, again, uh, launched Streamable HTTP as the primary transport. Uh, and lastly, made a couple of updates, uh, to developer experience, um, by updating our SDKs and also, uh, making updates to Inspector, which if you aren't familiar with, is a really good, uh, debugging tool for,

**[10:56](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=656s)** for your server. I think it is probably our most underutilized, uh, tool.

**[11:02](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=662s)** Looking forward, we're going to be focusing a lot more on, uh, that agent experience. So we just added elicitation, uh, to the draft spec. This, uh, allows servers to ask for more information from end users.

**[11:18](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=678s)** So you can imagine you're building a, uh, maybe you're building a flight booking tool and, uh, the end user says, "Hey, book me the best flight to Atlanta." And so as the server, you have a question, which is, what does best mean to you?

**[11:34](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=694s)** Is it cheapest or is it fastest? So you ask the end user, uh, and now you can pass through that elicitation. The end user can respond and have that response ultimately sent back to the server.

**[11:45](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=705s)** Uh, we are also making progress on the registry API, which will make it a lot easier for models to actually find MCPs that weren't already given to them upfront.

**[11:56](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=716s)** So this is again, kind of on that theme of model agency. Uh, we're really betting on the intelligence of models going up over time.

**[12:04](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=724s)** Again, working on, uh, developer experience. We've heard often from you all that there are, uh, that, you know, you'd love to understand what kind of the best patterns are in the ecosystem or what the standards are.

**[12:18](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=738s)** And so we wanna make sure that there are open source examples that, uh, that both we've contributed to and also the community can contribute to, to kind of help build those standards and patterns together.

**[12:28](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=748s)** And lastly, uh, we're making sure that MCP stays open, uh, forever, and we are investing heavily in thinking about the next phase of governance. Uh, so there will be more updates on that soon.

**[12:44](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=764s)** And just to do a quick call-out to, uh, the graphic in, in the bottom. So a lot of people have asked, uh, us what it looks like to actually build an agent with MCP.

**[12:56](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=776s)** Our take is that an agent really is, you know, just a server acting as a client and vice versa, uh, where you can then kind of chat back and forth with other agents, uh, other servers, other clients.

**[13:08](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=788s)** Um, so I won't go into too much detail there. I know a lot of other people are going to be, uh, talking about agents in more detail, but just wanted to make sure that, uh, I call that out here.

**[13:21](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=801s)** So theee, uh, thing that everyone has probably been waiting for and that I've been told, uh, over and over again when, when I talk to founders, uh, what they're asking me about is, uh, what should I build in this space?

**[13:35](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=815s)** You know, if, uh, MCP becomes the standard, what is-- where are the interesting opportunities? So before jumping into this, the first thing I'll say is that we are really early right now, and that means that even if the standard exists, we still need the ecosystem to be filled out.

**[13:53](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=833s)** And I, uh, would urge you to build more and more and more servers. If I had to put a weighting on these three bullet points, I would put eighty percent on the first one, ten percent on the second one, and ten percent on the third one.

**[14:04](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=844s)** Um, so we have a lot of opportunity to build a lot more servers, uh, that are higher quality, uh, and for different verticals. Um, and just to touch quickly on what I mean by higher quality, uh, a lot of people, you know, maybe a hot take, but I think a lot of people are wrapping their API endpoints

**[14:24](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=864s)** one-to-one and just exposing that as tools. I don't think that's the right way to build an MCP server. That in and of itself could probably be a twenty-minute talk.

**[14:34](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=874s)** Uh, but what you really have to remember when you're building a server is that you have three users. You have the end user, the client developer, and the model.

**[14:42](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=882s)** So a lot of people forget that the model is a user here as well. You wanna, uh, just as you would for API design, you wanna think about what are the use cases that your end users are going to have?

**[14:52](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=892s)** What are the prompts that they might actually be, uh, putting into the, the model? And ultimately, what are the tools that you then need to expose to the model to enable the model to respond correctly to those, uh, to those prompts?

**[15:05](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=905s)** So, uh, higher quality servers, uh, and also servers for different verticals. A lot of the servers today, um, have been for dev tools. We would love to see, uh, this expand to be useful beyond engineers into verticals like sales, finance, legal, education.

**[15:23](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=923s)** Pick your poison, uh, whatever you know best, um, that, uh, we, we would just love to see more servers. The next piece is on simplifying server building. So again, as I mentioned, we believe strongly that, uh, servers are going to be the vast majority of the ecosystem.

**[15:41](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=941s)** There will, of course, be a lot of clients as well, but we think the, uh, order of magnitude of, of servers is, is going to, uh, outweigh the order of magnitude of clients.

**[15:50](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=950s)** And so would love to see a lot more tooling to actually make it easier and easier to build servers, um, both for enterprises, uh, that are deploying MCPs internally, uh, as interfaces between teams, and for indie hackers, uh, and everything in between that, uh, are building MCPs for external users.

**[16:09](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=969s)** So anything from hosting tooling, testing tooling, uh, evals, deployment, et cetera. And then, uh, I snuck a bullet in here that's maybe a little bit more of a moonshot and a bet on the future, but the, uh-- There's a bullet for automated MCP server generation.

**[16:27](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=987s)** And, uh, again, if you kind of think back to our bet on model intelligence and model agency for the future, uh, at some point, models will be so good at writing code and interacting with the external world that they will actually be able to write their own MCPs on the fly in real time.

**[16:47](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=1007s)** And so, uh, this might be a little early for where we are today, but I do think that there will be an opportunity for automated MCP generation, um, as models get smarter and smarter.

**[17:00](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=1020s)** And, uh, last but not least, uh, wanted to do a quick call-out for any tooling around AI security, observability, uh, auditing, et cetera. I don't think this is actually specific to MCP.

**[17:12](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=1032s)** This is true for any AI application. But I think the more that you enable those applications to have access to the outside world, to start playing with, uh, real data, uh, of course, the ser-security and privacy, et cetera, implications also go up.

**[17:27](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=1047s)** And so I think if you're going to build, uh, a startup in that space, now is, is the time.

**[17:35](https://www.youtube.com/watch?v=x-8pBqWiTzk&t=1055s)** So with that, uh, happy MCPing. Thank you. [clapping] [outro music]
