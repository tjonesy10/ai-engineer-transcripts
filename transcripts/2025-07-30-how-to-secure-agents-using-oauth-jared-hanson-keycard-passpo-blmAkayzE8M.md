---
title: "How to Secure Agents using OAuth — Jared Hanson (Keycard, Passport.js)"
video_id: "blmAkayzE8M"
url: "https://www.youtube.com/watch?v=blmAkayzE8M"
upload_date: "2025-07-30"
date_precision: "exact"
duration: "18:59"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3526
---

# How to Secure Agents using OAuth — Jared Hanson (Keycard, Passport.js)

[Watch on YouTube](https://www.youtube.com/watch?v=blmAkayzE8M) · uploaded 2025-07-30 · 18:59 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/blmAkayzE8M-secure-agents-using-oauth))

## Transcript

**[00:00](https://www.youtube.com/watch?v=blmAkayzE8M&t=0s)** [upbeat music] Thanks a lot everyone.

**[00:15](https://www.youtube.com/watch?v=blmAkayzE8M&t=15s)** Thanks for coming out. Uh, we're gonna talk about a topic that I consider one of the most, uh, important topics, uh, for what we're doing with AI and agents, which is how to secure agents using OAuth.

**[00:25](https://www.youtube.com/watch?v=blmAkayzE8M&t=25s)** Um, I'm Jared Hanson. I'm the co-founder of a new company called Keycard, where we're building identity and access management platform for AI and agents. I'm also the cr- creator of Passport.js for any of the Node, uh, developers in the audience, very popular Auth framework.

**[00:41](https://www.youtube.com/watch?v=blmAkayzE8M&t=41s)** And previously I was at Auth0, where I built a lot of their core identity infrastructure, and then, and then at Okta.

**[00:48](https://www.youtube.com/watch?v=blmAkayzE8M&t=48s)** Uh, let's get into it. So I think we're all super excited about what's happening with LLMs and AI-powered applications. Uh, you know, we can bring these things into our daily lives, and they automate a lot of the tasks for us.

**[01:00](https://www.youtube.com/watch?v=blmAkayzE8M&t=60s)** And, and simply put, agents that are more connected are more useful. Uh, so let's connect these agents to more systems. But, but hold on a second because today we face an impossible choice.

**[01:10](https://www.youtube.com/watch?v=blmAkayzE8M&t=70s)** Uh, we can give agents broad-based access and accept security risks, or we can limit their capabilities and sacrifice business value. Uh, and this is exemplified pretty well in how we set up, uh, MCP servers today, which is we go get API keys that are typically long-lived and broadly scoped.

**[01:28](https://www.youtube.com/watch?v=blmAkayzE8M&t=88s)** We paste them into some configuration files and environment variables and, and let our agents run with them. Now, if we continue this pattern for hundreds or thousands of agents, we've got a pretty big security problem on our hand.

**[01:38](https://www.youtube.com/watch?v=blmAkayzE8M&t=98s)** Uh, luckily, we, we know how to fix this. We know how to transition away from static secrets, uh, to dynamic access using OAuth. Now, show of hands, how many people are familiar with OAuth in the crowd?

**[01:51](https://www.youtube.com/watch?v=blmAkayzE8M&t=111s)** Uh, I'd say quite, quite a bit. So I'll, I'll burn through this quickly. Uh, but just, uh, as a quick introduction, um, I'm not gonna lie to anyone, like OAuth is a relatively complicated protocol, especially when you consider all the extensions, but the princip- principles behind it are fairly straightforward and easier-- easy to understand.

**[02:09](https://www.youtube.com/watch?v=blmAkayzE8M&t=129s)** Uh, what it is, is a protocol for applications, which we call clients in OAuth, to request access to APIs, which we call resource servers. And, and these requests are mediated by what's known as an authorization server.

**[02:23](https://www.youtube.com/watch?v=blmAkayzE8M&t=143s)** If you've ever used anything like Calendly and connected it to your Google Calendar API, you've experienced OAuth in the real world. Uh, what's happening there is Calendly sends a request over to Google saying, "Hey, I'd like access to this person's Google Calendar."

**[02:38](https://www.youtube.com/watch?v=blmAkayzE8M&t=158s)** Uh, Google Cal-- Google's authorization server then, you know, ensures that you're logged in, prompts you for consent, uh, that you want this access to occur. And if you agree to it, uh, Google sends what's known as an access token over to Calendly, and then Calendly can take that access token and go about accessing your calendar.

**[02:56](https://www.youtube.com/watch?v=blmAkayzE8M&t=176s)** Uh, there's a few other interesting bits going on here, like refresh tokens, which basically allows these access tokens to be short-lived and rotated pretty quickly while still maintaining the, the authorized connection.

**[03:07](https://www.youtube.com/watch?v=blmAkayzE8M&t=187s)** Uh, and in OAuth, we call these types of flows that involve user delegation, uh, authorization code flows, and they typically happen via browser-based interfaces that, that you've seen when you've used these types of applications.

**[03:19](https://www.youtube.com/watch?v=blmAkayzE8M&t=199s)** Now, one thing that gets kind of confusing for people is that OAuth is oftentimes used to implement things like sign in with Google or sign in with o-- uh, Facebook.

**[03:30](https://www.youtube.com/watch?v=blmAkayzE8M&t=210s)** Uh, and this is confusing because we refer to OAuth as an authorization protocol or a delegated authorization protocol specifically. So what's, what's going on here when we use it for sign in?

**[03:38](https://www.youtube.com/watch?v=blmAkayzE8M&t=218s)** Well, this is really just a special case where the API gets replaced with a user info API that just returns claims about the user who logged in, so their ID, their name, their email address, et cetera.

**[03:49](https://www.youtube.com/watch?v=blmAkayzE8M&t=229s)** And we kinda use authorization to back our way into authentication. Um, and this became like such a common pattern that people used with OAuth that it got formally standardized as OpenID Connect, which is just an identity layer on top of OAuth, uh, that standardizes the response format of that user info API.

**[04:07](https://www.youtube.com/watch?v=blmAkayzE8M&t=247s)** Uh, it also does a couple things that are kinda confusing, like introduce more terminology, which identity people are prone to do. Uh, we call the authorization server now an identity pro- identity provider in, in the scope of OpenID Connect, and applications are known as relying parties.

**[04:22](https://www.youtube.com/watch?v=blmAkayzE8M&t=262s)** Don't get hung up on the terminology. It's, it's all the same thing.

**[04:26](https://www.youtube.com/watch?v=blmAkayzE8M&t=266s)** Uh, one other thing that OpenID Connect does is it introduces an ID token. This is simply a JSON Web Token, which is a cryptographically signed statement about who the user is.

**[04:36](https://www.youtube.com/watch?v=blmAkayzE8M&t=276s)** Uh, this overlaps a lot with the user info API. You can think of it as sort of an optimization that the application can verify itself without making API requests.

**[04:45](https://www.youtube.com/watch?v=blmAkayzE8M&t=285s)** It also serves some functions in, like, ongoing session management between applications and authorization servers, but that's kinda beyond the scope of introductory material here. Uh, in the real world, these things get deployed together.

**[04:58](https://www.youtube.com/watch?v=blmAkayzE8M&t=298s)** We'll typically run authorization and authentication flows, uh, in line, uh, so that, you know, we know who the user is who logged in as well as get access to things like their Google Calendar.

**[05:10](https://www.youtube.com/watch?v=blmAkayzE8M&t=310s)** Uh, one thing to call out that is important here is that there's three roles in OAuth. Uh, the client, uh, and the resource server I think are all relatively straightforward.

**[05:19](https://www.youtube.com/watch?v=blmAkayzE8M&t=319s)** We understand that from client-server architectures. The client requests ac-- uh, resources, and the resource server responds with the data. Uh, what gets different is that we introduce this authorization server in the middle that mediates this access, uh, and it mediates it by issuing tokens.

**[05:34](https://www.youtube.com/watch?v=blmAkayzE8M&t=334s)** Uh, it issues tokens back to the client, which holds them and then presents them to the resource server, and the resource server's job is to verify those tokens. Now, what's, what's the benefit of this sort of model?

**[05:46](https://www.youtube.com/watch?v=blmAkayzE8M&t=346s)** Uh, the main benefit, uh, flows to the APIs. They don't have to care about anything to do with authentication anymore, so verifying user password or doing step-up authentication, running the consent flows.

**[05:57](https://www.youtube.com/watch?v=blmAkayzE8M&t=357s)** They hand all that job off to the authorization server, and it gets kind of abstracted away by the token, uh, that the API can verify what has happened. Um, there's also some benefits that we can, like, centralize policy, uh, and then deploy ecosystems of apps and APIs all kind of protected by a central location and, and build

**[06:15](https://www.youtube.com/watch?v=blmAkayzE8M&t=375s)** out the, the ecosystems that we all know today.

**[06:18](https://www.youtube.com/watch?v=blmAkayzE8M&t=378s)** Uh, how do we apply this to MCP and agents in, in particular? Well, it, it should be pretty simple. Uh, now our applications get replaced by a chatbot or agent like Claude, uh, that we wanna connect to MCP servers.

**[06:34](https://www.youtube.com/watch?v=blmAkayzE8M&t=394s)** Uh, w- the MCP c-clients and the MCP servers should get authorized via OAuth by, you know, the controlling authorization server in the middle. This should be pretty simple, right?

**[06:44](https://www.youtube.com/watch?v=blmAkayzE8M&t=404s)** Well, nothing with OAuth is ever so simple, so let's take a look at the state of authorization in MCP. Uh, we're gonna look at, at where it started, where it is now, and, and then where it's going in the future.

**[06:57](https://www.youtube.com/watch?v=blmAkayzE8M&t=417s)** So the first version of MCP, uh, it's a pretty young protocol. It's, like, seven months old to the day, I think. Uh, the first version I like to call the No Auth version.

**[07:05](https://www.youtube.com/watch?v=blmAkayzE8M&t=425s)** It didn't have any authorization in it at all, uh, which they admitted in the spec. It was really a way to get something out there primarily for, uh, local MCP servers.

**[07:15](https://www.youtube.com/watch?v=blmAkayzE8M&t=435s)** Uh, there was some notion of remote MCP servers, uh, but again, no authorization, but this kind of spurred discussion. People saw the promise of MCP and, and started discussing how to add authorization to it.

**[07:27](https://www.youtube.com/watch?v=blmAkayzE8M&t=447s)** Uh, now we have the latest draft of the specification, uh, which was published in late March. I like to refer to this as OAuth the first attempt, and for anyone who has ever done OAuth implementations, the first attempt is always pretty poor, uh, and that is the case with this version of the specification of MCP.

**[07:46](https://www.youtube.com/watch?v=blmAkayzE8M&t=466s)** Uh, I don't actually recommend anyone read the authorization part of the MCP specification as it is today because you'll walk away with a pretty misinformed view of what OAuth is.

**[07:56](https://www.youtube.com/watch?v=blmAkayzE8M&t=476s)** But as a quick recap, what it does, it says, "Okay, MCP c-clients gotta implement the client side of, of OAuth." That all makes sense. And then it also says, "MCP servers, you need to implement a-all of OAuth too, including authentication, token issuance, et cetera."

**[08:12](https://www.youtube.com/watch?v=blmAkayzE8M&t=492s)** Now, OAuth has three roles. Where's, where's the third role here? What happened to the OAuth server? Well, it got collapsed into the MCP server, which, which is a bit odd.

**[08:22](https://www.youtube.com/watch?v=blmAkayzE8M&t=502s)** Uh, and people started noticing this. So five days after the specification was released, uh, a blog post went viral, uh, this one from Christian Posta saying, "The MCP authorization spec is a mess for the enterprise."

**[08:35](https://www.youtube.com/watch?v=blmAkayzE8M&t=515s)** Uh, and he states, you know, the problem here is that it treats the MCP server as both a resource server and authorization server. Uh, Aaron Parecki, who does a l- a lot of great OAuth standards work, uh, followed this up with another blog post that went viral titled, "Let's Fix OAuth in MCP," where he noted that, you

**[08:53](https://www.youtube.com/watch?v=blmAkayzE8M&t=533s)** know, a bunch of the confusion that was happening bec- was because the diagram showed that the MCP server itself is handling authorization.

**[09:01](https://www.youtube.com/watch?v=blmAkayzE8M&t=541s)** Now, then this kinda culminated in a, in a PR to the specification where, uh, people proposed, "Let's, let's fix this problem. Let's just shift, uh, the MCP server to be an OAuth, OAuth resource server and everything will be good."

**[09:14](https://www.youtube.com/watch?v=blmAkayzE8M&t=554s)** This was a super interesting PR to read. There's, like, four hundred some comments on it. It's not even the only PR there, uh, but just kind of a example of how people just picked up on this problem and ran with it.

**[09:26](https://www.youtube.com/watch?v=blmAkayzE8M&t=566s)** Now, I'm not usually one to say I told you so, but all the way back in January of this year, I commented on, on the, uh, as a review for the specification.

**[09:36](https://www.youtube.com/watch?v=blmAkayzE8M&t=576s)** I was like, "Hey, I w- recommend we m- model MCP servers as, as resource servers from an OAuth perspective." I'm not quite sure where, where that got lost. It, it didn't get picked up.

**[09:45](https://www.youtube.com/watch?v=blmAkayzE8M&t=585s)** But in any case, uh, we fixed this problem, and one of the reasons I'm here is to tell us all more about OAuth things that we need to pay attention to in order to avoid this problem in the future.

**[09:56](https://www.youtube.com/watch?v=blmAkayzE8M&t=596s)** Uh, so okay, the next attempt. In draft, all this feedback has been incorporated and the MCP spec is kind of like fi-fixing its issues. Um, and the draft version of the specification models OO- all of OAuth pretty cleanly and pretty nicely.

**[10:10](https://www.youtube.com/watch?v=blmAkayzE8M&t=610s)** Uh, the OAuth authorization server is a totally separate entity, and this is really beneficial for all of you building MCP servers because your job gets a whole lot easier.

**[10:19](https://www.youtube.com/watch?v=blmAkayzE8M&t=619s)** All you have to do is verify the tokens that come in over HTTP and hand off all the other responsibility to the OAuth server.

**[10:29](https://www.youtube.com/watch?v=blmAkayzE8M&t=629s)** So we're back to a, a pretty good place, uh, with respect to OAuth and MCP and, in particular, how we authorize connections between MCP clients and MCP servers.

**[10:39](https://www.youtube.com/watch?v=blmAkayzE8M&t=639s)** So let's talk about the future. If, if this is all we do with OAuth, we're not even scratching the surface of what we need in order to fully secure AI and AI interactions.

**[10:48](https://www.youtube.com/watch?v=blmAkayzE8M&t=648s)** So what else are we going to need? Uh, we're gonna burn through this here pretty quick. The first is agent-to-agent, uh, communication. So what we've seen with OAuth so far as it's applied to MCP, like I said, that's referred to as the authorization code flow, and it's particularly relevant for when we wanna do end user delegation.

**[11:07](https://www.youtube.com/watch?v=blmAkayzE8M&t=667s)** Uh, but there's a whole bunch of other flows in OAuth, uh, that are relevant, in particular, client credentials, and this applies when we want agents to communicate with other agents or other MCP servers on their own behalf, not on behalf of a user.

**[11:21](https://www.youtube.com/watch?v=blmAkayzE8M&t=681s)** So this is one thing to pa- pay attention to.

**[11:24](https://www.youtube.com/watch?v=blmAkayzE8M&t=684s)** The next, this kinda begs the question agent identity. Uh, what should we do about this? Well, if anyone's ever done OAuth development, you'll- you're probably familiar with this type of flow, is you wanna build an application, uh, you wanna integrate with an API.

**[11:36](https://www.youtube.com/watch?v=blmAkayzE8M&t=696s)** You go to some developer portal, create a new application, get a client ID and secret, and then somehow configure your, uh, application with that, those credentials. Uh, this is a bunch of friction.

**[11:47](https://www.youtube.com/watch?v=blmAkayzE8M&t=707s)** This obviously won't apply well to, uh, MCP, which is trying to be a standard prot- protocol, and you wanna bring tools and agents together that, that may not be aware of each other.

**[11:56](https://www.youtube.com/watch?v=blmAkayzE8M&t=716s)** Uh, you can't do this if you presuppose some sort of registration process. So what does MCP do? Uh, well, it picks up what is known as dynamic client registration.

**[12:07](https://www.youtube.com/watch?v=blmAkayzE8M&t=727s)** Uh, what this does is allows applications and agents to request credentials at runtime rather than, like, ahead of time in manual registration. Uh, so an agent says, "Hey, like, this is who I am.

**[12:19](https://www.youtube.com/watch?v=blmAkayzE8M&t=739s)** Give me a client ID and secret." The server does it, and the agent goes about the rest of its OAuth flow. Now- This specification has been around for about ten years, and in practice has seen like no meaningful adoption.

**[12:31](https://www.youtube.com/watch?v=blmAkayzE8M&t=751s)** And one of the implications behind this is it like makes all agents anonymous, because the registration request itself is uncredentialed. This makes it hard to build trust in agents.

**[12:43](https://www.youtube.com/watch?v=blmAkayzE8M&t=763s)** Probably not super viable in my opinion. So what should we be looking at instead?

**[12:49](https://www.youtube.com/watch?v=blmAkayzE8M&t=769s)** Well, there's many cases where we just wanna use public clients that we don't really care about verifying their identity. In this case, there's an emerging specification called Pushed Client Registration, uh, which introduces this kind of like well-known string to identify a like public client.

**[13:04](https://www.youtube.com/watch?v=blmAkayzE8M&t=784s)** Uh, we can just use this well-known string and we skip the whole registration song and dance and then the need to store the resulting state. Uh, this is but a lot more simpler.

**[13:13](https://www.youtube.com/watch?v=blmAkayzE8M&t=793s)** It also has the capability to carry, uh, certain client metadata in the request if, if that's necessary. So this is something we should look into for cases where public clients apply.

**[13:23](https://www.youtube.com/watch?v=blmAkayzE8M&t=803s)** Uh, but what about clients that we actually wanna authenticate and verify their identity? Well, my proposal here is that we should start looking at, uh, using URLs and PKI for identity.

**[13:36](https://www.youtube.com/watch?v=blmAkayzE8M&t=816s)** Um, this lets us reuse the existing identifiers that people already associate with the apps they're using and, and can repurpose them into the agent world. This looks like in practice we'd have a URL such as, uh, you know, agent.com to be used as a client identity in OAuth flows, and then through the magic of, uh, cryp- cryptography

**[13:53](https://www.youtube.com/watch?v=blmAkayzE8M&t=833s)** and key sets, we can authenticate these agents by having them sign, uh, JWT assertions or HTTP message signatures that we can then verify with, with the corresponding public keys.

**[14:07](https://www.youtube.com/watch?v=blmAkayzE8M&t=847s)** All right, this dove- dovetails into agent attestation. Uh, we've connected our agents to the resources that we're using, but then that agent turns around and sends all that information up to an LLM.

**[14:17](https://www.youtube.com/watch?v=blmAkayzE8M&t=857s)** This seems like something we should probably have some awareness of and control over. Uh, so in kind of protected environments, we can sort of get by like treating the LLM as just another API, which often it is.

**[14:28](https://www.youtube.com/watch?v=blmAkayzE8M&t=868s)** Uh, and this is a technique we could apply. But it has limited, uh, capabilities when we look at like edge deployed agents such as on desktop or mobile devices where we don't really control their software environment.

**[14:40](https://www.youtube.com/watch?v=blmAkayzE8M&t=880s)** So there's a bunch of interesting work going on in the IETF now with respect to like remote attestation and supply chain, uh, security, where we can start to ade- attest to the state of the device and the software running on it and know what LLMs our data is gonna wind up in, and then incorporate that into OAuth

**[14:56](https://www.youtube.com/watch?v=blmAkayzE8M&t=896s)** authorization flows. Next up, transactional authorization. Uh, what we've done to date in OAuth, uh, is, uh, introduce scopes. This is a whole lot better than passwords, which OAuth kinda replaced back in the day, uh, in the sense that now we can do more fine-grained permissions such as like read versus write access.

**[15:16](https://www.youtube.com/watch?v=blmAkayzE8M&t=916s)** Um, but in practice, these end up being a little bit too coarse-grained for a lot of use cases, and oftentimes a little bit longer lived than, than we might like.

**[15:25](https://www.youtube.com/watch?v=blmAkayzE8M&t=925s)** Uh, in, in agent interactions, we're gonna have to be increasingly transactional. So imagine use cases where you want agents to do financial tra- transactions or commercial transactions. We're gonna want to authorize things on a transaction basis, potentially with, uh, specific amounts or, or financial budgets.

**[15:43](https://www.youtube.com/watch?v=blmAkayzE8M&t=943s)** So we're gonna have to look at moving to more dynamic access in this respect. There's a proposal that's actually like a specification at this point called rich authorization requests, which is, which is worth looking into, um, and something that we can take in- inspiration from or either adopt directly for these, these use cases.

**[16:02](https://www.youtube.com/watch?v=blmAkayzE8M&t=962s)** Next up, we have chain of custody. This is, uh, particularly interesting to me. Uh, what we talk about with MCP really covers the first leg of this on the, on the left-hand side.

**[16:11](https://www.youtube.com/watch?v=blmAkayzE8M&t=971s)** We have authorized connections between agents and MCP servers, but what happens on the right side is completely unspecified in terms of like the security pro- profile. So how do we protect an MCP server that calls another API within the same domain in particular?

**[16:27](https://www.youtube.com/watch?v=blmAkayzE8M&t=987s)** There's a technique called OAuth Token Exchange that I recommend everyone look into. Uh, special case of this is MCP servers to third party APIs. In this case, uh, we should look into identity chaining across domains, uh, and its corresponding specification, the identity assertion grant, which lets us do cross-domain authorization in the back end.

**[16:49](https://www.youtube.com/watch?v=blmAkayzE8M&t=1009s)** Somewhat outside the scope of OAuth is other internal infrastructure that people should be aware of as they look to deploy these agents. And then the culmination of this is really agent-to-agent flows where, uh, I don't know how much of this is happening in practice today, but people see the promise of it.

**[17:03](https://www.youtube.com/watch?v=blmAkayzE8M&t=1023s)** Imagine big graphs of agents talking to other agents on other servers. We're gonna need end-to-end visibility as the authorization flows along these graphs.

**[17:13](https://www.youtube.com/watch?v=blmAkayzE8M&t=1033s)** Finally, async interaction. Uh, I think one of the key things to look at here is like OAuth typically assumes a, a user is sitting in front of a browser and relatively static, but as we kick off flows, users might walk away and agents do work in the background.

**[17:26](https://www.youtube.com/watch?v=blmAkayzE8M&t=1046s)** They're gonna need a way to reach out to the user and say, "Hey, I need a bit more access than I've been permissioned." How do we think about bringing more like real-time interactions via channels like SMS or push notifications rather than just browser-based flows?

**[17:39](https://www.youtube.com/watch?v=blmAkayzE8M&t=1059s)** And then a hot topic today, uh, there's a bunch of interesting work going on in the voice, voice t- track at, at the conference. Uh, as AI starts to interact with us w- via voice and video or completely in the background, how do we think about security in those respects?

**[17:54](https://www.youtube.com/watch?v=blmAkayzE8M&t=1074s)** This is really the frontier of, of security and inter- interaction, but there's a lot of prior art in various real-time communities around SIP, XMP, XMPP, WebRTC that, uh, I think is very interesting for us to all look at.

**[18:08](https://www.youtube.com/watch?v=blmAkayzE8M&t=1088s)** So there's a lot here. Let's, let's go build this stuff. It's all important for us, uh, to, to achieve a, a safe and secure AI future. Uh, this is what we're building at Keycard.

**[18:19](https://www.youtube.com/watch?v=blmAkayzE8M&t=1099s)** Uh, we're building a identity access management platform that lets you connect your copilots, custom agents, and third-party agents to all your apps, services, and infrastructure, all using standards compliant protocols, A2A, MCP, and OAuth.

**[18:33](https://www.youtube.com/watch?v=blmAkayzE8M&t=1113s)** If building this stuff is interesting to you, we are hiring, hiring, so get in touch with me. And if you're... If it's not interesting to you but you know you wanna secure your agents, get in touch with us too.

**[18:42](https://www.youtube.com/watch?v=blmAkayzE8M&t=1122s)** We're looking for partners that are building, uh, so that we can work with you to secure, secure your agents. Uh, the website is keycard.ai and I will be around the rest of the conference.

**[18:52](https://www.youtube.com/watch?v=blmAkayzE8M&t=1132s)** Thanks. [outro music]
