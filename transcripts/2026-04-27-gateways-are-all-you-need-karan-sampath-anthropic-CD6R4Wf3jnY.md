---
title: "Gateways are All You Need — Karan Sampath, Anthropic"
video_id: "CD6R4Wf3jnY"
url: "https://www.youtube.com/watch?v=CD6R4Wf3jnY"
upload_date: "2026-04-27"
date_precision: "exact"
duration: "17:48"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3715
---

# Gateways are All You Need — Karan Sampath, Anthropic

[Watch on YouTube](https://www.youtube.com/watch?v=CD6R4Wf3jnY) · uploaded 2026-04-27 · 17:48 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/CD6R4Wf3jnY-gateways-are-all-you-need))

## Transcript

**[00:00](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=0s)** [upbeat music] All right.

**[00:15](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=15s)** Um, so hey, everyone. I'm, uh, Karan Sampath. I'll be talking to you about, um, how we at Anthropic think about MCPs in the enterprise. I've alternatively titled it, I think more casually, as why we think gateways are all you need.

**[00:30](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=30s)** Um, so before I go into the talk, uh, I'm gonna quickly tell you a bit about me. I was-- I, I'm a product engineer at Anthropic, um, first one outside, uh, the US.

**[00:40](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=40s)** Uh, a lot of my work includes working with enterprises on things like MCPs, and I also work on our internal use cases. In this talk, I'm gonna be positing to you what we think the problems with enterprises-- what enterprises face with MCPs today, why we think gateways and the n-the necessary implications that come out of it are

**[01:00](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=60s)** the best way to fix a lot of these problems, and what does that-- how does that align with our future vision for agentic deployments. Um, so before we go on, I know a lot of you already know this, I'm gonna quickly run through this, but just a very quick overview of MCPs as it is relevant today.

**[01:14](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=74s)** The first is, of course, we all know it's an open standard that was created. Uh, most of us know at Anthropic. Um, there is an official registry today which contains over thousands of servers, and this has grown rapidly over the last year.

**[01:25](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=85s)** Um, and we see this happening, that individual companies all the time are building new servers, uh, very quickly and are trying to ensure that they stay ahead and trying to adhere to this protocol nowadays.

**[01:37](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=97s)** But still, even if this happens, we see a major problem when enterprises try to use it. Enterprises struggle to deal with what they believe to be table stakes, things like observability.

**[01:47](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=107s)** When they want to know who's using my MCP, who's using these tools? How do I ensure that the correct people are using it? Um, and how do I know how to develop on certain parts of an MCP protocol?

**[01:57](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=117s)** Which parts of my tools aren't working properly? These are something that-- something that's simply completely opaque to enterprises today. Second is access control, something I just touched upon already, right?

**[02:07](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=127s)** How do I ensure the correct, correct users have access to these servers? Things like ensuring that certain servers are scoped correctly. Tools are only made-- are only allowed for certain groups of users.

**[02:17](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=137s)** If you're working on observability MCP, you might want the entire company to have vi-v-view into, like, why-- which things are failing, but only certain people to have the ability to actually change things and update new dashboards, right?

**[02:28](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=148s)** These are the kind of things that currently are quite hard to do with MCP servers, and honestly, not something that we as a community have worked on enough. And finally, security.

**[02:37](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=157s)** And I like to think of the three of these as almost like a three-headed Hydra in some ways, right? Um, security is a wide range of things. I like to think not only in terms of the MCP server, where, you know, you-- enterprises want to know how do you verify whether a server is safe, it has, uh,

**[02:50](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=170s)** the correct protocols and the correct ways of ensuring data exfiltration doesn't occur. Things like, uh, you know, the tools aren't, aren't har- can't be used in a harmful way, both for infrastructure externally, but your internal infrastructure as well.

**[03:04](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=184s)** But secondly, how do you ensure remote clients that are perhaps untrusted in nature can access your private data as an enterprise, right? These are all really hard problems that we've kind of solved in previous paradigms with APIs, but we really don't have a good way of solving it, uh, at the moment.

**[03:20](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=200s)** So just going back to the registry point, it's really useful to think of where we are and where we wanna go, right? Registries are really useful, and I don't think there's any discussion that here where we're having where we think they're not useful.

**[03:31](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=211s)** We're really proud of it, and we're really happy we ha- we helped develop this. But it's very important to realize that registry, registries simply aren't complete for an enterprise.

**[03:39](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=219s)** And what's, like, funny about this is, is that MCPs are specifically designed, um, if you attended David, David's talk earlier today, MCPs are specifically designed because they allow themselves to be so much more useful for enterprises.

**[03:51](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=231s)** And there's this kind of gap which the protocol allows for that we have yet to build into well, and these include things like authentication, but also access control, observability, and credential management.

**[04:01](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=241s)** These are all things that enterprises need and a critical part, um, but are simply not working. So now that we have this happening, what does enter-- what do enterprises do right nowadays?

**[04:11](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=251s)** What they do is something like this. Where every single team, now with Claude Code, you know, and explosion of coding across, across various surfaces, can now start developing MCPs, but suddenly find out that they can't actually get them deployed.

**[04:25](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=265s)** Or even if they want to get them deployed, the MCPs often can't use the tools they want to, those tools can't give them the correct access. And security teams on the other end are also pretty justified how they're going about it because they're often overloaded, and they're often unable to see which MCPs they want to go through

**[04:40](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=280s)** and, uh, which they want, which they want to allow. And finally, at the company level, CEOs and C-suites are like, you know, why are my MCPs not working correctly?

**[04:49](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=289s)** Why are my agents ineffective? Why can't, um, why can't your agents actually, you know, being, be the thing that we all thought it was going to be? And so this bottleneck, which we're seeing right here, is something we need to solve.

**[05:00](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=300s)** We need to ensure that security teams aren't overloaded, that users are given the freedom to actually develop their own MCPs, and organizations have in-vi-visibility into all of them. And so what I'm gonna tell you is that this problem where enterprises stay with a handful of MCP tools is gonna fundamentally restrict the protocol and hurt agents until we

**[05:20](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=320s)** really go and solve this. And I think it's worth zooming out at that moment, right? It's like, I think it's really valuable to think how important these paper cuts are and how valuable it is to try and invest the time to try and solve it, um, super, super well.

**[05:34](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=334s)** Onto why we think the be-- gateways are a better solution. I think this is a very way to-- good way to build intuition. The core intuition here is at a point at which almost all of your teams can build MCP servers really well or have the ability to theoretically be able to do so because they're simply using

**[05:51](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=351s)** coding agents that can understand and structure the servers very well, that are able to understand what the tool definitions look like, what you should want, uh, what, what access controls look like.

**[06:00](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=360s)** The really important thing for security teams and enterprises that want to allow this to be decentralized is they need to establish a root of trust. And so we think that the goal for a secure-- the s- for any security team is to s- is to bless one platform.

**[06:14](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=374s)** And this is... If I take one thing away from this talk, I would really suggest it be this slide because it's irrelevant, like, you might wanna use a gateway, and I'm obviously gonna be talking to you through this, but I think this intuition is really the intuition I would really wanna stress.

**[06:27](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=387s)** Because enterprises are able to do this, in our experience, we've done this internally and, and this externally too, are able to s- explode the usage of MCPs and thereby explode the usage of how powerful the agents are.

**[06:37](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=397s)** And it's worth obviously coming back here and saying like, you know, MCPs, the usage is exponential. Every good MCP you have helps all of the agents in your company.

**[06:45](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=405s)** And so doing something like this has knock-on effects beyond just that one MCP. Um, so now, now that we think that, you know, a platform is really useful, let me tell you why I think gateways are a, and I'll define it for you, are a good way of doing this.

**[06:59](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=419s)** So a gateway, as a black box definition of it, is simply a middleman or s- or, or sort of middle layer in between your MCP servers, and they can be numerous into the hundreds, and any MCP client.

**[07:13](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=433s)** Notice the diagram here is notice is extremely simple, and it leaves a lot to be filled in. But what I really wanna c- talk about is what we want to get out of the gateway.

**[07:21](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=441s)** Things like authorization, authentication, observability, ensuring that you have correct connectivity between, uh, clear secured connections between your MCP client, which might be untrusted, and internal MCP servers. And also finally, you're able-- uh, it's easy way to host and deploy any new MCP server.

**[07:39](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=459s)** What this allows for is that any new MCP server now does not have to deal with any of these five things. And a team that wants to, wants to add a new server only needs to care about what is the business logic.

**[07:49](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=469s)** So your legal team, which wants to review contracts, only needs to care about, okay, if a contract comes in, this is what I want to be seen, this is how a redline should happen, this is what-- this is how you should escalate to different people.

**[08:00](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=480s)** They don't need to ensure, you know, who, who accesses this? How often can it be accessed? How do I know it's being accessed correctly? How do I know it's, like, scalable, and if I wanna have new agents come in, how...

**[08:10](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=490s)** These are all things you don't need to worry about. And that's a really, really useful middle layer to have. Because actually, in the world we live in, your legal team can build the MCP server on their own.

**[08:18](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=498s)** They aren't forced to go back to a new technical team and build it, right? And so if you really do want to live in that world, a gateway is a fundamental piece of that inf- infrastructure.

**[08:28](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=508s)** What does a gateway contain? Now, there's, like, multiple definitions of gateways. We're gonna give you examples. But in my mind, uh, there is, there are normally these components which usually exist within it.

**[08:37](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=517s)** You know, I'm not gonna be like, this is hard and fast. This is neither exhaustive nor, nor the only, nor, like, the-- without these, like, these are not all required.

**[08:47](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=527s)** But what you would really like to do to achieve the goals I just achieved, I just talked about, is you kind of want a way to do auth. You want a way to do access control using roles.

**[08:55](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=535s)** You want a way to route using a proxy such that any MCP client can only see your gateway and a, and the gateway then can route to the individual MCP servers which treat the gateway as the only trusted endpoint.

**[09:06](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=546s)** You want a way to ensure you have a tunnel which is a secured connection. You want to have a sub-registry, which is your MCP servers internally. And finally, you would want to have any additional tooling.

**[09:15](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=555s)** Tooling like a CLI for your gateway, such that anyone who wants to create a new MCP server in your, in your company can easily create one because the gateway is a quick and easy CLI that not you, not, not that team, but the, but the agent that team is using, like Claude Code or something else, can easily

**[09:32](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=572s)** understand. Um, these are all parts that when put together become really powerful because someone who is-- just wants to create a new MCP server can use the gateway CLI and just in-- easily integrate it with these five components, and then completely focus on their MCP server, right?

**[09:48](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=588s)** And that's why we really think that i- making that kind of one-time investment, which doesn't re- hopefully doesn't require a lot of maintenance and something you can easily do with agents, would lead to several knock-on benefits.

**[10:00](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=600s)** Um, just like an-- just like a higher level view of what this gives you, right? So we already talked about this in terms of the listing of what we think is required, but just looking at once we have this, you have a vision of a gateway which can give you acc- authentication very easily.

**[10:15](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=615s)** You might have your own IdP which you can plug in. You can have delegated identity in terms of users and agents. This is something we think is gonna be really important into the coming year, where we think agents are gonna require newer and novel definitions of identity that, you know, you can uniquely define and think about and

**[10:31](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=631s)** scope for your enterprise using a gateway. We'll ensure that you can have one access control panel for all of your a-- for all of your agents and, and MCPs, and your a- access control can be scoped depending on, like, whether a team is accessing it, whether a user's accessing it, whether a, uh, whether another employee is accessing

**[10:48](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=648s)** it. And finally, observability. And I think observability here is nuanced in the sense that you not only want usage metrics to reflect what MCPs are being used, but you also kind of want to know how, how are your tools being defined.

**[11:02](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=662s)** In a world where MC- the MCP protocol is itself being, uh, developed so rapidly, you kind of want to see how to ad- how-- what are your load-bearing tools, and how do you better adapt them to meet the needs of your various agents.

**[11:14](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=674s)** So I think this is really, really cool and really useful. It kind of, you know, in-- sometimes some people often say that it sounds too good to be true, but I really encourage you to try and take a look at this, uh, and try and, and try and see where you can go from there.

**[11:26](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=686s)** Um, but let's say you have a gateway now, right? We've already talked about, like, the minimum requirements. I think there's a lot of- Exciting worlds that you get, and very easy follow-ons or almost free lunches you kind of get from there.

**[11:39](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=699s)** The first is it's very easy for you to add any new surface. So you can easily have your MCP servers now plug into Claude.ai. They can easily plug into Claude Code.

**[11:47](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=707s)** They can easily plug into Claude Cowork. Because why? Because all of them are kind of, uh, listening to the same gateway, and you kind... You only need to do it one time.

**[11:55](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=715s)** Compare that to the world where you have 40 different MCP servers, and some MCP servers are better configured for only one of these surfaces and one of these clients.

**[12:02](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=722s)** This is really important because this kind of ensures that you can be kind of invariant, uh, to any new surface that comes up. And I know, like, uh, this is something that sounds interesting coming from me, but, like, it's really, really useful for any new enterprise.

**[12:15](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=735s)** It's really, really u-useful for any enterprise to do this. The second is you have far more secured connections that can be built in. Currently, you know, your MCP servers often have access to sensitive data internally, and you...

**[12:26](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=746s)** Any enterprises are worried about, you know, if I send this out to another client, is that data gonna be exfiltrated? What happens to my data? How do I ensure that, you know, my, like, literally years and years of work doesn't go away?

**[12:37](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=757s)** You can now invest in much more secured, uh, connections between your MCP serv-servers that are... between your MCP server and your client that is completely encrypted, uh, and can ensure that you have root of trust in how, uh...

**[12:49](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=769s)** in what kind of data we sent. Uh, and this is really important. I think, like, you know, we've often done... You've often made MCP servers with kind of, uh, play data and things that, you know, enterprises can't really use.

**[12:59](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=779s)** But for enterprises to actually derive the exponential value they can get from this, this is something we need. The third is fast iteration. The real value in, like, ensuring your teams can be decentralized completely is going to be that they can iterate and develop their own workflows much faster.

**[13:15](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=795s)** If the legal team is able to very quickly just change their legal MCP rapidly and iterate on it without repeated secur- uh, security, uh, reviews, that has a massive, uh, effect which can just...

**[13:26](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=806s)** which just builds upon itself. So this is something that shouldn't be underrated. The fourth is that you get very much more standard primitives. So any new MCP server that you want to build kind of has to adhere to primitives that are w- that are within your enterprise and how your enterprise wants to go about it.

**[13:41](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=821s)** A common request, you know, a common problem enterprises have is like, how do I ensure said AI agent meets my standards and operating procedures? A gateway is a way of encoding that.

**[13:51](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=831s)** A gateway is a way of you being like, "These are my standard procedures. These are the primitives I want to see. These are the tools I expect, and these are the things I don't wanna see."

**[13:59](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=839s)** And that's a very quick way of encoding how you as an enterprise want to behave. Uh, the fifth is pluggable credentials, right? What we currently have is certain MCP servers will only ac- uh, accept one type of user authentication, right?

**[14:12](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=852s)** And it's very hard to kind of make sure it, it, it becomes, uh, like, you know, you can have a, a company-wide one or a team-wide one or something with service accounts.

**[14:22](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=862s)** These are all things which are often useful in different cases, and that becomes easier with a gateway because a gateway is, uh... allows any new MCP server to easily support new credentials and swap it in and out in an intelligent manner.

**[14:34](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=874s)** And then finally, it's scalable, right? Like, if you have 40 MCP servers that need to scale from tens to hundreds to thousands to hundreds of thousands of agents, that's a really hard surface to maintain.

**[14:45](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=885s)** A gateway which is able to take all these requests in and farm it out in an intelligent manner is a far better place for your teams to focus on.

**[14:53](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=893s)** Finally, you know, this is not something that's... we think is going to be like we're, we're telling you out of the blocks. We have examples of this both in the open source, you have providers, something in-house, but this is also something we can help with.

**[15:04](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=904s)** This is something I do in my daily basis. If you're interested, I'd love to talk to you about this after this.

**[15:11](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=911s)** Um, but just finally zooming out, right? I wanna, I wanna take these last few minutes to think about where we're going with this. I, like, pitched a version of the MCP world to you that, you know, sounds cool, probably works, but does this really work in the hundreds of things you've been hearing over this conference?

**[15:26](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=926s)** I think what we wanna ensure is the larger picture where things are going is you wanna separate the agent harness from where your data lives. We have many more surfaces coming up.

**[15:35](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=935s)** We see an explosion of agents, but those agents shouldn't be tightly coupled to where... how your data is structured and how your MCPs are structured. An example of this is just the pure definition of an agent should n- like, when you have tens of thousands of the orange box on the left, you don't need to keep...

**[15:54](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=954s)** You don't want to ensure that it has to be opinionated. You don't want, you don't want the things on the right to be opinionated on how this works. We have this working.

**[16:01](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=961s)** Uh, we have an example of this which was released recently, right? Just as an example of this right now, if you have an MCP gateway, you can use... You can easily connect it to Claude Managed Agents, which was released recently, but you can also build it int- use it internally, uh, with your own Claude Agent SDK as

**[16:15](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=975s)** well, right? And this is just an example from the Claude ex- ecosystem. But think about the value of this. As an enterprise, you now have the ability to quickly decide which agents you want to keep in-house, which agents you want to have outside, but that becomes an invariant decision.

**[16:29](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=989s)** The gateway remains regardless. What I'm trying to tell you is that the gateway as an investment will allow you, give you the flexibility to try and, to try and meet the wide-ranging agent needs of the future, and that's going to be really, really exciting.

**[16:43](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=1003s)** Um, and that allows you to not only, uh, not have to think that much about agent design at the moment, but it also allows you to really invest very strongly in opinionated MCP, uh, gateway, uh, primitives.

**[16:56](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=1016s)** So just in summary, uh, I would say three main things here, right? The first and the most important takeaway is to invest in common infra, to not try and roll your own M-MCPs, and to ensure your teams can build their own MCPs.

**[17:08](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=1028s)** Second, we really think gateways for secured connections allow you to build that root of trust. And third, that moves towards a world where we think the agent harness is better able to be separated from your data layer.

**[17:21](https://www.youtube.com/watch?v=CD6R4Wf3jnY&t=1041s)** Um, so yeah, thank you so much. If you're ha- if you're interested in any of this, I'd love to talk. Um, and that was our talk. Thank you so much. [audience applauding] [upbeat music]
