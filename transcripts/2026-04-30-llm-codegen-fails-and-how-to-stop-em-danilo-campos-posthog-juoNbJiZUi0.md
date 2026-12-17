---
title: "LLM codegen fails and how to stop 'em — Danilo Campos, PostHog"
video_id: "juoNbJiZUi0"
url: "https://www.youtube.com/watch?v=juoNbJiZUi0"
upload_date: "2026-04-30"
date_precision: "exact"
duration: "19:18"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3058
---

# LLM codegen fails and how to stop 'em — Danilo Campos, PostHog

[Watch on YouTube](https://www.youtube.com/watch?v=juoNbJiZUi0) · uploaded 2026-04-30 · 19:18 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/juoNbJiZUi0-llm-codegen-fails-stop-em))

## Transcript

**[00:00](https://www.youtube.com/watch?v=juoNbJiZUi0&t=0s)** [upbeat music] Good morning.

**[00:18](https://www.youtube.com/watch?v=juoNbJiZUi0&t=18s)** Who's afraid of robots? Afraid of robots. Afraid of robots. Uh, I'm not afraid of robots because they have already bloodied my nose so many times, there's no more pain that they can give to me.

**[00:33](https://www.youtube.com/watch?v=juoNbJiZUi0&t=33s)** And that is what I wanna tell you about on this fine morning. Thanks for coming to hang with me. So, my name is Danilo. I work at PostHog, and I make the PostHog Wizard.

**[00:45](https://www.youtube.com/watch?v=juoNbJiZUi0&t=45s)** And the very strange thing that the PostHog Wizard does

**[00:49](https://www.youtube.com/watch?v=juoNbJiZUi0&t=49s)** is it skips two hours of misery that you will never get back in your life, and it hands it back to you as eight minutes of pseudo-entertainment.

**[01:03](https://www.youtube.com/watch?v=juoNbJiZUi0&t=63s)** Now, how do we get away with this? We're talking 15,000 people every single month run this wizard,

**[01:15](https://www.youtube.com/watch?v=juoNbJiZUi0&t=75s)** and in exchange for their trouble, they get a PostHog integration that works and that they actually like.

**[01:23](https://www.youtube.com/watch?v=juoNbJiZUi0&t=83s)** How do we do it? I'm gonna tell you all about it today. And

**[01:29](https://www.youtube.com/watch?v=juoNbJiZUi0&t=89s)** just to underscore the point that this actually works,

**[01:34](https://www.youtube.com/watch?v=juoNbJiZUi0&t=94s)** within the last six hours, we got two

**[01:39](https://www.youtube.com/watch?v=juoNbJiZUi0&t=99s)** unprompted posts on Bluesky and Twitter where people are actually happy. Now, this should be terrifying, right? I got a robot out there, it's writing code for people. What if it's doing a bad job?

**[01:56](https://www.youtube.com/watch?v=juoNbJiZUi0&t=116s)** Well, we learned all the ways that it could do a bad job. I'm gonna tell you the ways that those bad jobs happen. I'm gonna tell you some strategies that you can use

**[02:06](https://www.youtube.com/watch?v=juoNbJiZUi0&t=126s)** so that your autonomous coding agents do the right thing as well. All right. Let's start with the easy one. We got model rot.

**[02:18](https://www.youtube.com/watch?v=juoNbJiZUi0&t=138s)** Now, training a model takes a lot of time, but it's not even the time, it's the, it's the money, right? You're not screwing around as Anthropic training a model on a weekend as a lark, right?

**[02:30](https://www.youtube.com/watch?v=juoNbJiZUi0&t=150s)** This is a serious capital expense. And the trade-off with this is that the models sit there no longer representing reality, right? They are a snapshot of the world and the web as it was, you know, six, eight, 12, 18 months ago, perhaps.

**[02:51](https://www.youtube.com/watch?v=juoNbJiZUi0&t=171s)** Now, this is useful for many things, but if you're a fast-moving software project, and there are loads of fast-moving software projects, the trade-off of this is that the model doesn't know what the hell is going on anymore.

**[03:04](https://www.youtube.com/watch?v=juoNbJiZUi0&t=184s)** So, you gotta deal with model rot. Now, this is fairly straightforward stuff. You've probably dealt with this sort of thing before. Does anyone here have a conviction about how you deal with model rot?

**[03:20](https://www.youtube.com/watch?v=juoNbJiZUi0&t=200s)** Any guesses? I'm see-seeing some shaking heads. What's that? RAG. RAG is good. Yeah. Although I'll tell you what,

**[03:29](https://www.youtube.com/watch?v=juoNbJiZUi0&t=209s)** with the context windows being what they are at this point, you can't beat just shoving a bunch of markdown files into the context and patching the holes. And this is exactly what we do, uh, with the PostHog Wizard, is that we have documentation that is fresh, hot off the presses on posthog.com, and we allow the agent to

**[03:49](https://www.youtube.com/watch?v=juoNbJiZUi0&t=229s)** make a selection. We say, "Hey, what are you doing? What are you integrating right here? What have we detected?" And the agent can use tools to go out, pick from a menu of fresh, hot markdown that it can then just slide right into its context, get the job done, do things correctly.

**[04:08](https://www.youtube.com/watch?v=juoNbJiZUi0&t=248s)** Now, what happened to spur all of this was that a year ago, people started asking their very primitive agents, like, "All right, Cursor, I want you to integrate PostHog for me."

**[04:20](https://www.youtube.com/watch?v=juoNbJiZUi0&t=260s)** And it would do a terrible job, right? It's just, it's making up keys. It is making up patterns. It is inventing APIs that don't exist. And it is, it's not our fault.

**[04:32](https://www.youtube.com/watch?v=juoNbJiZUi0&t=272s)** Like, we didn't do anything, but it was our problem. So figuring out ways that we could serve correct, up-to-date context to the agent so that it would do the correct job is part of how we get people posting happy about what the Wizard did for them.

**[04:51](https://www.youtube.com/watch?v=juoNbJiZUi0&t=291s)** All right. Now, these models, I mean, clearly, they've been scraping every kind of project out there, and I have to guess that not all of them had great architecture, because some of the decisions that these agents make when they're putting a project together

**[05:08](https://www.youtube.com/watch?v=juoNbJiZUi0&t=308s)** are very strange. Uh, and so what do you do? How do you deal with the fact that an agent's conception of how to put something together may be technically, like, workable,

**[05:21](https://www.youtube.com/watch?v=juoNbJiZUi0&t=321s)** but not exactly ideal? Well, me and my homies on the PostHog Wizard team, we maintain a fleet of what we call Model Airplanes, and these are projects that have PostHog implemented in them.

**[05:39](https://www.youtube.com/watch?v=juoNbJiZUi0&t=339s)** They've got them across a bunch of frameworks, a bunch of languages. But what makes it a Model Airplane is that we don't have an entire proper production application going in there.

**[05:50](https://www.youtube.com/watch?v=juoNbJiZUi0&t=350s)** What we have is something much thinner, something that is a simulacrum of a real application. But for example, the auth doesn't work. Or rather, the auth works for anything.

**[06:03](https://www.youtube.com/watch?v=juoNbJiZUi0&t=363s)** You can just put whatever you want in the password field, and you're gonna be able to log in.

**[06:07](https://www.youtube.com/watch?v=juoNbJiZUi0&t=367s)** But the auth is auth-shaped, which means that we can provide these model airplanes to the agent, and then the agent knows, oh, cool. So when auth shows up, this is a great place to put the particular event tracking that one would want to use when they want it to track logins and identity in PostHog.

**[06:27](https://www.youtube.com/watch?v=juoNbJiZUi0&t=387s)** And so through the maintenance of a thing that isn't quite as elaborate as the real production application, which means also, of course, it is more token efficient, what you get is the correct shape of an integration as a pattern that the model and agent are able to complete consistently every time.

**[06:48](https://www.youtube.com/watch?v=juoNbJiZUi0&t=408s)** All right. So in addition to weird architecture, the agent can find a weird path through the problem space, and with fifteen thousand integrations per month, it might find fifteen thousand ways to get a PostHog integration done.

**[07:09](https://www.youtube.com/watch?v=juoNbJiZUi0&t=429s)** And while this would satisfy the requirements of we've automated integration, it would leave us with a very strange support burden because we would have too many different ways that PostHog was set up.

**[07:19](https://www.youtube.com/watch?v=juoNbJiZUi0&t=439s)** It's like, what, what, what the hell is this? How do I make sense of this, right? This would be a problem at scale. This would be some sorcerer's apprentice stuff.

**[07:28](https://www.youtube.com/watch?v=juoNbJiZUi0&t=448s)** So to limit improvisation, what we do is breadcrumb the agent. We don't tell the agent up front exactly what we're gonna do. You know, maybe you've seen this before, even when you're using Claude Code, is that if you tell them exactly where you wanna go, it might make a Claude Code-shaped hole through the first four tasks and

**[07:50](https://www.youtube.com/watch?v=juoNbJiZUi0&t=470s)** then just get really rock polishy with the fifth, right? And this is not what we want for our case. And so one of the things that we do is we start off barely even telling the agent that this is what we're doing.

**[08:03](https://www.youtube.com/watch?v=juoNbJiZUi0&t=483s)** We don't even mention really that we're doing a PostHog integration. We start with something like,

**[08:09](https://www.youtube.com/watch?v=juoNbJiZUi0&t=489s)** where are the files with interesting business value in this project? Can you find something that looks like a login or a, a Stripe interface or something that might indicate someone's about to churn, right?

**[08:24](https://www.youtube.com/watch?v=juoNbJiZUi0&t=504s)** We go looking for the files that would be responsive to impact in somebody's business. And the funny thing is that business stuff casts a huge shadow in code. And so we can very reliably detect this kind of stuff.

**[08:40](https://www.youtube.com/watch?v=juoNbJiZUi0&t=520s)** Now, from there, we say, okay, here are some cool files. What are the interesting events going on in those files? Don't write any code right now. Just like, l- let's think about some cool events that we might wanna sprinkle through here.

**[08:51](https://www.youtube.com/watch?v=juoNbJiZUi0&t=531s)** What might those be? So we make a list of these, and we get the event names, we get the descriptions for those events, and we just tuck them into a little file.

**[08:58](https://www.youtube.com/watch?v=juoNbJiZUi0&t=538s)** And this is the start of things, right? Like, we don't even know where we're going necessarily. And so the next breadcrumb is like, okay, let's start to actually implement PostHog.

**[09:07](https://www.youtube.com/watch?v=juoNbJiZUi0&t=547s)** We now know a bunch of events, and we've really thought carefully about what those events might be. And now we have documentation and everything which we can load, uh, at whim according to the framework and language that we care about here.

**[09:20](https://www.youtube.com/watch?v=juoNbJiZUi0&t=560s)** And so we can reliably go in there and start to make modifications to people's files, and the modifications are, once again, not stupid, um, and, and they're not mad about it.

**[09:31](https://www.youtube.com/watch?v=juoNbJiZUi0&t=571s)** Okay. Now, we can do all of the thoughtful stuff that we can to make the agent successful. But the biggest threat to our agent outcomes is ourselves. We're, we're, we're feeble little beings, and we got a little bit of meat right here locked inside of our heads, and we have a context limit too.

**[09:55](https://www.youtube.com/watch?v=juoNbJiZUi0&t=595s)** We can't really quantify it, and it varies by how long ago we had some coffee and if we had breakfast that morning. Our context is not just limited, but fragmentary.

**[10:06](https://www.youtube.com/watch?v=juoNbJiZUi0&t=606s)** There's stuff that we remember implementing last week, and there's stuff that we forgot from last month. And so we're making changes and we're editing code and we're evolving the stuff that our agent is working around, and sometimes we are dropping things that really matter.

**[10:22](https://www.youtube.com/watch?v=juoNbJiZUi0&t=622s)** And so there is a point where we had an MCP, uh, tool instruction that was contradictory to a different tool. [laughs] And the agent's like, "Man, I don't know what to do here.

**[10:33](https://www.youtube.com/watch?v=juoNbJiZUi0&t=633s)** You're, you're, you're putting me into an impossible spot." Um, we had, um, a situation where we were telling it, "Hey, there's a tool that you definitely need to use to conclude this setup."

**[10:45](https://www.youtube.com/watch?v=juoNbJiZUi0&t=645s)** And the agent's getting there, "All right, cool. Let's, let's use the tool. Wait, the, the MCP does not have a tool by this name." And we're talking, like, hundreds of runs going with this missing tool.

**[10:56](https://www.youtube.com/watch?v=juoNbJiZUi0&t=656s)** And what's going on there? So if we didn't ask, we wouldn't know. And so one of the things that you can do that is really handy and fairly cheap is a little bit of inference time interrogation of what just happened with your agent.

**[11:15](https://www.youtube.com/watch?v=juoNbJiZUi0&t=675s)** So at the end of every run, uh, right at the stop hook, we ask a very simple question. We're doing a little bit of user research, but the user is, in this case, a robot.

**[11:26](https://www.youtube.com/watch?v=juoNbJiZUi0&t=686s)** And we ask the, the robot user, "Hey, what could we have done better to set you up for success in this run?"

**[11:35](https://www.youtube.com/watch?v=juoNbJiZUi0&t=695s)** And then it tells us, and that's how we found out, like, all right, we've [laughs]-- we didn't give you permission to access the tool, and so there was no tool.

**[11:43](https://www.youtube.com/watch?v=juoNbJiZUi0&t=703s)** Hey, you've got these contradictory directives. Um, without this ongoing interrogation, uh... Oh, a, a good one is that we kept giving it instructions for JavaScript, and it was a Python project that it was working in.

**[11:55](https://www.youtube.com/watch?v=juoNbJiZUi0&t=715s)** Um, of course, very, um... Well, not frustrating, but, you know, we would identify it that way. Um, so the human error, big deal. You have to ask to find out.

**[12:07](https://www.youtube.com/watch?v=juoNbJiZUi0&t=727s)** Now- There's also shenanigans that you gotta be concerned about here because running an agent on someone else's machine demands a huge amount of trust, right? We, we, we've got this robot that could do anything potentially, and we don't want to do something, uh, bad or destructive to the user's project.

**[12:27](https://www.youtube.com/watch?v=juoNbJiZUi0&t=747s)** We don't wanna put them in a worse spot. Um, and one of the early versions of our wizards would actually just read .env files, which is necessary to do writes, right?

**[12:40](https://www.youtube.com/watch?v=juoNbJiZUi0&t=760s)** You can't just write blind to a file. It's just one of the mechanics of how, you know, these agents work. But it's also not ideal to be sending people's env contents up to a cloud and just like, "All right.

**[12:52](https://www.youtube.com/watch?v=juoNbJiZUi0&t=772s)** Cool. That's sitting in someone's damn log that you don't know about." Um, so this was obviously bad news. But when you're designing these things, you have fine grain control over tool usage, right?

**[13:03](https://www.youtube.com/watch?v=juoNbJiZUi0&t=783s)** You can decide, all right, these tools are okay, these kinds of reads are okay, these kinds of reads are not okay. So we really locked down what the agent was allowed to do around anything that was an env file.

**[13:17](https://www.youtube.com/watch?v=juoNbJiZUi0&t=797s)** And then we were able to build it a tool that could do two things. It could check the presence of a key. Does this key exist? And it could write to a key a new value.

**[13:32](https://www.youtube.com/watch?v=juoNbJiZUi0&t=812s)** And that was it. There was nothing that was going up in terms of inference for this env file. And so as a result, we were no longer touching this stuff.

**[13:42](https://www.youtube.com/watch?v=juoNbJiZUi0&t=822s)** Uh, but again, man, you, you are setting loose these robots on anybody's computer. You gotta keep an eye on these shenanigans because even if you're g- kind of solving the problem you promised you'd solve, you might be doing it in a way that makes you look like an asshole.

**[14:00](https://www.youtube.com/watch?v=juoNbJiZUi0&t=840s)** All right. Now, this is the big one. This is the weird one. Because our whole careers, we have been rewarded by writing the code. We write the code. We write more, more code.

**[14:15](https://www.youtube.com/watch?v=juoNbJiZUi0&t=855s)** We write the clever code. Oh, I got a structure in here. This thing works. This thing is reliable. This thing is elaborate, but the performance is really good. And, and, we j- man, we just gotta code the shit out of this thing.

**[14:29](https://www.youtube.com/watch?v=juoNbJiZUi0&t=869s)** If we code our way out of this problem, everything's gonna be great. All right?

**[14:33](https://www.youtube.com/watch?v=juoNbJiZUi0&t=873s)** That is not the world that we live in anymore. And a very funny thing about code is that if today you have written some code that you think is good and tomorrow a new model drops, the code that you wrote has the exact same value.

**[14:51](https://www.youtube.com/watch?v=juoNbJiZUi0&t=891s)** If anything, it might be declining a bit, right? Code has always been a depreciating asset. You write it. You might ship it into the world a little bit rotten 'cause it's got some tech debt, and you gotta deal with that at some point.

**[15:05](https://www.youtube.com/watch?v=juoNbJiZUi0&t=905s)** But meanwhile, you shipped on time. You got what you had to do.

**[15:10](https://www.youtube.com/watch?v=juoNbJiZUi0&t=910s)** The wizard that makes everybody so happy is ninety percent markdown files, eight percent tools for delivering and processing markdown files, and then the rest is, like, agent harness stuff, right?

**[15:27](https://www.youtube.com/watch?v=juoNbJiZUi0&t=927s)** Plain text prose is where so much of our value now lives. When you write great prose today, and tomorrow an even better model drops, it's going to be able to take that prose and do even more with it.

**[15:44](https://www.youtube.com/watch?v=juoNbJiZUi0&t=944s)** And so an agent is an octopus, right? It can wriggle. It can squeeze into tight corners. It can maneuver itself around problems. You do not want to overconstrain the agent in its ability to get problems done aside from the shenanigans stuff as we talked about, right?

**[16:03](https://www.youtube.com/watch?v=juoNbJiZUi0&t=963s)** So instead of thinking about, like, "Man, how can I scaffold the hell out of the behavior of this agent?" It's about saying, "How do I step back? How do I give it enough information?

**[16:14](https://www.youtube.com/watch?v=juoNbJiZUi0&t=974s)** And how do I sequence the information that I give it so that it does the thing that I want it to do, and it makes people happy in the process?"

**[16:27](https://www.youtube.com/watch?v=juoNbJiZUi0&t=987s)** So this is what I know from the robot bloodying my nose. I see on my clock here I got a couple minutes left. Does anyone have questions about the strange adventure of building this robot that makes people happy?

**[16:42](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1002s)** Shoot.

**[16:43](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1003s)** Uh, you had on the model airplane section-

**[16:46](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1006s)** Yeah

**[16:46](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1006s)** ... you sort of talked through giving a sort of, like, exemplar for the model is really helpful for it to sort of have imagine and figure out what you want.

**[16:54](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1014s)** Is that distributed in part of the prompt? H-H-How... Basically, how is that structured and provided to the model?

**[16:59](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1019s)** Oh, sure. So the way that we drive context for the wizard is we use skill files that are generated from our context service. And so that context service is gonna take all of those model airplanes, flatten them into a single markdown file, and then include them as a reference in the skill file.

**[17:19](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1039s)** And so we always have access to the full model airplane which the model can grep and otherwise churn through.

**[17:30](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1050s)** Same, um, same thing about the, the airplane model.

**[17:33](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1053s)** Mm-hmm.

**[17:34](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1054s)** Uh, I just, um, how is this going to be different from using a regular skill? Why would you use a model rather than a skill to-

**[17:42](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1062s)** Oh, sure

**[17:42](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1062s)** ... do the same thing?

**[17:44](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1064s)** So yeah. This is just part of the supplemental content that is included in the skill. And so what we found was there was a range of useful input that we can include as part of the skill file.

**[17:56](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1076s)** So we've got documentation, which is plain text prose, but then we also include the model airplane so that it can see the shape of a successful integration, and it references all of that as part of getting the job done.

**[18:08](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1088s)** Yeah. Makes sense.

**[18:09](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1089s)** Yeah. Shoot.

**[18:10](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1090s)** Is the structure building on top of coding agents like Code or is it, like, running independently of that coding agent?

**[18:16](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1096s)** Oh, sure. So this uses the Claude Agent SDK which we then wrap inside of a CLI. And so you just run a single command, and then we give you free inference by logging into PostHog.

**[18:28](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1108s)** So we've got this LLM gateway where we can cover all of the tokens on your behalf, um, which was a whole zoo because sometimes Claude Code would store auth information in a place that we weren't expecting, and then it would just break for people.

**[18:41](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1121s)** Uh, it's, it's early days for doing this as kind of a service. Yeah.

**[18:49](https://www.youtube.com/watch?v=juoNbJiZUi0&t=1129s)** Anything else I can tell you? Well, then I'm gonna scoot out of the next speaker's way. Thank you for hanging out. It's great to see you. Have yourself a great rest of your day. [clapping] [outro music]
