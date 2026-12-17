---
title: "Identity for AI Agents - Patrick Riley & Carlos Galan, Auth0"
video_id: "VSdV-AdSlis"
url: "https://www.youtube.com/watch?v=VSdV-AdSlis"
upload_date: "2026-01-14"
date_precision: "exact"
duration: "1:22:12"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 12577
---

# Identity for AI Agents - Patrick Riley & Carlos Galan, Auth0

[Watch on YouTube](https://www.youtube.com/watch?v=VSdV-AdSlis) · uploaded 2026-01-14 · 1:22:12 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/VSdV-AdSlis-identity-ai-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=VSdV-AdSlis&t=0s)** [on-hold music] We're talking today about identity for AI agents and how we

**[00:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=24s)** authorize, uh, agents, MCP servers, and, uh, the like. Um, we launched a new product, uh, actually this week, so, uh, that made this presentation fun. [chuckles] Uh, had a major release just a few days ago, um, for several of these features and GA-ing these.

**[00:44](https://www.youtube.com/watch?v=VSdV-AdSlis&t=44s)** Um, um, additionally, I should probably preface by saying a lot of this workshop material has been repurposed and, um, our, our architect, uh, Abhishek, he goes by nickname [REDACTED:username], [chuckles] um, uh, kind of prepared a lot of this, and we've kind of massaged it into this presentation.

**[01:04](https://www.youtube.com/watch?v=VSdV-AdSlis&t=64s)** Um, yeah, uh, so we're gonna cover each of these in depth and some of the core features of this new release, whether it's Token Vault, um, Async Auth. Uh, we're not going deep on FGA, but, uh, just know that there is another kind of sub-product, if you will, that's all around role-based access control.

**[01:29](https://www.youtube.com/watch?v=VSdV-AdSlis&t=89s)** Um, there's an open source project around, uh, Fine-Grained Authorization,

**[01:35](https://www.youtube.com/watch?v=VSdV-AdSlis&t=95s)** um, which really extends this feature set, but that's really kind of another talk. Um,

**[01:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=100s)** so yeah, that's some of the things we'll be talking. Uh, quick intros. Uh, uh, it's my first time at AIE, so [chuckles] thank you, guys. It's been awesome week already.

**[01:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=111s)** Learning so much. Um, um yeah, I'm, I'm from Raleigh, not, not actually a Shire, but [chuckles] uh, this is a little bit about me. Um, and, uh, yeah, it's been great.

**[02:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=123s)** I came over from to [REDACTED:username] from Red Hat, and I've learned a lot about the identity space in the last four years. Um, I'm going to roll over to Carlos.

**[02:13](https://www.youtube.com/watch?v=VSdV-AdSlis&t=133s)** Yeah. Hi. Um, yeah, I'm, I'm Carlos. I'm co-host with, uh, Patrick for this workshop today. Um, first time in New York. First time in the US. [chuckles] Uh, so great so far.

**[02:26](https://www.youtube.com/watch?v=VSdV-AdSlis&t=146s)** Uh, thank you for the welcoming. Um, I'm based in Spain, in [REDACTED:location]. If you know the place, it's a beautiful island. Um, I joined Au- [REDACTED:username] and Okta, um, a little bit more, uh, two years.

**[02:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=162s)** Father of two and, well, yeah, it's a little bit of about myself.

**[02:49](https://www.youtube.com/watch?v=VSdV-AdSlis&t=169s)** So I'm gonna-- I wanna start this with a vision that Okta and [REDACTED:username] share. Uh, this is, uh, to free everyone to safely use any technology. And the fun fact about this is, is it's a vision that precedes the AI agent era. [chuckles]

**[03:09](https://www.youtube.com/watch?v=VSdV-AdSlis&t=189s)** Uh, and still stands, uh, because at the end of the day is what, what we do. Uh, we deal with identity for past, present, and future technology. And yeah.

**[03:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=204s)** Um, just to give a little bit of

**[03:31](https://www.youtube.com/watch?v=VSdV-AdSlis&t=211s)** what's the challenge. Uh, so I said that our vision is just, just to free, uh, anyone to use any technology. But it doesn't mean that all the technologies are the same and all the technologies has the same, uh, challenges.

**[03:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=226s)** Uh, it's obvious that agents bring new challenges, new threats. And just to illustrate, uh, this is an updated list of the OWASP, uh, LLM top 10. Um,

**[04:02](https://www.youtube.com/watch?v=VSdV-AdSlis&t=242s)** so you can see new things that they didn't exist before. So yeah, obviously, we need to, to solve new problems.

**[04:12](https://www.youtube.com/watch?v=VSdV-AdSlis&t=252s)** Um, so how, how we model for how we think about agents in [REDACTED:username]. So

**[04:22](https://www.youtube.com/watch?v=VSdV-AdSlis&t=262s)** we think, yeah, so far we've seen interactive agents, chatbots, code editors, but this is unlikely the, the future.

**[04:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=274s)** We start to see other, uh, modalities where the agents doesn't run anymore in a, in interactive way. Um, task runners or autonomous agents is something that is very popular these days.

**[04:53](https://www.youtube.com/watch?v=VSdV-AdSlis&t=293s)** But beyond that, we see a future where fully autonomous agents can do things, uh, either on behalf of the users or maybe just because agents will start talk to other agents.

**[05:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=314s)** So this is how-- These are four pillars that we believe will cover all these new modalities. The first one is,

**[05:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=324s)** uh, AI needs to know who I am. So this is, this is key. Uh, if the agent doesn't know who I am, it can never apply any security or any restriction or any authorization, authentication because-

**[05:39](https://www.youtube.com/watch?v=VSdV-AdSlis&t=339s)** Yeah

**[05:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=340s)** ... I'm just anonymous source or actor in this, and this is important. The second is

**[05:50](https://www.youtube.com/watch?v=VSdV-AdSlis&t=350s)** obviously the agents will be autonomous enough, but it doesn't mean that it will be alone. It will be do- just doing things on its own. Eventually, they will need to access other services to consume other resources.

**[06:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=363s)** So AI needs to call APIs on, on my behalf as a user.

**[06:11](https://www.youtube.com/watch?v=VSdV-AdSlis&t=371s)** But sooner or later, the agent will try to do something riskier or something that I don't f- I don't think as a user the agent should do on its own, uh, without any supervision, uh, from my side.

**[06:27](https://www.youtube.com/watch?v=VSdV-AdSlis&t=387s)** So AI can request my confirmation. And lastly, um, AI access

**[06:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=396s)** should be fine-grained. So I need to, to give the agent control to access my resources, but not any resource, not any collection or document or anything. It's just, it has to be on my hands to what the, the agent can access and what not.

**[06:54](https://www.youtube.com/watch?v=VSdV-AdSlis&t=414s)** And just to, to also introduce where Okta and [REDACTED:username] can play or complement each other.

**[07:05](https://www.youtube.com/watch?v=VSdV-AdSlis&t=425s)** So we talked about a user, and it could be me, it could be you, but eventually will be an employee within an enterprise or a company. And in this case, the employee is not only acting on his own behalf, he's also representing the company.

**[07:22](https://www.youtube.com/watch?v=VSdV-AdSlis&t=442s)** And i-in, in those cases, the company needs also control what exactly those agents that are acting on behalf those employees are doing. So that's where, uh, Okta also plays a, a important part.

**[07:37](https://www.youtube.com/watch?v=VSdV-AdSlis&t=457s)** And in the other end, [REDACTED:username] is what we, uh, the, the, the capabilities and features that we've implemented, I think is where they connect. Yeah.

**[07:48](https://www.youtube.com/watch?v=VSdV-AdSlis&t=468s)** Yeah.

**[07:48](https://www.youtube.com/watch?v=VSdV-AdSlis&t=468s)** Just trying to understand, you said the agent needs to know who you are.

**[07:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=471s)** Yes.

**[07:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=471s)** Who you are as what? As the user, as the holder, as the one with the permission? What-

**[07:57](https://www.youtube.com/watch?v=VSdV-AdSlis&t=477s)** Uh, it's the subject of the, the, the operation that you're doing.

**[08:01](https://www.youtube.com/watch?v=VSdV-AdSlis&t=481s)** Yeah.

**[08:01](https://www.youtube.com/watch?v=VSdV-AdSlis&t=481s)** I-- it could be anything. It could be you as an employee, it could be you as a owner or something, as an administrator or something, but at the end, it's a person, a human-

**[08:10](https://www.youtube.com/watch?v=VSdV-AdSlis&t=490s)** Yeah. Yeah

**[08:12](https://www.youtube.com/watch?v=VSdV-AdSlis&t=492s)** ... in, in the scenario I was talking about.

**[08:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=494s)** Yeah.

**[08:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=494s)** Is, is this what acc- what, what permission the agent have access to, or who has access to the agent's capabilities? I'm not-- Like, I don't understand-

**[08:28](https://www.youtube.com/watch?v=VSdV-AdSlis&t=508s)** Both. Yeah.

**[08:29](https://www.youtube.com/watch?v=VSdV-AdSlis&t=509s)** What the, the who refers to here.

**[08:32](https://www.youtube.com/watch?v=VSdV-AdSlis&t=512s)** We're g- Oh, sorry. We are definitely touching on both. So yes, let's-- Yes, and time for your questions at the end, absolutely. Let's make sure. Thank you.

**[08:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=522s)** Thank you.

**[08:43](https://www.youtube.com/watch?v=VSdV-AdSlis&t=523s)** Thank you.

**[08:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=525s)** All right. So let's get deep on exactly what we are going to present today. Uh, we talk about four pillars, um, not in a particular order, but we are-- I'm gonna to introduce, uh, one of the three, which is, uh, how we made possible one of the three, which is, um, AI can request my approval.

**[09:06](https://www.youtube.com/watch?v=VSdV-AdSlis&t=546s)** Um, for that, we implemented Async Auth as part of the Auth0 for, uh, AI Agents offering. And basically, this feature, what it does is

**[09:19](https://www.youtube.com/watch?v=VSdV-AdSlis&t=559s)** creates a mechanism and, and a protocol for the agent to reach out the user when an operation needs to be approved by the human in, in, in this flow.

**[09:30](https://www.youtube.com/watch?v=VSdV-AdSlis&t=570s)** It's-- It seems simple. Um, it is in, in essence, but well, it's security. [laughs] [laughs]

**[09:38](https://www.youtube.com/watch?v=VSdV-AdSlis&t=578s)** But, um, it's built on top of, uh, client-initiated authentication. Uh, sorry, client-initiated backchannel authentication protocol.

**[09:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=585s)** Mm-hmm.

**[09:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=585s)** It's an OIDC, uh, specification.

**[09:49](https://www.youtube.com/watch?v=VSdV-AdSlis&t=589s)** Mm-hmm.

**[09:49](https://www.youtube.com/watch?v=VSdV-AdSlis&t=589s)** It is-- Yeah. So i-in this scenario, it's the agent that is initiating the authentication and authorization. So the agent is running, maybe it could be a long-run autonomous thing, and at some point needs to make a purchase or make something that is flagged as risk.

**[10:10](https://www.youtube.com/watch?v=VSdV-AdSlis&t=610s)** Uh, so with, with Async Auth, uh, and with a simple SDK code, it can initiate, um, a, a, an authorization request that materializes a notification to the user. The user receives the details of that transaction-

**[10:28](https://www.youtube.com/watch?v=VSdV-AdSlis&t=628s)** Yeah

**[10:28](https://www.youtube.com/watch?v=VSdV-AdSlis&t=628s)** ... well-structured. The user acknowledges that, approves that, and then that approval gets back to the, to the agent in form of an access token, and that access token contains the exact details that the user approved.

**[10:44](https://www.youtube.com/watch?v=VSdV-AdSlis&t=644s)** And yeah, I'm gonna hand over to Patrick for this one.

**[10:48](https://www.youtube.com/watch?v=VSdV-AdSlis&t=648s)** Awesome. Yeah. Thank you, Carlos. And yeah, good question. Thank you for the questions. Uh, the, the Token Vault, uh, is the other kind of like, you know, major feature we're introducing with this AI-- more AI-targeted [REDACTED:username] release.

**[11:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=663s)** Um, Token Vault is a new mechanism for persisting your upstream, uh, resource refresh tokens. So... I'm sorry, refresh tokens. And you may have used [REDACTED:username] be-before, right? For social providers, um, or in tangent with like other identity providers.

**[11:23](https://www.youtube.com/watch?v=VSdV-AdSlis&t=683s)** Um, this makes use cases with agents much, much easier. Um, so we, we, we have a really fine-grained OAuth flow which allows you to exchange tokens, so, on, on behalf of users.

**[11:37](https://www.youtube.com/watch?v=VSdV-AdSlis&t=697s)** So I can s- you know, I can send my access token or my application's refresh token, um, whether it's for an API, whether it's for my application. Um, and I can then request scopes for an upstream, uh, you know, service.

**[11:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=711s)** So whether that's accessing Slack API or Facebook API or, um, any, any other identity, you know, uh, s-scoped API. Um, so yeah, and we, we actually persist scopes. We manage lifetimes of tokens.

**[12:06](https://www.youtube.com/watch?v=VSdV-AdSlis&t=726s)** Um, we do a lot of handling there to ensure that your SDK life is very easy. Um, and that your agent stays online, and it's, it's, it's available, and it's secure.

**[12:17](https://www.youtube.com/watch?v=VSdV-AdSlis&t=737s)** Uh, um, yeah, we've been testing this flow really [chuckles] extensively, um, but you can kind of get a picture of what is going on under the hood and, um, [lips smack] yeah.

**[12:28](https://www.youtube.com/watch?v=VSdV-AdSlis&t=748s)** Uh, we'll talk more about Token Vault in the, in the workshop. It'll make a lot more sense when we get in there. Um, I do wanna kinda highlight a few flows, though, um, where w- you know, I mentioned refresh token and access token.

**[12:41](https://www.youtube.com/watch?v=VSdV-AdSlis&t=761s)** Um, as we are digesting each of the agentic frameworks, you can kind of see that, well, it may differ if you're using a single-page app, right? And, uh, you know, you're-- you don't have a back end, which is as, you know, uh, as secure.

**[12:56](https://www.youtube.com/watch?v=VSdV-AdSlis&t=776s)** You're-- or you're wanting to access an external API. Um, in these cases, especially, like, with LangGraph, uh, we, we use an access token. And it's short-lived access token. Um, that's simply because LangGraph stands up an external API.

**[13:10](https://www.youtube.com/watch?v=VSdV-AdSlis&t=790s)** Um, there's a LangGraph protocol around the LangGraph CLI. So yeah, in this case, like, we kind of model that flow. Whereas, like, other flows, you may just have a native app or a simple Next.js regular web app, um, traditional web app with your agent running embedded.

**[13:28](https://www.youtube.com/watch?v=VSdV-AdSlis&t=808s)** Um, then, yeah, in this case, like, a refresh token may fit your use case perfectly fine. Um, and then I, I think as we're gonna talk later, there's also cases where, you know, maybe you have an asynchronous agent accessing other data.

**[13:44](https://www.youtube.com/watch?v=VSdV-AdSlis&t=824s)** Um, we have a new mechanism now called a custom API client, um, which can allow an MCP server, for example, to access remote data. Um, so that's kind of the conceptually what we've done at [REDACTED:username].

**[13:56](https://www.youtube.com/watch?v=VSdV-AdSlis&t=836s)** We've just taken agent, and we've kinda modeled it as a client, and we've taken your APIs and kind of modeled them as traditional OAuth resource servers or APIs in our platform.

**[14:07](https://www.youtube.com/watch?v=VSdV-AdSlis&t=847s)** Um, so yeah, that's a little about what's going on here. I've kinda listed some details about token exchange on the slide. Um, yes, the-- just know that the subject token type is kind of type of e-exchange, whether access or refresh.

**[14:21](https://www.youtube.com/watch?v=VSdV-AdSlis&t=861s)** The subject token is your, your token, um, the user token being exchanged for the third-party token. Um, [lips smack] let's see. The-- This is a really quick GIF of, um, our interrupt flow with LangGraph.

**[14:37](https://www.youtube.com/watch?v=VSdV-AdSlis&t=877s)** Uh, recently wrote this. Um, so it just shows kind of, you know, what the, what the mechanism looks like. It's a-- If the prompt says, uh, you know, "I need access to my calendar," we have a s- a Google social provider.

**[14:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=891s)** Um, we have an interrupt, uh, you know, as part of our SDK. It will feed you back the, the mention that you need to request additional scopes. We then do the token exchange from Token Vault, get you a new access token, and then you can up-- access your upstream provider.

**[15:07](https://www.youtube.com/watch?v=VSdV-AdSlis&t=907s)** Um, [lips smack] really quite simple in our, in our framework now. Um, quickly about MCP, and then we'll dive into the workshop. Um, MCP's very new for us. We just launched a preview, um, but we've been avidly w- [chuckles] working on this for quite some time.

**[15:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=924s)** Um, but yeah, you can kind of see where we've modeled the MCP server also as a client. Um, and yes, there are cases where agent is a client talking to MCP server, which is also a client talking to upstream APIs.

**[15:39](https://www.youtube.com/watch?v=VSdV-AdSlis&t=939s)** So, um, and that's, that's actually what we're going to show today. [laughs] Um, but yes, the, the flow is quite similar, and we'll talk more about MCP semantics and, um, you know, how we've implemented dynamic client registration and, um, kind of what we have here.

**[15:55](https://www.youtube.com/watch?v=VSdV-AdSlis&t=955s)** Uh, [chuckles] these are totally from, uh, our teammates, so, uh, [laughs]

**[16:00](https://www.youtube.com/watch?v=VSdV-AdSlis&t=960s)** uh, just trying to pick our favorite slides. Um, and yeah. And a-as far as the workshop, uh, I think we're planning to just kind of high-level, highlight each section.

**[16:11](https://www.youtube.com/watch?v=VSdV-AdSlis&t=971s)** Um, if you don't want to work through it, that's okay. You can follow along. If you want to work through it and you're more hands-on, um, that's fine too.

**[16:19](https://www.youtube.com/watch?v=VSdV-AdSlis&t=979s)** Um, and yeah, we really, truly appreciate all your feedback. We do have time at the end for questions and all kinds of feedback, so, um, we would love that.

**[16:28](https://www.youtube.com/watch?v=VSdV-AdSlis&t=988s)** And, um, yeah, this is what we are building, um, today.

**[16:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=993s)** Um, basically w-we are building an agent Next.js app. Um, what's nice about Vercel's platform, right, is we can build MCP tools alongside our agent in the same infrastructure quickly.

**[16:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1006s)** We can then use the agent client to communicate with the MCP server and then leverage the MCP server to talk to third parties. So, um, that's really powerful, and, you know, it's secure, and it's easy to build.

**[16:59](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1019s)** Um, you know, we, we feel quite good about several [chuckles] areas of the s- the security stack there. [chuckles] But, uh, yeah, I think this is kind of the, the rough idea of, like, a lot of typical flows you might see, um, you know, in the industry.

**[17:16](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1036s)** Um, yeah, so, uh, I'm gonna... Yeah, so if we can pull it up and get going. [chuckles]

**[17:23](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1043s)** Yeah.

**[17:23](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1043s)** So let's see. Uh, yeah. Hopefully, everybody's able to capture the link. Um, and ch-ch-ch-ch-choo. All right. Uh, so yeah.

**[17:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1054s)** Yeah. While, while Patrick is, um, showing and kind of doing the workshop, um, I'll be available for anyone has a question or, uh, a problem with, with the show-- workshop itself.

**[17:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1066s)** Just raise your hand, and I will approach you. [lips smack]

**[17:50](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1070s)** Awesome. Awesome. Um, yeah. And, uh, I'll do, like, a quick intro, then kind of showcase what it does, and we'll kind of step through this journey of building that topology.

**[18:01](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1081s)** Um, so yeah. Uh, the welcome is really just around getting your dependencies and getting, um, a, a, a client. And so I guess the first step here, we, we have a, a root tenant, an upstream IdP for you.

**[18:20](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1100s)** So this is kind of a little more of an enterprise use case. So let's say you have a, a core IdP provider, um, that, you know, you, you tap into for, like, upstream API management or upstream identity.

**[18:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1114s)** Um, so we have this, like, fictitious, uh, stock trade application, uh, which looks like this. Um, and this application, basically the idea is, is that, you know, consumers can come here, they can access a stock API, they can establish identity here.

**[18:53](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1133s)** But this, uh, uh, this application also exposes a stock, an API for downstream consumers, and downstream agent clients and, and additional consumers. So we have a, basically a link, a, a federated, a linked access, uh, with our OIDC connection, um, to this, to this tenant.

**[19:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1154s)** Um, so yeah. Uh, so the first part is really just, um, getting your, um, your client. Um, I already have a client, but where you would start here is basically just, um, going through [REDACTED:username]'s stack and getting, um, uh, a tenant and starting to get your client developer keys.

**[19:37](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1177s)** Um, w- so we'll add auth as the, as a subsequent step, but I'll show the, like, the first step where we just have a really simple agent and then we're, we're adding on, um, identity and then authorization.

**[19:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1191s)** Uh, so, so yeah, these are some prerequisites. Node, pnpm, standard toys. [laughs] Um, [REDACTED:username] CLI. So we use a CLI for a lot of CLI management of our stack. It makes some things easier.

**[20:07](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1207s)** We use a combination of Terraform and CLIs, um, in this demo. Um, and yeah. So that's kind of the conceptual overview and some of the, like, major dependencies. Um, after you've created your, your client and kind of signed up here, um, we've got a link to it here.

**[20:27](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1227s)** Um, you should be ready to go for spinning up your tenant. Um, but yeah, I'll talk more about that in step two. Um, so yeah, let's start with the very beginnings here.

**[20:38](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1238s)** Um, so we're, in this step, we're just, we're, we're building our downstream chatbot, and this is a downstream application that we're just spinning up. Hasn't connected to anything yet, and we're adding, we're adding on this upstream provider and adding on access, um, with agents and with tools.

**[20:58](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1258s)** Um, and so yeah. Uh, I used OpenAI with my agent, but yeah, you'll need, uh, an OpenAI API key. Um, this is the repo which has the base le- um, the base template.

**[21:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1274s)** I'll give you a branch at the end which has all of the, uh, changes we make in this workshop. Um,

**[21:21](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1281s)** and, and yeah. So let's take a look at what that looks like. Go for it, Carlos.

**[21:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1293s)** So, so I'm gonna add agent. Okay. Oops.

**[21:48](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1308s)** Okay. Go for it. You want to go?

**[21:53](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1313s)** One, two?

**[21:53](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1313s)** Sure.

**[21:55](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1315s)** So well, yes, standard, uh, chatbots. Um, so at this point when, when, when you start, if you try to do anything other than just regular gen AI questions, you will get just the model, nothing else.

**[22:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1334s)** But, um, the important part is if we try to, to ask the model who I am-

**[22:21](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1341s)** Yeah. [laughs]

**[22:22](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1342s)** ... that's when the model then says, "Okay, I don't know who you are. I don't know which day is, so I don't... I know nothing."

**[22:31](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1351s)** The same for, in this case, this is a downstream of a trade, uh, app. If we try to consume data from that trading service, like again, the chatbot will tell you, "I know nothing." [laughs]

**[22:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1366s)** Uh, so let's, let's fix that. Um, let's give, uh, the chatbots awareness, uh, first of the service, uh, and, and tools, and then also-

**[22:57](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1377s)** Yeah

**[22:57](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1377s)** ... authentication. So let's, let's authenticate and-

**[22:59](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1379s)** Yeah

**[23:00](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1380s)** ... let the, the agent know who, who I am.

**[23:05](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1385s)** Okay.

**[23:05](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1385s)** Uh-

**[23:05](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1385s)** So that's okay. Yeah, keep going. I'm gonna-

**[23:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1388s)** Yeah

**[23:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1388s)** ... I'll apply this.

**[23:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1388s)** So, well, I'll try to sync with Patrick here.

**[23:13](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1393s)** Yeah, yeah. [laughs]

**[23:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1394s)** Um, yeah, this is pretty standard. I think you saw this in several workshops already just today, and imagine several times in the last weeks. But yeah, we are, uh, in the Vercel, uh, AI SDKs.

**[23:27](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1407s)** We will introduce the, uh, get stock price tool.

**[23:31](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1411s)** Yeah.

**[23:32](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1412s)** Um, and later the, uh, authentication part.

**[23:37](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1417s)** Yes.

**[23:38](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1418s)** So let's go for the simple thing. Um, in this case, Patrick is cheating because he has all- [laughs] ... everything in his stash.

**[23:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1426s)** Uh-

**[23:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1426s)** So it won't be that easy for you guys, but... [laughs]

**[23:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1431s)** Rest assured that, uh-

**[23:52](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1432s)** Yeah

**[23:53](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1433s)** ... I'm gonna say-

**[23:53](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1433s)** So let, let's run it again. Um-

**[23:55](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1435s)** I was gonna say, rest assured, all of the code that's here- [laughs] ... is, is in his stash. So-

**[24:00](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1440s)** Yeah

**[24:00](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1440s)** ... you don't have to worry about that. [laughs] That-

**[24:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1443s)** So, um, let's go back to the chatbot, and let's ask again about prices.

**[24:10](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1450s)** If you guys want us to try to follow along, you're gonna give an overview of the workflow before we start.

**[24:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1455s)** Okay. Am I supposed to try and keep up with what you're doing? Yeah, that's hard, right? Yeah. [laughs] Let's, let's, let's complete everything, right?

**[24:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1464s)** Yeah.

**[24:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1464s)** Yeah, okay. Yeah, good. Good call. You can tell it's the first time we run this lecture. [laughs] [laughs] [laughs]

**[24:32](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1472s)** Pretty awesome. All right, so let- let's, let's, let's make, uh, an actual... Or let's start, uh, with, uh,

**[24:43](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1483s)** um, trading questions or at least get info questions about it. Okay, cool. So now we've got the chat box and the agent, um, connected to the upstream API.

**[24:58](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1498s)** Yeah, exactly.

**[24:59](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1499s)** Uh, in this case, it's a public service, it's a public endpoint, so no authentication authorization was required.

**[25:04](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1504s)** Right.

**[25:05](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1505s)** Let's try... So let's, let's move along.

**[25:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1508s)** Okay.

**[25:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1508s)** Um, there are more info in that page, but let's-

**[25:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1514s)** Oh, sorry.

**[25:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1515s)** Yeah.

**[25:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1515s)** I know.

**[25:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1515s)** No, no, no, it's okay.

**[25:16](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1516s)** It's okay?

**[25:16](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1516s)** I was gonna say that let's go back to the kind of important stuff.

**[25:19](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1519s)** Okay.

**[25:19](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1519s)** Um, all right. What happens if we want to read not public, uh, data from the upstream service, but personalized data? So data that I, as a resource owner, own.

**[25:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1536s)** In this case, it's... We are going to use, uh, Token Vault. So basically, when, when we logged in... Can you go back, uh, to chatbot really quick?

**[25:43](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1543s)** Uh, yeah, yeah, yeah.

**[25:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1545s)** So, so far we didn't go through any login process. So there is no who I am or anything like, so it's just, um, anonymous, uh, session so far. But at some point we will log in.

**[25:58](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1558s)** We will log in in the, uh, agent UI.

**[26:02](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1562s)** Yeah.

**[26:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1563s)** Right? And but that will give us a relation- a trust relationship between us and the agent alone.

**[26:11](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1571s)** We need to go beyond that. We need to establish a relationship also. It's, it's kind of a, a three-way thing. It's us, it's the upstream service, and the agent.

**[26:21](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1581s)** So we need to establish this triangle relationship, right? And we do that, we will do that through Token Vault. We will, uh, first authenticate the agent. That in exchange will issue an ID token and an access token.

**[26:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1596s)** Uh, an access token that basically authorize us to use the agent at all. But we can u- with Token Vault we can use, uh, once we establish the third relationship, we can use that access token to exchange, to exchange it for an upstream access token.

**[26:54](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1614s)** Yeah.

**[26:54](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1614s)** And that's what Token Vault does. What it does is once we connect our upstream app, in this case the Demo Trade App,

**[27:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1623s)** [REDACTED:username] will start storing the refresh token and dealing with the issuance that, of the access tokens. So we store the refresh token, we store the, the access token for as long as it, it, u- u- until it expires.

**[27:20](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1640s)** And every time the agent needs to access this data, it runs the refresh token, uh, grant to obtain a new access token. And that is issued back to the agent.

**[27:32](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1652s)** So yeah, yeah.

**[27:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1654s)** Yeah, so can I-

**[27:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1654s)** So that's, that's more or less the, the graph.

**[27:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1656s)** Can I-

**[27:37](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1657s)** Yeah.

**[27:37](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1657s)** Yeah.

**[27:37](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1657s)** Yeah, jump in, please.

**[27:38](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1658s)** Talk through, uh... So yes, um, you know, it's also going to show just adding the basic auth for your user and, and Belt, and then adding on, uh, these, these Token Vault requests.

**[27:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1671s)** Um, the... So SDK code here kind of walks you through, like, the sign up, the Terraform, all of the tenant setup, um, so that you can start to use these services, right?

**[28:06](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1686s)** So that you can access Token Vault, so you, you can start using identity with providers. Um, this is a very new feature set with some of these features. So you'll, you'll notice, like, in some of our configuration, you're enabling a connected accounts feature with our new My Account API.

**[28:27](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1707s)** Um, you're, you know, setting up grant types for your client application, your agent application, um, and you're configuring your OIDC connection. Um, um, so yeah. Um,

**[28:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1722s)** I don't know if we wanna sh- Uh, let's keep moving and then we can-

**[28:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1725s)** Yeah

**[28:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1725s)** ... kind of show the tenant. Um, um, but these are kind of the steps, um-

**[28:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1731s)** Yeah

**[28:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1731s)** ... we can apply to just adding, uh, basic identity and yeah, I'll talk to you while I'm doing that.

**[28:57](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1737s)** Yeah, here they are, all the steps are there. Um, references, links, and everything you need in case you want this, if you wanna do this later or at home.

**[29:05](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1745s)** Um, all right. So...

**[29:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1748s)** That's right. So the two-

**[29:10](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1750s)** So at this point what we're gonna do is bring the login button to the agent, basically. [laughs]

**[29:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1755s)** Yeah.

**[29:16](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1756s)** Yes. Um-

**[29:17](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1757s)** So just kind of show what that looks like.

**[29:20](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1760s)** Yeah. So...

**[29:23](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1763s)** Uh, route.

**[29:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1764s)** Yeah.

**[29:25](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1765s)** So...

**[29:25](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1765s)** So we use [REDACTED:username] SDK for Next.js. That provides a middleware, um, and-

**[29:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1773s)** Not the right one. Hang on one second

**[29:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1774s)** ... and a wrapper, uh, for our route.

**[29:38](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1778s)** Let's see.

**[29:39](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1779s)** Sorry, one second.

**[29:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1780s)** Yeah.

**[29:41](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1781s)** I think it's that. Oh, it's complaining. Sorry. [laughs] Conflicts.

**[29:47](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1787s)** There we go. Okay, there we go.

**[29:50](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1790s)** There we go. Yeah, a huge change. [laughs] [laughs] It's intimidating, but it's because, um, it's dealing with the connected account. I think, uh, we are in the process of simplifying that in the SDKs-

**[30:02](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1802s)** Yes

**[30:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1803s)** ... way more. Uh, but yeah. Uh- Sorry, what is this file? So this is the Next.js, uh, route for the chat.

**[30:12](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1812s)** Yeah. So we've, we've taken the page, um, that, yeah, has the, the chat, um, client. Uh, so that's, yeah, it's just your s- your standard Next.js-... page. And, um, yeah, this is our wrapper, um, which then makes it so it really forces login, um, or gives you a redirect.

**[30:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1833s)** Just a-

**[30:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1833s)** Um, yeah.

**[30:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1834s)** Hi. Just a fact. I have an agent.

**[30:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1836s)** Yes.

**[30:37](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1837s)** And I'm trying to add authentication to this agent.

**[30:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1840s)** Yes.

**[30:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1840s)** Okay. Where does this fit in?

**[30:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1842s)** This is an embedded agent within the Next app. So yes. Th- this chatbot is an embedded agent. Um, we'll show other-

**[30:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1851s)** So I'm telling you what I'm, what I'm-

**[30:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1851s)** ... external agents

**[30:52](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1852s)** ... trying to do is I have the existing deployment.

**[30:55](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1855s)** Yeah.

**[30:55](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1855s)** With additional components you're sharing with me right now.

**[30:58](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1858s)** Yes.

**[30:58](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1858s)** Add to my existing deployment.

**[31:00](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1860s)** Yeah.

**[31:00](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1860s)** And what's out of the box?

**[31:01](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1861s)** Yeah. So it's really these wrappers, uh, from the SDK, which wrap an endpoint, um, you know, whether it's a page route or, um, something else. Um, so yeah, and then this is pretty standard with, like, our Next.js SDK now.

**[31:17](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1877s)** Um, we establish a session. Um, so yeah, it'll show login, but that's ... There's, there's really not a lot of magic here. Um, we are, however, requesting this new connected accounts to see if you have a federated connection.

**[31:31](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1891s)** So, um, that's kind of the confusing part here because, like, you know, the old school [REDACTED:username] flows would not have that. Like, y- you know, we, we wouldn't be requesting upstream providers in many cases or other APIs.

**[31:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1905s)** Um, but in this case, yes, we are using a federated provider. And, um, so yeah, it's, it's a little more contrived, I guess. Um, and yeah, we're creating a client.

**[31:56](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1916s)** There you can kind of see the OIDC options we're providing, which are, uh, you know, are specific for OIDC. And then, um, this connect account endpoint, um, is, is new.

**[32:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1928s)** That's going to enable our new connected accounts API, um, for managing all of your accounts. Um, I, I think that's ... Yeah, so let me show that and kind of, yeah, go for it.

**[32:19](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1939s)** Yeah.

**[32:20](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1940s)** Okay. Um-

**[32:23](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1943s)** Uh-

**[32:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1944s)** So that was code, um, I think-

**[32:27](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1947s)** Yeah.

**[32:28](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1948s)** Yeah.

**[32:28](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1948s)** Let me restart it.

**[32:29](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1949s)** That was certain. All right. Okay. Let's try it again.

**[32:32](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1952s)** Yeah, run it again.

**[32:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1954s)** No, it didn't. [laughs]

**[32:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1956s)** It's, it's, it's, uh-

**[32:38](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1958s)** All right. Awesome.

**[32:38](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1958s)** So I'm gonna sign out and sign in.

**[32:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1960s)** Yeah. So we sign out. Um, so at this point, it's, it's up to you if you want to place a login button or whatever login UX is suits best with, with you.

**[32:52](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1972s)** Yeah.

**[32:52](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1972s)** In this case, just to simplify, if you try to access the URL, it will just prompt you with the login screen-

**[32:58](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1978s)** Yeah

**[32:58](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1978s)** ... right away. Um, so we log in now. Um-

**[33:02](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1982s)** Yeah

**[33:02](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1982s)** ... at this point we are, well, we, it doesn't show-

**[33:05](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1985s)** I think so

**[33:05](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1985s)** ... but we are logging-

**[33:07](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1987s)** Yeah, yeah

**[33:07](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1987s)** ... to the upstream IDP.

**[33:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1988s)** Yes.

**[33:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1988s)** So using just one credentials. And then, uh, well, at least, uh, now-

**[33:16](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1996s)** Yeah

**[33:16](https://www.youtube.com/watch?v=VSdV-AdSlis&t=1996s)** ... uh, it knows that I've got a session, uh-

**[33:20](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2000s)** Yeah

**[33:20](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2000s)** ... and who I am.

**[33:22](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2002s)** Let's see. Yeah.

**[33:25](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2005s)** Awesome. So it got the profile from the IDP. It load that to the context.

**[33:31](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2011s)** Yeah.

**[33:31](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2011s)** So now it knows who, who I am.

**[33:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2014s)** Yeah. In, in this fictitious application, like, this is also the same identity that's, uh, I'm sorry, that's linked with, uh, the, the stock trader. Uh, or, sorry.

**[33:47](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2027s)** Uh, yeah, this dashboard. So, uh, so yeah, th- your identities are now linked between, you know, these applications. You're using an upstream provider, and you'll also see shortly that they'll be linked with your MCP tools as well, so.

**[34:01](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2041s)** Uh, okay. Uh, so we've got identity for, we've got login. Um, we've got an embedded agent running locally. Um,

**[34:11](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2051s)** um, what else-

**[34:13](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2053s)** Right

**[34:13](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2053s)** ... do we want to talk about in this step? Are we ready to go on? [laughs]

**[34:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2055s)** Okay. So it knows who I am, but it doesn't know what I own. What, what is the ... It doesn't have access to the-

**[34:25](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2065s)** Yeah

**[34:25](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2065s)** ... trading service resources that I own in ... So if you go back to the-

**[34:30](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2070s)** Yeah. To here

**[34:31](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2071s)** ... uh, Demo Trade app, one sec.

**[34:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2073s)** Uh, yeah. This one?

**[34:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2074s)** Yes. So my balance is 10K. I've got these recent orders.

**[34:41](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2081s)** Yeah.

**[34:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2082s)** Uh, so on and so forth. So how can we give the agent access to all this data?

**[34:47](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2087s)** Yeah. So, all right.

**[34:50](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2090s)** So the first step is, as we said earlier-

**[34:53](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2093s)** Yeah. Yeah

**[34:53](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2093s)** ... we need to connect the two accounts. So even if we are using the same credentials, we still didn't say explicitly, or the end user didn't said the ex- explicitly to the agent, "Hey, I, I know, I, I want you to know who I am, but I didn't give you permissions to access my account yet."

**[35:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2114s)** So that's the step you are doing.

**[35:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2115s)** Yeah.

**[35:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2115s)** Connected the accounts, and that's when we prompt the user with these extra permissions that the agent needs, these extra scopes. All right? And that's when the relationship is established.

**[35:27](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2127s)** Uh, so now the agent knows that, uh, I have access to this account-

**[35:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2133s)** Yeah

**[35:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2133s)** ... with that exact permissions. Nothing more, nothing else.

**[35:37](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2137s)** Yeah. Yep. Um, and, uh-

**[35:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2140s)** So, yeah

**[35:41](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2141s)** ... yeah, so next I think is just adding some tools which can now leverage this account. Um, so I'm gonna jump into portfolio tools.

**[35:53](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2153s)** Um, and this is getting into that token exchange. And, um, yeah, now we can start to ask more pertinent queries, right? We can say, "Can you view my portfolio?"

**[36:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2163s)** Um, and, uh, yeah, we're not gonna give you access yet to create orders. That'll be, uh, the next pieces. Um, but yes, uh, this kind of shows how our SDK kind of models getting an access token for another connection or upstream, um, how to, how to leverage shared tools in TypeScript, um- I think

**[36:28](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2188s)** what's really nice here is that these tools can be versatile. They can be shared between whether it's an agent tool or an MCP tool. Um, hopefully your framework has, you know, TypeScript support.

**[36:39](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2199s)** Um, that's also a really nice, uh, capability and tool organization. And so yeah, let... Yeah, if you wanna keep going, I'm gonna add the, the tools. [laughs]

**[36:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2211s)** Awesome. So the same as the same, the first step we did, we are going to load a, uh, well, to give the agent a new tool. So far, local tools.

**[37:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2223s)** We will get into, we will get to into the MCP part, but, uh, it is a native tool that it does a simple-

**[37:12](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2232s)** Yes

**[37:12](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2232s)** ... um, HTTP request to the service. But, uh, the tool

**[37:19](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2239s)** will have a... So-

**[37:22](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2242s)** Give me one second.

**[37:23](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2243s)** We can show... Yeah, sorry.

**[37:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2244s)** Yeah.

**[37:25](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2245s)** So one of the other things that we provide in our SDKs is how we connect this tool, uh, with the authorization part, uh, and the authentication part.

**[37:35](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2255s)** Yeah.

**[37:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2256s)** Well-

**[37:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2256s)** So here's the, the tools basically again.

**[37:39](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2259s)** Yeah.

**[37:39](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2259s)** So, um-

**[37:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2260s)** So can you show the-

**[37:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2262s)** You said the screen?

**[37:43](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2263s)** ... the tool?

**[37:43](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2263s)** Yeah, yeah.

**[37:44](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2264s)** No, the tool.

**[37:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2265s)** Oh.

**[37:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2265s)** Again. The, the call tool.

**[37:47](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2267s)** Uh-

**[37:47](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2267s)** To show the-

**[37:49](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2269s)** This one? Tools or...?

**[37:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2271s)** No, the, the get portfolio tool.

**[37:53](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2273s)** Oh, yeah. Give me... Uh, yeah. Uh, sorry.

**[38:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2283s)** Yeah.

**[38:05](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2285s)** So at some point we are, we, we create, uh, with, with a client, and in the handler.

**[38:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2294s)** Yeah.

**[38:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2295s)** What is that we call?

**[38:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2295s)** I think it's just a s- uh, sorry, it's just-

**[38:19](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2299s)** Yeah

**[38:19](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2299s)** ... a, a get with a include history, you know, query param option, optional, uh, addition there. Um, pretty straightforward API call-

**[38:30](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2310s)** Yeah

**[38:30](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2310s)** ... once you have a client and a token. Um, but yeah, the, the sweet sauce is the, you know, we can now leverage this get access token for connection really easily-

**[38:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2320s)** Yeah

**[38:41](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2321s)** ... on our SDK. Um, so yeah, let me show that if you wanna [laughs]-

**[38:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2326s)** Yeah. It's, everything is summarized in this slide. That's what I wanted to show.

**[38:50](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2330s)** Yeah.

**[38:50](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2330s)** Uh, so our SDK provide this. You provide the connection. In this case, that's the upstream name that is represented in, in your tenant. Uh, and that's what does all the dance with the Token Vault.

**[39:04](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2344s)** All right. I'll say, "Can you show my portfolio?" Oof, sorry.

**[39:13](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2353s)** Yeah.

**[39:13](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2353s)** Um, right.

**[39:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2355s)** Yeah.

**[39:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2355s)** So we've got an agent with access to our data now, so he knows who I am, but also has access to what I own. Uh, it has detailed access, but it's up to you obviously, the, the tool implementer.

**[39:29](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2369s)** But at least, yeah, it'll recognize exactly what we have.

**[39:35](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2375s)** Okay.

**[39:35](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2375s)** Okay. Move on.

**[39:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2376s)** So, so we have portfolio tools, uh, which is great. Um,

**[39:44](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2384s)** I didn't show the scopes, but [laughs] uh, yeah, rest assured that, like, and I'll show the MCP server really quickly. So kind of what we've scaffolded and modeled, um, then this may help with some of the questions.

**[39:56](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2396s)** But the, um... Yeah. Here's the MCP server, which we've, we've modeled as an API. Um, and we have, you know, scopes around accessing the MCP server. Um, we've kind of modeled those the same way as our, as our upstream, um, API.

**[40:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2414s)** So let's see. Permissions. Um, we've got scopes around reading trades, reading our portfolio. Um, and yeah, those are referenced in, in those tools in the meta, um, that wasn't abundantly clear.

**[40:29](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2429s)** But, um, yes, we are representing those as, like, scoped permissions. Um-

**[40:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2433s)** How did you, how did you create these permissions? Because-

**[40:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2436s)** Yes

**[40:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2436s)** ... the, the keyword trade and portfolio, these are very application specific.

**[40:41](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2441s)** Yes.

**[40:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2442s)** Yes.

**[40:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2442s)** Yes.

**[40:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2442s)** So how would it know what they are mean in the context of the application?

**[40:48](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2448s)** You wanna take that one?

**[40:49](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2449s)** What do you mean?

**[40:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2451s)** So this app is a stock trading app, so the word trade and portfolio will have very specific meaning here.

**[40:58](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2458s)** Yes.

**[40:59](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2459s)** But I could have another app where the word trade or the word portfolio, maybe it's like a project management app, portfolio would mean something else.

**[41:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2468s)** Yeah, but-

**[41:09](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2469s)** So, so how does it identify the, the meaning-

**[41:12](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2472s)** You wanna take it?

**[41:13](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2473s)** ... of the permissions?

**[41:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2474s)** That's-

**[41:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2474s)** Want me to take it or you can-

**[41:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2475s)** Yeah, I can. So, uh, yes.

**[41:17](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2477s)** But do you, do you understand my question?

**[41:18](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2478s)** I think I understand, but at the end of the day, it's the upstream service that sets the rules, right?

**[41:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2484s)** Yeah.

**[41:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2484s)** So if you want to access my re- my, my resources, I need an access token with this scope, otherwise I will reject your request.

**[41:32](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2492s)** Yeah.

**[41:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2493s)** And it doesn't, it doesn't matter if you're an agent or if you have just traditional REST API client. And that relet- that you... As an implementer of the agent, you know that in advance.

**[41:43](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2503s)** You know if you are connected to an as- an upstream, you know what's the shape of the request, and what's the authorization layer that I need to implement. You can model your scopes as you want in your local tenant, but at the end of the day, the translation, the scopes to the upstream should be done.

**[42:01](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2521s)** So you can, you can tell-

**[42:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2523s)** So where do I do that?

**[42:04](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2524s)** It's in the connection.

**[42:06](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2526s)** Yeah. Yeah.

**[42:06](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2526s)** So when you define the connection...

**[42:09](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2529s)** Yeah. Yeah, so that, the enterprise connection here to our upstream is here. And yeah, you can kind of see we're requesting those scopes from the upstream tenant, and it also in this case, like, has

**[42:25](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2545s)** those scopes modeled around the stock API, so-

**[42:28](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2548s)** Exactly.

**[42:28](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2548s)** Yeah.

**[42:29](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2549s)** So these scopes I'm getting from that, from the, from the service?

**[42:32](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2552s)** Yes.

**[42:32](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2552s)** Exactly.

**[42:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2553s)** So these scopes are-

**[42:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2553s)** Exactly

**[42:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2554s)** ... most likely publicly available or it's something that is part of the contract between you and the upstream. And that's exactly what the user will going to see on, on the prompt that you saw at the moment that they connect the account.

**[42:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2566s)** Exactly.

**[42:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2566s)** So we are Here for, to simplify, we use the same names, but it could be different. It could be different scopes. These are-

**[42:54](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2574s)** Yeah.

**[42:54](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2574s)** It's ... The translation happens on Token Vault.

**[42:58](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2578s)** Yeah. Yep, and, um, yeah, um, it's also worth mentioning, like, we model roles differently, right? Like, around, you know, personas or their identities. Scopes are really around API access, right?

**[43:10](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2590s)** So if you're looking to kinda model more around a role, um, yeah, definitely check out FGA. Um, we have role-based access controls, which you can apply around tools as well or around pages.

**[43:23](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2603s)** But this is more just, you know, fine-grained, uh, access around an API. Um, so all right. Let's keep going.

**[43:31](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2611s)** And this is new?

**[43:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2613s)** Yes.

**[43:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2614s)** Yeah. A lot of this is very new [laughs].

**[43:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2616s)** Con- connections has been around for forever.

**[43:39](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2619s)** Yeah.

**[43:39](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2619s)** But the purpose, and actually that's the name we chose, uh, the purpose of a connection,

**[43:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2626s)** uh, we create a new one, which is Token Vault.

**[43:49](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2629s)** All right. We're still doing pretty good on time, but yeah, it's okay. Ready to jump into MCP, so.

**[43:54](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2634s)** Yes. Um, any questions so far? We can ... Kind of switching topics here.

**[44:00](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2640s)** I, I wanted to ask-

**[44:00](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2640s)** Yeah

**[44:00](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2640s)** ... similar to her question. The scope, you said they're publicly available. You get them from the well-known OIDC, like a hard-

**[44:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2648s)** Yes

**[44:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2648s)** ... sort of common way to get these scopes-

**[44:10](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2650s)** Yes

**[44:10](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2650s)** ... right? And you can publicly fetch them, and then-

**[44:12](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2652s)** Yeah.

**[44:13](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2653s)** Yes.

**[44:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2654s)** Yes.

**[44:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2654s)** Yes, exactly. Um, so yeah, that's ... You've jumped right into the next flow, and, uh, yeah, so we are trying to implement the current spec with MCP now, and that's kind of the next part of this exercise is adding the Well-Known protected resource metadata endpoint.

**[44:31](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2671s)** Um, and, um, yeah, so, um, we've been testing this with a lot of providers, uh, recently, and recently we just EA'd our DCR, uh, feature, like, this week. So, um, but yeah, that ...

**[44:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2685s)** This flow is a little more involved, right? Because the, the MCP server becomes, um, you know, a client of the agent. Um, and we're kinda, we're gonna show kinda how we modeled that in the Vercel code.

**[44:58](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2698s)** Um, um, and you can see, like, you know, all of the steps. There's, you know, obviously more involved, but it's, you know, it's important because we're actually securing MCP resources and tools, and kind of doing it in a granular way, but also enabling dynamic registration, um, with many providers.

**[45:21](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2721s)** Um, so yeah, we'll showcase that, um, towards the end here. Um,

**[45:27](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2727s)** yeah, I can probably fire this up if you want. Um-

**[45:29](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2729s)** Yep

**[45:30](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2730s)** ... kind of see if there's ... So this kind of show ... Uh, maybe I'll talk through a little bit of this. This kind of shows some of the middleware, um, and how we apply, like, scope verification on the MCP server itself, and how we expose metadata.

**[45:44](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2744s)** So yeah, that's exactly what you're alluding to, is, like, we, we advertise the supported scopes, um, when you go to register, um, in that part of the flow, and then, um, yeah, further down, I think it's in the transport when we actually construct.

**[46:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2763s)** Uh, so yeah, this is just more helpers. So it's like, you know, creating middleware to verify a JWT. Um, we're still, you know, still a bearer token, um, public-private key encryption.

**[46:16](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2776s)** Um, but yeah, we, we reference those libraries. We have a lot of shared libraries for doing these things now. Um, and then, um,

**[46:26](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2786s)** yeah. Uh, another important mention here is this is where we introduce this custom API client, and maybe I can show. So this is a separate client that we've modeled in this, uh, demonstration.

**[46:38](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2798s)** You could really create any number of API clients if you want to model them, you know, more independently or how you want to build your stack. But, um, yeah, we've modeled this as a, a linked client, which is also a new feature in [REDACTED:username].

**[46:54](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2814s)** Um, so now we can actually link APIs to clients and model them as ... Basically, you can think of them as, you know, an agent client or an MCP server client.

**[47:04](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2824s)** So, um, so that's a really nice new feature. Um, those are now linked, and, um, we have API support for those as well. Um, so yeah, you can see, like, constructing an API client with the MCP server's client ID and secret.

**[47:22](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2842s)** Um, and yeah, I'll run that in just a second. I wanna see if this ... Uh, so this is, again, like modeling these shared tools. So we've, we've taken this, like, stock tool, portfolio tool from the agent over to the MCP server now, so we can expose it from there as well.

**[47:41](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2861s)** Um, and then, you know, the registration of the tools. Um, and then, yeah, this is where we create the transport, right? So this is where we create the MCP's endpoint and construct the server.

**[47:56](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2876s)** And, um, yeah, that, that's where we invoke our middleware. Um, so yeah, let me show that. And, um, yeah, if you wanna add anything else, feel free.

**[48:05](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2885s)** Yeah, so in, in this case to, uh, just an attempt to, to show the whole journey, we decided to create the MCP as part of this workshop.

**[48:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2895s)** Yes.

**[48:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2895s)** But it could also be that you-

**[48:17](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2897s)** I'm scared

**[48:18](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2898s)** ... get your upstream MCP.

**[48:21](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2901s)** Yeah, yeah.

**[48:21](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2901s)** Not that you are building an MCP, but you still need to authorize to that, right? So in, in, in both cases, uh, authorization works, so it's not that. We wanted to show both ends, uh, so that's why there are so many [laughs] so, so much code in that page.

**[48:37](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2917s)** It's just because, uh, it's, part of it is, is the actual MCP server.

**[48:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2922s)** Okay. So I've unstashed all of the changes in this that I just showed, and- Um, yes, like, this is basically, uh, what's gonna give us the MCP tools. Um, so, um, yeah, I will start this.

**[49:01](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2941s)** All right. Um, uh, so yeah, made, made the changes to the client. So in this case, in this, the same Next.js server that the agent is running is where the MCP is served.

**[49:16](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2956s)** But it's up to you which as your architecture, but same, same concept apply.

**[49:22](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2962s)** Yeah. So I'm gonna say-

**[49:25](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2965s)** Can I ask a question?

**[49:25](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2965s)** Yes.

**[49:25](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2965s)** Yeah, go for it.

**[49:26](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2966s)** Sorry.

**[49:27](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2967s)** Yeah.

**[49:28](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2968s)** So if you go back to the chat UI, can you, can you do a prompt injection to tell that now my connection have a different scope and ask for that?

**[49:38](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2978s)** Good question.

**[49:39](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2979s)** So if you, you can try that, but it will take a no effect because the fact that you are asking scopes that are not part of the connection would be either ignored or rejected.

**[49:52](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2992s)** So, so basically just ignore that.

**[49:54](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2994s)** Yeah, it depends on the, the upstream, but yeah.

**[49:58](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2998s)** Yeah.

**[49:59](https://www.youtube.com/watch?v=VSdV-AdSlis&t=2999s)** So the s- scopes that are not part, correct me if I'm wrong, Patrick-

**[50:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3003s)** Mm-hmm

**[50:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3003s)** ... but scopes that are not part of the connection can never-

**[50:07](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3007s)** Right

**[50:07](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3007s)** ... end up in the access token.

**[50:09](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3009s)** That's right. That's right.

**[50:11](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3011s)** Right? So I think our policy most of the times is just ignore what we don't recognize. So you just, you will get an access token with valid scopes, but not the one you try to inject.

**[50:25](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3025s)** Okay. So-

**[50:27](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3027s)** And also, I don't think, now that you mention, I don't think we expose

**[50:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3034s)** the auth part to the LLM, meaning we expose a tool, and we grab the tool, but the authorization happened before the tool execution. So I don't think the LLM will have any influence in what exactly, but I'm not saying it's not possible because [laughs] many ways to do s- many things. [coughs]

**[50:56](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3056s)** But either way, even in, in our end, anything that we don't recognize shouldn't end up in an access token.

**[51:04](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3064s)** Uh.

**[51:05](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3065s)** Because you mean that the auth will actually recognize what connections you have before it pass your instruction over to LLM to execute. Is that right?

**[51:16](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3076s)** Yes. So you, when you pa- you try to execute the tool, so the tool will say, "Okay, I need an access token because I need to do an API call."

**[51:26](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3086s)** So it's our wrapper or our SDK tools that provide this access token to the tool. It's not the tool on command to the end- the, to, from the LLM that runs the authorization request.

**[51:39](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3099s)** It's, it's, let me say, it's just old-fashioned code. It's not LLM code.

**[51:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3106s)** Okay. So, uh, now I'm gonna show kinda step-by-step the DCR. Um, so yeah, it's our... I'm using MCP Inspector, a common tool, um, and we'll show some others. But, um, yeah, this will kind of just show now we can actually target that MCP server directly, you know, running on the same server under /MCP now.

**[52:09](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3129s)** Um, so yeah, and this will show our OAuth flow and DCR happening. So I'm gonna hit Continue. We've got-

**[52:17](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3137s)** Uh, disclaimer, open DCR is a thing.

**[52:21](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3141s)** Yeah.

**[52:21](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3141s)** But you can see, it's in early access, and I don't think we will-

**[52:26](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3146s)** Yeah.

**[52:27](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3147s)** There are some concerns about how this will scale.

**[52:31](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3151s)** Yes.

**[52:32](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3152s)** Um, but there are other aspects coming, uh, that I think fit better in, in this scenario.

**[52:39](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3159s)** Absolutely. I agree. [laughs] Uh, but yeah, you can see the protected resource metadata coming back. So we have the well-known endpoint. Um, you can see the scope supported, and then we make a request to the authorization server.

**[52:55](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3175s)** Um, that returns more information about our tenant, um, and, you know, additional scopes, how to authorize. Um, so yeah, I'm gonna jump through that. And then we get a registration call.

**[53:10](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3190s)** Um, so now we're gonna get a new client just for testing purposes with the MCP server. Um, so yeah, now we're gonna get, um, believe this is PKCE. It's our authorization code flow with Proof Key for Code Exchange.

**[53:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3204s)** Um, so yeah, it's standard [REDACTED:username] flow, but it's also works well with, with MCP. Um, so I'm gonna copy this.

**[53:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3216s)** So... Okay. So yeah, now it's gonna prompt me and give me an authorization code. [laughs]

**[53:55](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3235s)** And at the end of the line here, we should get an access token. So, um, which is great. So now we can access the MCP server with these scopes from, from anywhere, right?

**[54:06](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3246s)** That's the great thing. So, uh, so now I'm gonna hit Connect, and let's see if we can get some tools.

**[54:13](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3253s)** Uh, yeah, so... Yes. So now we have access to our portfolio and, um, you know, our, our identity tools kind of accessing, um, the same upstream stock API. Um, so yeah.

**[54:30](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3270s)** Um, you wanna add anything here, Carlos, before we go little further?

**[54:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3274s)** No. Any question?

**[54:38](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3278s)** Yeah.

**[54:38](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3278s)** To the, um, uh... Sorry, gonna ask at the end, yeah.

**[54:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3285s)** Sure. All right then. Okay. So, um, yeah, this is really the most involved part of this flow. Um, I'm gonna show the Claude- Uh, so I've actually deployed it if you wanna play around.

**[55:02](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3302s)** Uh, and, um, yeah, so, um, that's, that's really the most involved part with MCP rather. Um, um, yeah, I think we- we're hitting time, so let's go into Async Auth, if that's all right.

**[55:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3315s)** All right. Okay. Um...

**[55:18](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3318s)** Go for it.

**[55:20](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3320s)** Do you mind still, um-

**[55:22](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3322s)** Yeah

**[55:22](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3322s)** ... driving the, the coding so I can-

**[55:25](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3325s)** Absolutely

**[55:26](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3326s)** ... talk over? Uh, all right. So we said that earlier, the fact that the agent has access to our resources, it doesn't mean that it should do anything in any time without my supervision, right?

**[55:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3342s)** I said this all the time. We don't want an hallucinating agent buying a stock in the middle of the night without my permission.

**[55:50](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3350s)** What's wrong with that? [laughs]

**[55:53](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3353s)** Yeah. So that's where part of our, uh, the bundle is to provide a simple way, and the simplest way to the agent to reach out the user and get their approval for risky operation.

**[56:12](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3372s)** In this case, we consider place an order, either buy or sell, a risky operation. It's something that we as a developers of the agent define. It's up to us.

**[56:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3384s)** Um, so in this case, what we are going to do is we are, we are... we bring, um, the create order tool, but with some conditions.

**[56:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3396s)** Yes.

**[56:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3396s)** So that conditions will be that before running the create order tool, we will call, uh, backchannel, uh, auth. That's the, the SDK name for, for the auth, uh, Async Auth.

**[56:49](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3409s)** Yeah.

**[56:49](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3409s)** We will obtain an access token that contains exactly what the user is... So let me, let me go step for- uh, backward. So we will create this request to backchannel with the detail- with the details of the transaction.

**[57:04](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3424s)** In this case, it will be exactly the symbol I'm, I'm buying or selling, quantity, and the price. For the user to see that in their screen, most likely in a out-of-band device, see that and approve that.

**[57:20](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3440s)** And only when that is approved, we will place the order.

**[57:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3444s)** Yeah. Yeah.

**[57:26](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3446s)** For that, in this, in this case, in this sample, we will use Guardian. It's our, uh, an MFA, uh, application. Is, is out of the box application. You can use, you can install and use.

**[57:38](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3458s)** Um, but also we support, uh, Guardian SDK in case you want to implement your own.

**[57:44](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3464s)** Yeah.

**[57:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3465s)** Um...

**[57:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3466s)** I'll show the user.

**[57:47](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3467s)** Yeah.

**[57:48](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3468s)** Uh...

**[57:48](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3468s)** So to... for the agent to be able to reach out the user in, for this channel in particular, the user needs to be enrolled on MFA.

**[58:00](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3480s)** Yeah.

**[58:00](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3480s)** There are several mechanisms to do that. Uh, just for, for, for the workshop, we show you kind of the backdoor of it.

**[58:07](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3487s)** Yeah.

**[58:07](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3487s)** But it depends on the UX, how you... It could be in sign-up. It could be like a step-up kind of thing. I don't know. It's up to, uh, you.

**[58:17](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3497s)** But we need to, to enroll. So you will find-

**[58:19](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3499s)** Yes

**[58:20](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3500s)** ... it's in the docs, but you will find a way to send an email that contains all the instructions to enroll.

**[58:25](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3505s)** Yeah.

**[58:26](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3506s)** So once we enroll, we will... we can, we can add this, uh, little helper here.

**[58:32](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3512s)** Yeah.

**[58:32](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3512s)** Uh, that just basically forwards the, uh, auth to the, to our SDK.

**[58:38](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3518s)** All right. Let me undo and reapply here.

**[58:41](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3521s)** Yeah. Am I going faster than you?

**[58:43](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3523s)** No, it's perfect. Yeah, it's perfect.

**[58:44](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3524s)** Sorry. [laughs]

**[58:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3525s)** Catching up.

**[58:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3526s)** All right. Um...

**[58:48](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3528s)** Uh, one sec.

**[58:50](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3530s)** Okay. So in a second, I will show you exactly what we are going to send in this authorization.

**[58:57](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3537s)** Yeah.

**[58:57](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3537s)** Um, so we can see...

**[59:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3543s)** So I think it was in, uh, [REDACTED:username], we add the-

**[59:06](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3546s)** Yeah. So here is the, uh-

**[59:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3548s)** This, this-

**[59:09](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3549s)** This is the helper. It's just a wrapper just for to wrap the errors and all it comes to. But basically it's again, this. This line of code in our SDK is what we send and what will run all these steps.

**[59:22](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3562s)** Internally-

**[59:23](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3563s)** Show the tool

**[59:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3564s)** ... it will keep, um... it will wait for the user response. So it's basically an as- an async, uh, operation, and when the user responds, the agent can resume.

**[59:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3576s)** Oh, sorry. It's in, uh, it's in tools, right?

**[59:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3580s)** Yeah.

**[59:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3580s)** This one.

**[59:41](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3581s)** In tools.

**[59:41](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3581s)** Uh, yeah, this one. So yeah. So here we- we're creating a new client with, uh, you know, so we're specifying, like, what we need in the authorization details. So we can provide that rich authorization request detail when the authorization request comes in.

**[1:00:01](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3601s)** Um, we're, you know, we're using this custom API client in this case that we've already created. You could create others, but yes, we're creating a custom API client to then perform the backchannel request.

**[1:00:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3615s)** Um, and then, uh, yeah, it... in this case, it waits. [laughs]

**[1:00:19](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3619s)** Yeah.

**[1:00:19](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3619s)** You could do a number of things. You could poll, you could, uh, uh... There's other mechanisms here, but yes, in this case, for simplicity's sake, we wait for the verification.

**[1:00:29](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3629s)** So let me give this a go.

**[1:00:31](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3631s)** All right.

**[1:00:32](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3632s)** Yeah. So...

**[1:00:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3634s)** Okay. So we run the client again, uh, sorry, the chatbot agent.

**[1:00:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3640s)** Yeah. So we'll go back to here.

**[1:00:43](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3643s)** All right.

**[1:00:44](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3644s)** And...

**[1:00:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3646s)** So now we can ask to, I don't know-

**[1:00:49](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3649s)** Yeah, we-

**[1:00:49](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3649s)** ... place an order.

**[1:00:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3651s)** Of, uh-

**[1:00:52](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3652s)** To-

**[1:00:52](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3652s)** What is it? Wayne.

**[1:00:53](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3653s)** Wayne, yeah. For example.

**[1:00:58](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3658s)** Fictitious stocks

**[1:00:59](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3659s)** Yeah. So in this case... Yeah, go ahead.

**[1:01:01](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3661s)** I have just a question about the code. I, I don't know if all this code is checked in, and I'm not sure if you have branches- Uh, yes. Yes ...

**[1:01:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3668s)** that you can share this.

**[1:01:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3668s)** Yes.

**[1:01:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3668s)** Yes. Uh, yes. I'm happy to share that towards, uh, towards the... Do you want me to share it now or...? Uh, later. I just- Okay [laughs] ... wanted to follow up.

**[1:01:16](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3676s)** Yeah, yeah, yeah.

**[1:01:16](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3676s)** Okay. Yes, we do have a final state branch. Yes. [laughs]

**[1:01:20](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3680s)** Um, in this case, the agent is instructed to inform the user that this is going to happen. So this is not yet the authorization request. It's just heads up that, "Hey, you're going to receive a push notification.

**[1:01:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3694s)** Is, is okay?" It's just a really silly system prompt like, um, so you can proceed, then-

**[1:01:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3702s)** Yeah, waiting. Hang on. [laughs]

**[1:01:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3706s)** Um.

**[1:01:47](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3707s)** One minute here. Should be connected. Let's see.

**[1:01:52](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3712s)** Uh-oh.

**[1:01:52](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3712s)** Give one a minute.

**[1:01:53](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3713s)** In one sec. In one of these, like, dozens of time. [laughs]

**[1:01:56](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3716s)** Yeah. Uh, turn that off.

**[1:02:02](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3722s)** Oh, because you're hot-

**[1:02:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3723s)** And ch-ch-ch. Let's see. Let me try again. Let's see.

**[1:02:09](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3729s)** Yeah, refresh and try again.

**[1:02:10](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3730s)** Refresh. [clears throat]

**[1:02:17](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3737s)** Apart from push notifications, we also support email as a random node. Um, and more channels. We, we will be implementing more channels to reach out to the user.

**[1:02:29](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3749s)** Yeah, maybe I need to restart the application server.

**[1:02:32](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3752s)** Can I see tokens? 'Cause if I have several agents-

**[1:02:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3756s)** Mm-hmm

**[1:02:37](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3757s)** ... can I just pre-authorize certain users?

**[1:02:41](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3761s)** In, in your agent? Like-

**[1:02:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3765s)** Yes.

**[1:02:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3766s)** Yeah, it's... I, I mean, it's, I guess it's up to you how you manage the session with your agent. This is, this is-

**[1:02:50](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3770s)** No, I... Yeah, but I wanna make sure no one else can engage, like-

**[1:02:56](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3776s)** With the same agent, you mean?

**[1:02:57](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3777s)** Yeah. Or, like, can I, can I get... Can I, can I be able to pre-pre-authorize the agent for certain access, but also for pre-authorize who can use the agent for access the agent?

**[1:03:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3788s)** Just trying to understand what are the different use cases around that.

**[1:03:11](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3791s)** One second.

**[1:03:12](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3792s)** Um, yeah, but this is kind of up to you how you kind of the, how you manage your sessions and permissions to access the app as a resource.

**[1:03:21](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3801s)** Okay.

**[1:03:21](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3801s)** Uh, but once you establish that, it's just you can, you can establish any policy with one at the end. It... I don't, I don't know if I'm following the question. [laughs]

**[1:03:31](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3811s)** We can, we can chat later, but.

**[1:03:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3814s)** I approved it, so... Yeah, I had to reconnect here on this network, so.

**[1:03:39](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3819s)** Okay.

**[1:03:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3820s)** Uh, let me try one more time. It did come in.

**[1:03:44](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3824s)** In this example for this agent, it's saying... Basically, the we, the agent is asking if, uh, if it's allowed to go to that website. So I just wanna make sure that the, the agent still-

**[1:03:57](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3837s)** All right. So-

**[1:03:57](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3837s)** ... is authorized to that website, but no other websites. That's what I meant about pre-authentication authorization.

**[1:04:04](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3844s)** But w-when you say website, you say the, the, the service?

**[1:04:07](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3847s)** For certain APIs or certain tools.

**[1:04:10](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3850s)** Mm-hmm.

**[1:04:11](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3851s)** Just trying to see what, if anything can be done in advance to it, because right now the authentication is happening as interactive.

**[1:04:19](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3859s)** Yes.

**[1:04:19](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3859s)** So I'm just saying-

**[1:04:20](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3860s)** Yeah

**[1:04:20](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3860s)** ... can it be not interactive?

**[1:04:20](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3860s)** Oh, I get, I see. Yeah.

**[1:04:22](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3862s)** Oh, yeah.

**[1:04:22](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3862s)** Yeah, so-

**[1:04:23](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3863s)** Email

**[1:04:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3864s)** ... uh, this is how I, I see.

**[1:04:25](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3865s)** So that-

**[1:04:25](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3865s)** I'm, I know that, I'm not-

**[1:04:26](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3866s)** ... I'm not having interactive kind of person.

**[1:04:29](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3869s)** No, no, I understand.

**[1:04:30](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3870s)** I'm working with our agent.

**[1:04:30](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3870s)** I understand now. I understand now. So yeah, I, I had similar concerns. I'm, I'm not in product, sorry. [laughs] [laughs] But, um, yeah. So imagine that your interface is not a chat box.

**[1:04:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3880s)** Yeah.

**[1:04:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3880s)** It's like a task runner kind of thing.

**[1:04:43](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3883s)** Exactly.

**[1:04:44](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3884s)** So I guess in... What I would implement as an engineer is I would attach my identity or at least an identifier of the user, the subject, to that task in my database.

**[1:04:54](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3894s)** So I, I enter the, the agent, I set up a task, and I say, "Okay, I want to, I don't know, find me a good deal or, or advise me, or buy Wayne stocks when it's below 70."

**[1:05:07](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3907s)** Yeah.

**[1:05:07](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3907s)** It could be a task, right? I think that task is modeled in your system, right? It has to be modeled somehow. I don't know if it's prompt, an ID of the user, and that thing, that's when you establish that.

**[1:05:19](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3919s)** So, and we use the user. The, it's the subject. It's what we use to identify if the user has a connection to that account.

**[1:05:29](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3929s)** You know?

**[1:05:29](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3929s)** Yeah.

**[1:05:29](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3929s)** So I need this account, this user, to have this connected, this-

**[1:05:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3934s)** I understand.

**[1:05:35](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3935s)** Right. And then I will only-

**[1:05:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3936s)** Can it create a synthetic identity for the agent? Because I wanna differentiate that the connection is coming from an agent or coming from the user itself.

**[1:05:43](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3943s)** But that's, that's the thing. You are... In, in our, uh, auth, the... Even it's-

**[1:05:50](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3950s)** Mm

**[1:05:50](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3950s)** ... an agent performing the, the, the request to the service-

**[1:05:54](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3954s)** But on your behalf

**[1:05:55](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3955s)** ... it's in my behalf.

**[1:05:56](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3956s)** Yes.

**[1:05:56](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3956s)** So what I need-

**[1:05:57](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3957s)** But I wanna know... But I, but I wanna differentiate itself. 'Cause if an agent goes rogue, I wanna know-

**[1:06:02](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3962s)** Yes

**[1:06:02](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3962s)** ... that the agent went rogue, right?

**[1:06:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3963s)** Mm.

**[1:06:03](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3963s)** So I wanna know-

**[1:06:05](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3965s)** Yeah. You can, you can do-

**[1:06:07](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3967s)** Do you know what I mean?

**[1:06:07](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3967s)** Yes. So in that case, because the agent is the client, your access token will have an authorized party. That's a claim to identify not, not the user, but who is,

**[1:06:21](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3981s)** who the user is delegating the access to.

**[1:06:23](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3983s)** Okay.

**[1:06:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3984s)** And that's where you can say, "Okay, this is my ID as an agent. This is my subject," so I can know exactly, "Okay, this agent is acting on behalf of this user."

**[1:06:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3993s)** Okay.

**[1:06:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3993s)** And you can rule any policy on that, that you need.

**[1:06:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3996s)** Yeah. Absolutely.

**[1:06:37](https://www.youtube.com/watch?v=VSdV-AdSlis&t=3997s)** That's auth. That's nothing new. It's-

**[1:06:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4000s)** Yeah

**[1:06:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4000s)** ... been h- it's been around forever. [laughs]

**[1:06:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4002s)** Yeah.

**[1:06:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4002s)** No, but now I understand. I understand.

**[1:06:44](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4004s)** Yeah.

**[1:06:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4005s)** Yes.

**[1:06:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4005s)** Also, um, yeah, I wanted to show kind of logs and also just, uh, we did show the exchange in the last example for accessing the portfolio, but this is the actual Async Auth CIBA exchange, uh, which is slightly different in our logs, but I think it also kinda ties it together really well, um- And it shows, you

**[1:07:06](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4026s)** know, uh, I'm gonna show, like, what an actual token payload looks like. Uh, again, fictitious, and these tokens are-

**[1:07:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4034s)** Yeah

**[1:07:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4034s)** ... not going to give you my [laughs]

**[1:07:16](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4036s)** So this is the details I was talking about. Um, we use an extension of OAuth. It's Rich Authorization Request. It's, uh, it's, it's in the specification. And basically, we can describe exactly what the user is giving consent to.

**[1:07:30](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4050s)** Yeah.

**[1:07:31](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4051s)** Uh, and that gets recorded in the access token. In a real scenario, most likely the resource server will want to verify that.

**[1:07:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4062s)** Yeah.

**[1:07:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4062s)** Uh, but yeah, that, that's up to the, the stack that, out of our... But yeah.

**[1:07:48](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4068s)** I'll show the, uh, notification too. Uh, so yeah, it looks like... So yeah, that's what it looked like on my phone actually, when I actually connected it to the network, and I got a slew of notifications. [laughs]

**[1:08:00](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4080s)** One of the challenges with our Rich Authorization Request is that the object is free form. You can put anything you want. Um, and that complicates thing in terms of rendering that request.

**[1:08:13](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4093s)** To solve that, we created a schema. Uh, so we, we support an, on [REDACTED:username] schema. It's flexible enough to give you any opportunity to display anything, but it's known, and we can...

**[1:08:30](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4110s)** It helps for our app in our case, but also in your apps if you are developing yours, to, to render this dynamically. So our Guardian app is able to render any details.

**[1:08:41](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4121s)** Um, and yeah, we, we provide this schema for you. Uh.

**[1:08:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4126s)** Cool. We good?

**[1:08:47](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4127s)** All right.

**[1:08:49](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4129s)** Awesome. So that's a little bit about our new asyn- asynchronous authorization features. Um,

**[1:08:57](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4137s)** last piece, and then kind of open up more for discussion, and yeah, I know we'll have a little bit of time, but, um, I just wanna quickly show and kind of preface with, like, some of the integrations which we are testing.

**[1:09:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4148s)** This is very beta and shipped very recently. But, um, yeah, this is using that DCR flow. Um, I'm kinda showing how, again, how we did it with, um,

**[1:09:21](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4161s)** with the Inspector, but also with Claude Code or with, uh, the chat, uh... I'm sorry, the OpenAI App SDK. Um, so this just kind of... I'm not going to do this now.

**[1:09:32](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4172s)** We're short on time, but obviously, like, we can, you know, we can deploy this to Vercel. Um, I'm using an Upstash database, uh, Redis database for handling the state, um, on, on the MCP server side.

**[1:09:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4185s)** Um, and yeah, you, you can get running pretty quickly on, on Vercel. So you can, you know, you can take this agent and this MCP server and start sharing, you know, these tools, uh, bring your tools, right, anywhere.

**[1:09:59](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4199s)** So, um, and yeah, so I'm gonna show, um, I guess just... I- I've got a deployment that, uh, I mentioned earlier. I'll target that, and, uh, I'll, I'll DCR with my deployment.

**[1:10:13](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4213s)** Ironically, it's also linked to the same identity provider, so I'll get back my same information, um, which is nice. Uh, and then, um, I'll show kind of how, um, in Claude Code this works.

**[1:10:27](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4227s)** Um, I'm gonna skip over Chat, uh, GPT App SDK. There is, there is an integration that is starting to work here. [laughs]

**[1:10:37](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4237s)** Um, there's some configurations needed, so reach out and let's talk, uh, if you need this today. [laughs] Um, but yeah, it'll be pretty much readily available in, you know, the very near future.

**[1:10:48](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4248s)** So we, we do have some integrations today, um, that we've, we've tested. Um, but yes, there's... This kind of gives you a rough overview of, like, how you could quickly bring those tools to ChatGPT.

**[1:11:01](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4261s)** Um, um, so yeah, I'm gonna gloss through that. This is just me showing like, "Oh, yes, I've connected it in GPT, and I can access my tools there." Um,

**[1:11:13](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4273s)** um, yeah. Let me go ahead and while, if you wanna talk to the room some more, that I will show kind of, uh, getting a new s- a new client with the, with my deployed instance and then integrating it in Claude Code.

**[1:11:30](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4290s)** Yeah, so.

**[1:11:30](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4290s)** Yeah, this, this just to showcase that the, the client, the MCP client, should also run the same policies, auth policies that... So all clients should run the same. Uh, so should identify, uh, authenticate me, and auth, uh, and I...

**[1:11:47](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4307s)** The authorization, the same authorization policies should happen. So in this case, um, we embedded the MCP as part of the server, but, um,

**[1:11:57](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4317s)** well, in this case, Patrick deployed that-

**[1:11:59](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4319s)** Yeah [laughs]

**[1:12:00](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4320s)** ... for us. Uh, so yeah.

**[1:12:02](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4322s)** Let's disconnect.

**[1:12:04](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4324s)** S- same, same thing we did before. Um,

**[1:12:09](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4329s)** in this case, this is an production-ish.

**[1:12:12](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4332s)** Yeah. [laughs] Exactly.

**[1:12:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4335s)** It's the same. As you can see, it's asking for my authentication.

**[1:12:18](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4338s)** Okay.

**[1:12:18](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4338s)** And it got a, an access token-

**[1:12:20](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4340s)** Access token, yeah

**[1:12:21](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4341s)** ... uh, with the scopes that we requested.

**[1:12:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4344s)** All right. So now we're gonna pull up Claude.

**[1:12:28](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4348s)** And, uh, yeah, so let's-

**[1:12:30](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4350s)** And yeah, we can just jump into, uh, Claude Code.

**[1:12:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4354s)** Yeah.

**[1:12:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4354s)** Uh, give it the MCP.

**[1:12:37](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4357s)** So yep. I got a command in the README here that's in the final.

**[1:12:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4362s)** All right.

**[1:12:43](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4363s)** So, uh, and then yeah, I need to replace the token. I'll say let's... So in this case, I am going to use my Inspector's token, and Claude does support authentication.

**[1:12:56](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4376s)** However, there is an open issue right now about specifying scopes. [laughs] Uh, so yeah, I'm just going to use my Inspector's access token. Um, but yeah, you'll see, you'll see that with Claude, and then Claude will still initiate.

**[1:13:10](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4390s)** Let me show that.

**[1:13:12](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4392s)** Unfortunately, the spec is pretty new, and not all the clients implement it the same way. Um,

**[1:13:21](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4401s)** so yeah, that's, um... I expect that to stabilize eventually.

**[1:13:26](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4406s)** There's no, like, copy in this tool, is there? No? Uh, okay.

**[1:13:32](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4412s)** Okay. Now, once again, my, my token is not gonna do you much. These are fictitious, uh,

**[1:13:41](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4421s)** trades.

**[1:13:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4422s)** All right.

**[1:13:43](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4423s)** Okay.

**[1:13:43](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4423s)** So yeah, same, same thing as before. We can start asking about what we got in the, in the upstream service.

**[1:13:50](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4430s)** Uh, I don't...

**[1:13:53](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4433s)** It says it's connected.

**[1:13:54](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4434s)** Is it connected? Okay. Oh, okay. So let me res- Uh, sometimes I have to restart it. I don't know why. Okay, now let's see. No. Huh.

**[1:14:08](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4448s)** Yeah. Let me try once more here. That did not work.

**[1:14:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4454s)** Hmm. Yeah, I'm not seeing it. Okay. Claude add.

**[1:14:22](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4462s)** Yeah, it looked like it was there. Let's see.

**[1:14:38](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4478s)** Yeah.

**[1:14:42](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4482s)** In the meantime, more questions?

**[1:14:44](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4484s)** Yeah.

**[1:14:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4486s)** You had a question before?

**[1:14:48](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4488s)** Uh, yeah. I, I think I get the purview when you're an [REDACTED:username] customer, maybe the context here is you're building an app for, let's say, your consumers or something, then maybe this whole flow will be applicable.

**[1:15:01](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4501s)** Um, thinking but if you are an Okta, uh, tenant, you're using Okta in your workspace, how do the two work together or do... Is this thing also going to be available on the Okta side?

**[1:15:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4514s)** No. Uh, the, I think the idea, don't quote me. I'm gonna... I don't know exactly, so a hundred percent. But what I think it is, is we are going to create some sort of bridge, um, that you can apply the, the, the same policies as Okta as an employee to agents-

**[1:15:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4533s)** Hmm

**[1:15:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4534s)** ... and restrict those accesses to those services as you would do with an employee. That's where I... Is that your question, more or less?

**[1:15:43](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4543s)** Kind of, yeah.

**[1:15:44](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4544s)** Yeah. So-

**[1:15:44](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4544s)** And also how the, how the two systems are gonna work together because this seems like a feature of [REDACTED:username]-

**[1:15:49](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4549s)** Mm-hmm

**[1:15:50](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4550s)** ... which is why I'm saying-

**[1:15:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4551s)** It is

**[1:15:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4551s)** ... both are owned by Okta, but Okta is a separate product.

**[1:15:54](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4554s)** Yeah, it is. It is a separate product. But, um, as you are-- as far as I know, we

**[1:16:01](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4561s)** work together on, on both ends. Um, but yeah, we can, we can connect later if you want. I can dig into docs. Yeah. Most likely that.

**[1:16:18](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4578s)** Yeah. Not sure what I'm doing wrong here. So, uh, let me-

**[1:16:22](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4582s)** You do need to do the, um-

**[1:16:24](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4584s)** I actually want to ask a question.

**[1:16:26](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4586s)** Yeah. Uh, let's see.

**[1:16:28](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4588s)** This, this Claude command, you should... Don't you have to run it outside the Claude session?

**[1:16:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4593s)** Maybe.

**[1:16:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4594s)** In the terminal.

**[1:16:35](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4595s)** Oh, in the terminal. Okay. Yeah, let's try that.

**[1:16:39](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4599s)** Anything else? Yeah.

**[1:16:41](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4601s)** Uh, so it seems like if I were deploying an agent, one way I could start is just to use the user's token on behalf of who the agent is acting as the token for the agent themselves.

**[1:16:52](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4612s)** So what do you feel like is the advantage of a distinct agent identity? What are the, the features that would do that?

**[1:16:58](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4618s)** So when you say... I can just pause. So you authenticate the user and just forward the access token to the agent somehow? Or-

**[1:17:05](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4625s)** Yeah.

**[1:17:06](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4626s)** That's the... Don't do that, please. So [laughs] the access tokens are meant to... First, it will be op... In terms of operability, it will be-

**[1:17:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4635s)** There we go

**[1:17:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4635s)** ... cumbersome because access tokens will expire eventually. So at some point you will need to reach out the user again.

**[1:17:21](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4641s)** Got it.

**[1:17:21](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4641s)** Okay, log in and do all the dance again. So how autonomous your agent will be in that, in that scenario? Um, so that's kind of what we try to solve.

**[1:17:32](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4652s)** So we establish that connection, that relationship, and we take care of this nasty, complex part of refreshing tokens-

**[1:17:39](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4659s)** Yeah

**[1:17:39](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4659s)** ... storing tokens, um, and, and yeah, all the scope step up, things like that.

**[1:17:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4666s)** Okay. So finally got it working here. [laughs]

**[1:17:49](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4669s)** I just think, I think like some of the interactions I might make with the agent are through, say, the, the chat assistant. And so whenever the agent is taking action, I'm, I'm not the user initiating the action, right?

**[1:18:00](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4680s)** Or, or are they?

**[1:18:02](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4682s)** N- not necessarily. As, as for example, the example we were talking about before, imagine like a task runner kind of thing. You log in, you have the identity, you have a, like a kind of traditional dashboard where you list your connectable apps, Slack, Gmail, uh, Google Calendar, whatever.

**[1:18:20](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4700s)** And the user does that once, just once. So once the, these are connected, you can... You give the agent client, well, not, not double quote, it's the client, agent client-

**[1:18:33](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4713s)** Yeah

**[1:18:34](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4714s)** ... access to those apps. So every time-- So the user, next time that connects to the chat, that's it. You don't need to run all this thing again.

**[1:18:43](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4723s)** It's, it's already done.

**[1:18:44](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4724s)** Yeah.

**[1:18:44](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4724s)** It's, it's... The relationship has been established already. So the user will open the chat again. You don't need to do all this connecting, scopes, prompts, consent screens. That's it.

**[1:18:57](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4737s)** That's done. Eventually it can die. Depends on the policy of your upstream. Refresh tokens may expire. In that case, yes, you will need to deal with, "Oh, you need to re-login again."

**[1:19:10](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4750s)** You do that once, and that's it.

**[1:19:14](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4754s)** And yeah, so just an update was I finally able to, uh, syntax or my version of Claude, I guess. But, um, yeah, was able to auth and kinda show, I went through the authenticate screen, and, um, yeah, now I can access my same tools in a deployed instance.

**[1:19:30](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4770s)** Um, you can do this with several providers now, right? Um, all of which s- any which support, uh, D- C- as, as Carlos was saying, like, any which support DCR, static client or pre-configured clients.

**[1:19:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4786s)** Um, and then, yeah, soon to be client ID metadata is the next, uh, spec, I believe, that's going to be implemented. Um, so yeah, you'll have a lot of options to, to register new clients, new agents, um, and access your tools.

**[1:20:04](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4804s)** Um, uh, yeah, I don't know if there's anything else you wanna turn back to-

**[1:20:09](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4809s)** No. Just questions. Um-

**[1:20:10](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4810s)** Okay.

**[1:20:12](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4812s)** I think that's it. Um, questions and feedback or whatever, um, please reach out or... Yep.

**[1:20:19](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4819s)** Yeah.

**[1:20:19](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4819s)** Uh, as Chris said, I cloned the repo that you guys showed in your workshop, but to his question, is there a, a later branch-

**[1:20:28](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4828s)** Yes

**[1:20:28](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4828s)** ... that we can use?

**[1:20:29](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4829s)** Yes, absolutely. And let me push that to his repository, and let me show my final state now. And yeah, I'll pull that up and link it here.

**[1:20:40](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4840s)** Also, I have to say-

**[1:20:41](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4841s)** Yeah

**[1:20:41](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4841s)** ... you guys are awesome. Great to live demo and build this in front of me [laughs]. This is a lot of-

**[1:20:45](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4845s)** Ugh.

**[1:20:46](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4846s)** For the first time.

**[1:20:47](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4847s)** Yeah. [laughs] For the first time with a major release this week was... Like, we just shipped this, like, two days ago, so [laughs]

**[1:20:54](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4854s)** Wow.

**[1:20:54](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4854s)** But yeah.

**[1:20:57](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4857s)** All right. Okay.

**[1:20:59](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4859s)** Uh, but yeah, the final state is in my branch here. Finish, finish state. Uh, and that should have all the applied changes, and I think I've, like, tweaked, uh, one of the, like, order history tools, but it's, it's pretty straightforward.

**[1:21:15](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4875s)** Um, there's some other tools that are implemented there, but yeah, it's, it's up to you [laughs] what you want to implement there. Um, but yeah. Can, uh... Let's see. I don't know if I can...

**[1:21:26](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4886s)** I can link this in the notes after.

**[1:21:27](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4887s)** Yeah.

**[1:21:27](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4887s)** And, um, we'll make sure that you have this. Uh, I'll probably actually push it to our, our upstream workshop branch. So, um, yeah.

**[1:21:36](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4896s)** Just a little disclaimer, the workshop app, well, it can suffer some [laughs] disruptions, uh, as we, uh, develop more things, so yeah. Take that into consideration.

**[1:21:49](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4909s)** Thanks. Thank you.

**[1:21:50](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4910s)** All right.

**[1:21:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4911s)** Yeah.

**[1:21:51](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4911s)** Done deal.

**[1:21:52](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4912s)** All right.

**[1:21:52](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4912s)** Thank you.

**[1:21:53](https://www.youtube.com/watch?v=VSdV-AdSlis&t=4913s)** All right. Awesome. Thank you. [applause] [outro music]
