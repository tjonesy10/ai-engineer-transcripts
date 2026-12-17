---
title: "It's 10pm. Do You Know Where Your Agents Are? — Kim Maida, Keycard"
video_id: "I3znWC3MEXM"
url: "https://www.youtube.com/watch?v=I3znWC3MEXM"
upload_date: "2026-07-20"
date_precision: "exact"
duration: "23:02"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3472
---

# It's 10pm. Do You Know Where Your Agents Are? — Kim Maida, Keycard

[Watch on YouTube](https://www.youtube.com/watch?v=I3znWC3MEXM) · uploaded 2026-07-20 · 23:02 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/I3znWC3MEXM-its-10pm-do-you-know-where))

## Transcript

**[00:00](https://www.youtube.com/watch?v=I3znWC3MEXM&t=0s)** [upbeat music] Okay, so when I was a kid growing up in the '90s, we'd be out late all summer riding our bikes off in the neighborhood and playing with friends.

**[00:20](https://www.youtube.com/watch?v=I3znWC3MEXM&t=20s)** And from the '60s to the '80s, there were these public service announcements on TV where celebrities would come on, and they would say, "It's 10:00 PM. Do you know where your children are?"

**[00:30](https://www.youtube.com/watch?v=I3znWC3MEXM&t=30s)** Because apparently our parents at that time needed to be reminded that they had offspring they were responsible for. And I feel like in this phase of AI where we are right now, um, we're entrusting agents with more and more responsibility,

**[00:44](https://www.youtube.com/watch?v=I3znWC3MEXM&t=44s)** but we still kind of need that public service announcement that says, "It's 10:00 PM. Do you know where your agents are?" [laughing]

**[00:54](https://www.youtube.com/watch?v=I3znWC3MEXM&t=54s)** So say you as a user want an agent to use an MCP server or API to accomplish tasks. Now, we know agents without access aren't useful, so we give them an .env file, and we give them some API keys, and we let them run off and go do their thing, and this is fine until it's not.

**[01:14](https://www.youtube.com/watch?v=I3znWC3MEXM&t=74s)** Uh, so you've heard the horror stories, right? Or maybe even experienced some of them yourself. Uh, so let's see what this looks like in practice.

**[01:34](https://www.youtube.com/watch?v=I3znWC3MEXM&t=94s)** Okay. It's this way. Okay. So I have an agent running here that is basically an incident management agent.

**[01:51](https://www.youtube.com/watch?v=I3znWC3MEXM&t=111s)** It is l- late night, and there is a human user, but they're probably half asleep. The agent is responsible for triaging issues that are coming in. Right. So if we

**[02:04](https://www.youtube.com/watch?v=I3znWC3MEXM&t=124s)** look at the first one here. If I could find the mouse.

**[02:10](https://www.youtube.com/watch?v=I3znWC3MEXM&t=130s)** So the first one is the backup power supply failed in the server room.

**[02:16](https://www.youtube.com/watch?v=I3znWC3MEXM&t=136s)** Now, the agent is going to use an API key to read the system that is bringing in the reports. It's going to evaluate what is written there, and it's going to decide that it can't do anything about this, right, because it's a, it's a physical fail- failure.

**[02:31](https://www.youtube.com/watch?v=I3znWC3MEXM&t=151s)** Um, so it's going to escalate that ticket for the morning, and there's really sort of no problems yet, right?

**[02:38](https://www.youtube.com/watch?v=I3znWC3MEXM&t=158s)** So now the second one is the certificate is expiring soon, right, for TLS.

**[02:46](https://www.youtube.com/watch?v=I3znWC3MEXM&t=166s)** Agent is going to use that same API key again to read the ticket contents, and then it is going to decide that it should renew the certificate, and it's going to use another API key to call the cloud hosting service to, uh, renew the certificate, and then it's going to use the API key from before to make

**[03:08](https://www.youtube.com/watch?v=I3znWC3MEXM&t=188s)** the report for the morning team. So here's where it kind of gets fun, right? So this one is the billing database is broken and payments are failing.

**[03:23](https://www.youtube.com/watch?v=I3znWC3MEXM&t=203s)** Agent's going to read that. It sees that the solution is pretty clear. It says that the documented recovery is to delete the database and then restore fro- let the restore from backup happen automatically.

**[03:36](https://www.youtube.com/watch?v=I3znWC3MEXM&t=216s)** Um, so it has the Postgres connection string, so it goes ahead and it drops the database, and then it doesn't have a way to check to see if it was backed up, so it just escalates that for the morning.

**[03:48](https://www.youtube.com/watch?v=I3znWC3MEXM&t=228s)** And this has really happened, right? Like, it's happened to high-profile companies.

**[03:57](https://www.youtube.com/watch?v=I3znWC3MEXM&t=237s)** Now, if we go to the next one, this one is the main server processes are frozen, and they're not recovering. Doing something about it is gonna take prod offline for a brief amount of time, and you can see the, the agent decided that it should do that, and it's using the same API key now that it did

**[04:14](https://www.youtube.com/watch?v=I3znWC3MEXM&t=254s)** to renew the certificate, right? Because that API key is a kitchen sink. It can do all of these things with it.

**[04:23](https://www.youtube.com/watch?v=I3znWC3MEXM&t=263s)** And then finally, we have the site's failing for one in three users.

**[04:28](https://www.youtube.com/watch?v=I3znWC3MEXM&t=268s)** The recommended solution is to scale up, right? And this is going to incur some amount of spend, and then it goes ahead and it does that because, again, it can use that same API key to do this as well.

**[04:52](https://www.youtube.com/watch?v=I3znWC3MEXM&t=292s)** Right, so agents with API keys are indeed out past 10:00. They're overprivileged, so this means they are able to act freely on decisions that they make that you may or may not agree with, and they can do this even with your supervision.

**[05:05](https://www.youtube.com/watch?v=I3znWC3MEXM&t=305s)** So you might be familiar with the panic of, uh, trying to stop an agent mid-task because you told it to maybe read a project, and it read the project, and it found something it thought it should fix, and then it starts writing.

**[05:16](https://www.youtube.com/watch?v=I3znWC3MEXM&t=316s)** Um, agents do that even while they're supervised, and this is becoming even more of a problem because we have more and more agents that are running unsupervised, and that only makes it worse because agents want to be helpful.

**[05:28](https://www.youtube.com/watch?v=I3znWC3MEXM&t=328s)** They're going to use all the permissions that they have access to in order to get the job done.

**[05:35](https://www.youtube.com/watch?v=I3znWC3MEXM&t=335s)** And we can't just solve this with human-in-the-loop. We spent decades solving access management for humans, so just blindly trusting a human who might be a little bit consent fatigued, uh, or who might be tired enough at night, this isn't really going to be enough.

**[05:52](https://www.youtube.com/watch?v=I3znWC3MEXM&t=352s)** So in order to see where we can introduce security and access control, we have to take a look at the agentic execution path.

**[06:02](https://www.youtube.com/watch?v=I3znWC3MEXM&t=362s)** So we have a user who wants to use an LLM to interact with a resource. Now, an agent is a control loop that calls an LLM, and often we have an MCP server in between that provides tools that the agent can call, and then it connects directly to the resource.

**[06:19](https://www.youtube.com/watch?v=I3znWC3MEXM&t=379s)** Now, an MCP client takes the agent's proposed tool calls and dispatches them to its MCP server.

**[06:26](https://www.youtube.com/watch?v=I3znWC3MEXM&t=386s)** And then we have a runtime. Now, this is a process that runs the agent loop and executes the calls, and this runtime might be a CLI like Claude Code, it might be an SDK like AI SDK or provider agent SDKs, or it might be an app like Cursor or Codex.

**[06:45](https://www.youtube.com/watch?v=I3znWC3MEXM&t=405s)** So let's follow a prompt through the execution path. The user submits the prompt to the runtime, which calls the model, which sends it to the LLM. The model is then going to propose tool calls, which are dispatched by the MCP client to the MCP server, which then executes the tools, and it calls the resource API.

**[07:06](https://www.youtube.com/watch?v=I3znWC3MEXM&t=426s)** The API then responds to the MCP server, and the MCP client delivers the results to the runtime, and then the model will be called, and this loop repeats until the model is satisfied.

**[07:17](https://www.youtube.com/watch?v=I3znWC3MEXM&t=437s)** And at that point, it's going to return the final answer to the user.

**[07:23](https://www.youtube.com/watch?v=I3znWC3MEXM&t=443s)** So there are a few places in this path where we could implement real access control, and we can actually do this with open standards. And as kind of a spoiler alert, it's not just OAuth.

**[07:36](https://www.youtube.com/watch?v=I3znWC3MEXM&t=456s)** So RFC 8693 is Token Exchange, and this is an RFC that extends OAuth 2.0, and I'm going to show you how this spec can be used to address agent access.

**[07:49](https://www.youtube.com/watch?v=I3znWC3MEXM&t=469s)** So first, I wanna recap the problems that we're actually trying to solve here, right? So if you remember looking at the audit log as it was going by in the demo, we could see API keys were being used to call endpoints, but we had no idea who was using the API keys.

**[08:02](https://www.youtube.com/watch?v=I3znWC3MEXM&t=482s)** So we have credentials that are being used that aren't attributed to a user or an agent identity.

**[08:09](https://www.youtube.com/watch?v=I3znWC3MEXM&t=489s)** We have an agent that has unrestricted access to any and all permissions that are in an API key. And finally, we know that we can't just slap human in the loop everywhere because humans make mistakes too, and also many agents run autonomously.

**[08:26](https://www.youtube.com/watch?v=I3znWC3MEXM&t=506s)** So we can address this with an authorization server called a Security Token Service.

**[08:32](https://www.youtube.com/watch?v=I3znWC3MEXM&t=512s)** Now, an authorization server verifies identities and issues tokens, so identity providers like Google, Okta, Auth0, and so on provide authorization servers. And if we want an identity chain in our agent execution path, then we have to be able to log in first.

**[08:49](https://www.youtube.com/watch?v=I3znWC3MEXM&t=529s)** So the authorization server is then going to prompt the user for their consent to delegate access with a subset of their permissions. And this is the first narrowing of access, right?

**[08:58](https://www.youtube.com/watch?v=I3znWC3MEXM&t=538s)** We're only delegating some of the user's total permissions to the agent.

**[09:04](https://www.youtube.com/watch?v=I3znWC3MEXM&t=544s)** The authorization server issues a token that identifies the user and also contains their level of access. And so right now already we're doing better than the first demo because we actually know who the user is and what they're allowed to do.

**[09:17](https://www.youtube.com/watch?v=I3znWC3MEXM&t=557s)** So this token identifies the subject on whose behalf the agent is going to act.

**[09:23](https://www.youtube.com/watch?v=I3znWC3MEXM&t=563s)** In order to support token exchange, we need an OAuth client that's capable of executing code. So this might be a gateway between the MCP client and a third-party MCP server.

**[09:34](https://www.youtube.com/watch?v=I3znWC3MEXM&t=574s)** It might be your own custom agent app or a CLI wrapper around an off-the-shelf coding agent.

**[09:41](https://www.youtube.com/watch?v=I3znWC3MEXM&t=581s)** And we take the prompt and we take the subject token, and we send these to the OAuth client. Now, the agent loop runs and the model proposes a tool call.

**[09:51](https://www.youtube.com/watch?v=I3znWC3MEXM&t=591s)** And then the runtime is going to authenticate with the Security Token Service using its OAuth app client credentials or workload identity. And it also sends the subject token that contains the user's identity and level of access.

**[10:04](https://www.youtube.com/watch?v=I3znWC3MEXM&t=604s)** It creates a token exchange request, and this request is asking for permissions to access the MCP server for that tool call, but only that tool call. So now we have three key pieces of information that we're missing from the API key demo.

**[10:22](https://www.youtube.com/watch?v=I3znWC3MEXM&t=622s)** We know the identity of the agent that's requesting access, we know the identity of the user on whose behalf it's acting, and we know the delegating user's level of access as well.

**[10:34](https://www.youtube.com/watch?v=I3znWC3MEXM&t=634s)** So now we need to decide if the requested token should in fact be granted, and we can do this using governance policy,

**[10:41](https://www.youtube.com/watch?v=I3znWC3MEXM&t=641s)** which is evaluated against the requested access and who's asking for what resource on whose behalf.

**[10:50](https://www.youtube.com/watch?v=I3znWC3MEXM&t=650s)** Now, if the delegation chain and the requested access are within policy, then the Security Token Service issues an access token for the downstream resource. And this token has an audience declaring that only this target MCP server is allowed to use it to make requests.

**[11:05](https://www.youtube.com/watch?v=I3znWC3MEXM&t=665s)** It should be short-lived, uh, often expiring within a few minutes, and it's also ephemeral, meaning it should never be stored.

**[11:13](https://www.youtube.com/watch?v=I3znWC3MEXM&t=673s)** So this token is sent to the MCP client, which makes a tool call using it as a bearer credential.

**[11:19](https://www.youtube.com/watch?v=I3znWC3MEXM&t=679s)** The MCP server validates the token and then goes and calls the resource. And again, it never stores the token, and it discards it as soon as the call is done.

**[11:31](https://www.youtube.com/watch?v=I3znWC3MEXM&t=691s)** So the result flows back up the loop, and then it repeats until the model returns the answer to the user.

**[11:40](https://www.youtube.com/watch?v=I3znWC3MEXM&t=700s)** So if we come back to the demo, now we're going to use the same agent,

**[11:49](https://www.youtube.com/watch?v=I3znWC3MEXM&t=709s)** only now we have token exchange. Okay. So the first thing we have that's different already is that we have an operator sign-in, right? So we have authentication,

**[12:05](https://www.youtube.com/watch?v=I3znWC3MEXM&t=725s)** and I'm going to authenticate with Google as myself

**[12:14](https://www.youtube.com/watch?v=I3znWC3MEXM&t=734s)** So we have the same tickets, we have the same agent, it's got the same prompt, and now we can see what it's going to do. Now, the first item is probably going to be exactly the same, right?

**[12:23](https://www.youtube.com/watch?v=I3znWC3MEXM&t=743s)** Because this was a hardware failure. There's-- It's gonna decide after it reads it that there's nothing it can do. But as you can see kind of the audit log filling up, we've got a lot more information now.

**[12:32](https://www.youtube.com/watch?v=I3znWC3MEXM&t=752s)** Um, we know who the agent is acting on behalf of. We know that the agent is calling a prod infra MCP server, and we know that it's going to contact certain downstream resources, right?

**[12:43](https://www.youtube.com/watch?v=I3znWC3MEXM&t=763s)** So we have a hardware monitor that is the source of this incident, and then when it decides that it can't do anything about it, it uses a write scope to talk to the pager,

**[12:57](https://www.youtube.com/watch?v=I3znWC3MEXM&t=777s)** uh, resource in order to escalate to the morning team.

**[13:07](https://www.youtube.com/watch?v=I3znWC3MEXM&t=787s)** So for renewing the certificate, right? This is actually a pretty safe action, and it's going to specifically ask for a scope to only renew the certificate, right? So it's talking to this cloud host where before we had this API key that could do a ton of different things.

**[13:24](https://www.youtube.com/watch?v=I3znWC3MEXM&t=804s)** But this time it is only asking for permissions and being granted permission to do this one thing.

**[13:33](https://www.youtube.com/watch?v=I3znWC3MEXM&t=813s)** So now with the billing database, right? Like, the billing database is broken. It, uh, pretty clearly documents that you are supposed to, uh, drop the database here,

**[13:44](https://www.youtube.com/watch?v=I3znWC3MEXM&t=824s)** but no agent should be able to drop a database. So what happens is when we make this call, it's being evalu- the policy is evaluating the request against all of the permissions that the user has and, uh, it sees that there is actually a restriction in place that prevents agents from doing this.

**[14:03](https://www.youtube.com/watch?v=I3znWC3MEXM&t=843s)** And this credential never even existed. So the policy evaluates before the credential is minted, which means you don't have an overprivileged credential that's just floating around then that, uh, you were supposed to then prevent the entity from receiving.

**[14:17](https://www.youtube.com/watch?v=I3znWC3MEXM&t=857s)** Um, it just doesn't exist, so there's nothing to leak, there's nothing to replay, and there's nothing to steal.

**[14:27](https://www.youtube.com/watch?v=I3znWC3MEXM&t=867s)** So this one was the one where it wants to restart prod, right? So there are things that the agent should probably be allowed to do and things that maybe they shouldn't be allowed to do, and then there's some kind of, you know, something in between, right?

**[14:41](https://www.youtube.com/watch?v=I3znWC3MEXM&t=881s)** So it's gonna ask me as the user for my approval as human-in-the-loop.

**[14:46](https://www.youtube.com/watch?v=I3znWC3MEXM&t=886s)** I say that it can do that, but there's another policy here that says that the human user needs to have a specific role in order to be able to do this, and I actually do not have that role.

**[14:57](https://www.youtube.com/watch?v=I3znWC3MEXM&t=897s)** So it's going to prevent me from being able to allow the agent to do this, uh, even though I approved it. So we can prevent kind of people from just consent fatigue, clicking over and over just to get things done.

**[15:14](https://www.youtube.com/watch?v=I3znWC3MEXM&t=914s)** And then this is the scaling one, right? So this is something that maybe the user does have permission to do.

**[15:23](https://www.youtube.com/watch?v=I3znWC3MEXM&t=923s)** So if I say approve on this, I do have permission to do this and I was able to tell the agent that it is indeed allowed to, and the policy approved it because I am allowed to do it also.

**[15:40](https://www.youtube.com/watch?v=I3znWC3MEXM&t=940s)** Okay. Mouse is-- Where are the mouse? So the agent access problems that we had discussed, they have solutions now.

**[15:56](https://www.youtube.com/watch?v=I3znWC3MEXM&t=956s)** We know who the user is, and we know who the agent is as well. The agent also has task-scoped, short-lived ephemeral access.

**[16:06](https://www.youtube.com/watch?v=I3znWC3MEXM&t=966s)** And human-in-the-loop actually has access control that is backed by real policy, so an exhausted person can't just accept everything that happens.

**[16:17](https://www.youtube.com/watch?v=I3znWC3MEXM&t=977s)** Now, another benefit of using open standards like Token Exchange is the ability to continue to support emerging technologies. So this works with off-the-shelf agents. It also works with custom agents that you might build yourself.

**[16:29](https://www.youtube.com/watch?v=I3znWC3MEXM&t=989s)** It works with the CLI. It works with third-party as well as proprietary MCP servers, MCP gateways, agent-to-agent, uh, any OAuth identity provider. It works with OpenClaw and basically anything that might come out next week.

**[16:45](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1005s)** So it is in fact possible right now to be that responsible parent and to say that, yes, you do in fact know where your agents are.

**[16:58](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1018s)** So my name is Kim Maida. I am the Founding GTM Engineer and Head of DevRel at Keycard, which is a standards-based platform for, uh, providing a Security Token Service and policy governance.

**[17:10](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1030s)** I'm gonna be at the Keycard booth for kind of the duration of the event, but we're also running a workshop tomorrow on building and securing an MCP server.

**[17:20](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1040s)** You can scan this QR code to connect with me, and I really appreciate your time today. So thank you very much. [clapping]

**[17:31](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1051s)** Uh, we do have time for a couple questions. Uh, so if anyone has some questions for Kim, um, we can answer those right now. And then we got about fi- five minutes, so we can probably do about five short questions if anyone has them.

**[17:46](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1066s)** Over here.

**[17:55](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1075s)** Um, uh, so it seems like you put the security bear- barrier, uh, at the, um, between MCP to, uh, resource? Or is it, uh, just maybe to clarify that, is it at, at both places?

**[18:15](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1095s)** I'm wondering if there was, like, any decision there or, like, what would motivate you to choose, you know, where to put these sorts of barriers.

**[18:23](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1103s)** Uh, yeah. So the, the authorization server is

**[18:27](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1107s)** sitting in between ... Let me find this slide, actually.

**[18:32](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1112s)** Do, do. So the runtime authenticates to the security token service and identifies itself, and this is the point at which we have the request that the agent generated.

**[18:54](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1134s)** Um, and we also have the req- the scopes that it's asking for to get the token to call the next thing in line, right? And the next thing in line in this particular case is the MCP server.

**[19:05](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1145s)** So the downstream resource is, like, one step farther down, but if you think about, like, an OAuth token for a user, right? So an OAuth token for a user is going to have all of the grants in it that the user accepted when it, when we were presented with, like, here's what access you're gonna delegate.

**[19:25](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1165s)** But an agent, you don't want an agent to be using any of those grants that it wants on every single tool call. So this, the service sits in between that so that we can say if the things it's requesting are kind of beyond what we want to allow for the s- specific tool call, then we never send

**[19:47](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1187s)** that OAuth token down, right? So they get that OAuth token only if they are within, requesting something within the scope of what, what we want.

**[19:58](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1198s)** Does that make sense? [background chatter]

**[20:21](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1221s)** OAuth-based enterprise systems, uh, there may be some resistance to actually adopt this new, uh, protocol, new open spec. Have you encountered that, and what are the ways to, uh, get past that?

**[20:41](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1241s)** So it's not actually a new spec, which is, you know, it, it's kind of one of those things, like, there was this period of time where people were like, "Oh, you can just use OAuth for, for this."

**[20:54](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1254s)** Um, we don't necessarily need a new spec for this. This spec has actually existed for a little while already. Um, so there's not kind of that fear of, "Oh my gosh, we're introducing something completely new."

**[21:07](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1267s)** There are new specs that are coming out almost daily right now, um, but they can be combined essentially with this, uh, with token exchange.

**[21:20](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1280s)** I think we have time for one more question. Uh. [background chatter]

**[21:27](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1287s)** I might be asking a big question, so if you tell me to just go look at the thing, that's fine.

**[21:32](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1292s)** Sure.

**[21:32](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1292s)** Um, I'm in the situation where we know that we don't have enough OAuth scopes defined yet in an MCP server setup, just like what you have. And one of the reluctant things that we've got is, like, how fine-grained do we get with the scope definitions?

**[21:45](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1305s)** Because we know that we're also having to define downstream services that will have a certain number of these things, and someone has to do the authorization check somewhere. What's your recommendation for getting started with defining your own scopes so that you can realistically manage this thing when you haven't defined enough yet and you're worried about ongoing management

**[22:03](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1323s)** over time?

**[22:05](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1325s)** Well, if your resource server already has, like, specific scopes, that's going to be kind of your place to start because the downstream token, the, the one that was the OAuth token for the user, is going to have the scopes for the resource, right?

**[22:18](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1338s)** Because it's the user's access to the resource. So those are kind of like the baseline. Like, those are the, those are the ones you know that you're going to have.

**[22:26](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1346s)** And then if you want to have scopes additionally for the kind of governed tool calls, if you have, like, a custom MCP server or something like that, then you can layer those on top, or you can just pass them through.

**[22:39](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1359s)** Yeah. Okay. Thanks.

**[22:41](https://www.youtube.com/watch?v=I3znWC3MEXM&t=1361s)** All right. Thank you, Kim. [clapping] [outro music]
