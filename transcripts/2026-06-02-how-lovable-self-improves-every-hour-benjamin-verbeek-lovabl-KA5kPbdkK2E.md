---
title: "How Lovable self-improves every hour — Benjamin Verbeek, Lovable"
video_id: "KA5kPbdkK2E"
url: "https://www.youtube.com/watch?v=KA5kPbdkK2E"
upload_date: "2026-06-02"
date_precision: "exact"
duration: "19:05"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3453
---

# How Lovable self-improves every hour — Benjamin Verbeek, Lovable

[Watch on YouTube](https://www.youtube.com/watch?v=KA5kPbdkK2E) · uploaded 2026-06-02 · 19:05 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/KA5kPbdkK2E-lovable-self-improves-every-hour))

## Transcript

**[00:00](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=0s)** [upbeat music] All right.

**[00:17](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=17s)** Let's get this party started. Do we have any Lovable users in here?

**[00:23](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=23s)** Good, good. A few. Very nice. Uh, warm welcome to, to this talk on how Lovable is improving every hour, including this hour as I'm speaking. Uh, I'm Benjamin Verbeek.

**[00:34](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=34s)** I'm a member of technical staff of Lovable. It's so amazing that we are filling up this bonus room. I think we're around three times as many people as would have fit in the original, so thanks to the organizers.

**[00:44](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=44s)** Um, this is my background. I used to work with satellites, particle physics, and fusion reactors, so I have a physics background. And today, I'm working at Lovable and working towards what is maybe the holy grail of AI engineering right now, which is continuous learning at scale.

**[01:03](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=63s)** How do we learn from mistakes? So we've probably all experienced working with an agent and having the feeling, "Why do I have to explain the same thing over and over again?"

**[01:14](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=74s)** This is what we want to avoid. We want to have a mistake happen once and then never again. So we need to learn from that. And in this talk, I want to share two ways how we are working towards this goal at Lovable.

**[01:28](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=88s)** This is a Lovable interface. Uh, we were actually one of the first-- uh, I think we coined the term vibe coding, so coding without actually looking at code. So you have a chat interface where you describe what you want to happen, and you have a modal sandbox, for example, where you can see directly what you- you're creating.

**[01:49](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=109s)** And I think in many ways, this is the way we should be building software. The code was always just an annoying technical layer in between to create what we wanted.

**[01:59](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=119s)** But ideally, you just say what you want, you see it, you test it, and you ship it.

**[02:05](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=125s)** We have some nice benefits with the Lovable platform, which is that people stick to one project for quite a long time. This chat can go on forever, essentially, and people have, like, this one artifact that they are really passionate about and they want to ship.

**[02:20](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=140s)** So we can learn a lot about this one thing versus, for example, a, a chat agent where you have very, very short conversations. We can actually get to know the user in quite detail.

**[02:36](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=156s)** Another exciting thing is that we're building for the ninety-nine percent who can't code. So probably not the people in this room, actually. There are still quite a lot of people, evidently, who use our product, but we are trying to unlock software creation for everyone.

**[02:48](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=168s)** In the future, you will not have to look at code to be able to create software. I think that is the world we all wanna move towards, and we are trying to do that right now.

**[02:56](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=176s)** And in many ways, this is like, uh, building for the future, I think. So a reason that startups succeed with new technology is that they are a bit naive, and they don't really think about all the issues that can happen.

**[03:11](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=191s)** They don't think too much about all the details and implementation. They just go until it works. This is how I like to see our users. They just go until it works, and they're not sort of held back by old paradigms.

**[03:24](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=204s)** This is a wonderful group of people to, to build for, um, and it's scaled quite rapidly. Uh, I joined Lovable around a year ago. At the time, we had a few thousand users.

**[03:36](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=216s)** Now we're creating over two hundred thousand projects per day. That's a significant percentage of all internet websites being created on Lovable. And that scaling journey has been incredibly fun.

**[03:46](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=226s)** We can do so many cool things now, like the things I will talk about in this talk. Uh, it's also very hard. My first day, GitHub banned us because we were creating too many repos.

**[03:55](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=235s)** And we've taken down a number of cloud providers along the way.

**[04:00](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=240s)** How do we succeed with AI? Um, I like to think about it in this way. Technical personas generally have this amazing moment with AI where they are just building and building.

**[04:09](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=249s)** You're accelerating ten times, a hundred times faster than you used to. But sometimes we hit some friction points, this yellow part, and you have to intervene or, like, prompt a bit harder.

**[04:18](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=258s)** And sometimes you even get stuck. Maybe you have to manually go in and change a config somewhere. You need to really do a lot of manual work, change a setting, add an env var, API key, et cetera.

**[04:29](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=269s)** And then you move on, and you really get the good parts of AI, and you can work past the bad parts. You're still annoyed by it, but you can work past it.

**[04:38](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=278s)** A non-technical persona is not really like this. They might prompt their way past the first friction, but as soon as this technical block happens, they generally walk away, and they give up, and they've actually still never experienced successful AI.

**[04:53](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=293s)** This is what we need to minimize. We can never get stuck to a point where a non-technical user cannot get pa-- ca-get past it. And this is a very exciting problem to work on.

**[05:04](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=304s)** Luckily, uh, models are getting better, and the requirements of these people is, uh, generally to a point where we can achieve them. But for the past year, we have been working on making sure none of these red bars happen.

**[05:17](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=317s)** People can never get stuck. How do we do that?

**[05:22](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=322s)** First of all, we want to define, like, what does it mean to be stuck? We probably want to find those cases and then learn from them. So one clear signal of someone being stuck is that they ask for the same thing more than once.

**[05:35](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=335s)** Probably stuck or it didn't work as smoothly as they could. Maybe they're complaining about how something was implemented or that it failed very explicitly, or they gave up on a session that they would otherwise have continued.

**[05:46](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=346s)** And we can have a LLM judge that is just looking at sessions and trying to look for these situations, and they can flag it and say, "Hey, I think this user is stuck."

**[05:57](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=357s)** I want to split being stuck into two different ways. Uh, you can be stuck in a way where it's possible to solve. This is maybe the yellow part that I showed.

**[06:04](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=364s)** And you can get past it with the right prompting. Some users are more willing to go-- put in that effort and get past that point. Uh, others will give up.

**[06:12](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=372s)** But it is possible to solve with the current structure of our product. And then there are tasks that are not solvable, even if you say all the right things.

**[06:21](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=381s)** Maybe we're just not supporting it for some reason.

**[06:24](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=384s)** Um, and there, there are two classes. There's the things that are just dumb that we don't support. Maybe it's a bug, maybe it's a very, very simple thing we could add to the product.

**[06:33](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=393s)** Uh, and then there are the actual hard things that would take, like, weeks of engineering, AI-assisted engineering effort.

**[06:42](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=402s)** These first two things we should be able to improve on very rapidly, I think. There's no excuse to not improve on these things. If it is solvable, then it should work for everyone.

**[06:50](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=410s)** And if it is just easy to do, we should just ship it. So how do we do that?

**[06:56](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=416s)** Um, some of you might have heard of Stack Overflow, this very, very ancient thing. We had an idea to build a Stack Overflow for Lovable. So we basically learn from-- whenever someone is stuck and has an issue, we try to figure out a solution and give that to the agent.

**[07:15](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=435s)** It could look something like this. Um, I'm complaining to the agent about my website being laggy when I scroll. It's bad performance. Uh, maybe I'm not stuck yet. This is just me complaining about something and giving it a new task.

**[07:28](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=448s)** The agent probably replies something like, "I fixed it. Maybe I quantised animations to make it more performant."

**[07:35](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=455s)** And it was like, "The agent has failed, uh, and it actually made things worse. Now the website is jumpy and laggy. Terrible." Okay, this is a clear case of someone being stuck.

**[07:45](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=465s)** They ask the same thing again. They probably want it-- want the agent to try again, and they're complaining about an implementation that didn't do what they wanted.

**[07:55](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=475s)** This might repeat for a while, where they keep iterating several times. Some people give up at this stage, but at least some people will continue.

**[08:06](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=486s)** And eventually, the agent might find the true solution, which in this case happened to be that the overlay text had individual gradients, which made the animation super low performing.

**[08:16](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=496s)** And now we see that isStuck changes back to false. It succeeded. So this we can flag. We can notice whenever it went from being stuck to not being stuck, and ideally not because the, the user gave up.

**[08:29](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=509s)** This we can flag, and now we have a high signal sample of a problem that was high friction or not solved that was solved. So we have gotten the solution right here.

**[08:40](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=520s)** And the question we just ask is, what should we have injected at the start of this query to jump straight into the solution so the next user does not experience this friction?

**[08:50](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=530s)** What we do is we create a new Lovable Stack Overflow knowledge entry. And in general, we actually do some clustering in-- at this step, where we look for similar issues, we look for what is the actual information we should give, so that it's not overfitting to the specific issue.

**[09:06](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=546s)** We don't want like a million, uh, overflow pages, Stack Overflow pages that are all talking about, "If you get this exact prompt, then you should do this exact thing."

**[09:15](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=555s)** It's not very helpful. We do some clustering,

**[09:18](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=558s)** and then we have an external reviewer, uh, generally an agent, and then maybe in some cases, we have a human if we are uncertain. But in most cases, it's actually just an agent that generates and runs a quick eval on this and sees if this-- did this resolve, uh, the specific examples that we had in this set.

**[09:37](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=577s)** From that, we get a full bank of Lovable Stack Overflow problems and solutions that's being continually updated.

**[09:46](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=586s)** Whenever the model is working, we have a lightweight model that tries to inject that context when needed. If it detects there is an issue and there is an answer, it injects that context into the main agent.

**[09:57](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=597s)** And sometimes it detects that I should inject this, but we inject a blank, so we don't actually send anything for a small sample of use cases.

**[10:05](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=605s)** And this allows us to, with very high signal review, whether this, uh, solution was actually useful in production. And we rate it. We compare the, the group of projects where it was injected and where we-- it, it could have been injected, but it wasn't.

**[10:19](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=619s)** And we say, which of these projects were actually more successful overall? If it was more successful, then we show it more, and if it was less successful, we should show it less.

**[10:27](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=627s)** And this loop is incredibly important. I cannot emphasize enough how important this step is because things are moving around this set of knowledge all the time. It gets stale whenever a new model is released.

**[10:38](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=638s)** It gets stale whenever we change features. It gets stale incredibly quickly. So very often we have to rebalance this, but we also have to throw away a lot of this context.

**[10:49](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=649s)** And this allows us to really be at the frontier of what is solvable right now, but not have a lot of old deprecated knowledge that is giving context rot, um, and also in many cases just hampering the actual, uh, agent.

**[11:05](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=665s)** And this is working at scale. Uh, this is very, very early data, actually. We're, we're doing quite a lot better now. Um, but the number of messages with fix intent or people being stuck is dropping significantly, and we have also a significant number of people that deploy more.

**[11:19](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=679s)** This is one of our key metrics that they actually finish a project. This is a very, very strong signal that it has worked all the way through. They've never gotten stuck so bad that they give it, given up and abandon their project completely.

**[11:34](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=694s)** Um, we also do internal ranking with this, so it's really interesting to see how models perform on this set of problems that we have collected. And with the Stack Overflow information, uh, all models in the top of our ranking use this information.

**[11:50](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=710s)** There's a few hidden entries here, which I unfortunately cannot talk about. Um, but it really, really makes a significant boost in our internal ratings.

**[12:00](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=720s)** And then there's a second set of, uh, being stuck, which is, uh, when it's not actually solvable with the current setup. Maybe there's a bug in our product, um- But in these cases, we think it should be easy in principle.

**[12:15](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=735s)** And what happens if you think something should be possible, but it just doesn't work? You feel significant frustration.

**[12:24](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=744s)** And what would humans do if this happened? Well, if you were given a task and you just don't have the tools to do it, you would probably complain to your boss or go venting in Slack.

**[12:33](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=753s)** So we thought, why not do exactly that, but for the agent? [laughs]

**[12:38](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=758s)** So we basically are asking Lovable, "How are you doing? Can we help you in any way?" And we gave it an outlet to let out its frustrations.

**[12:47](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=767s)** So we asked ourselves, what if we could, uh, let the Lovable agent give direct feedback to its creators? This sounds very scary, I have to say, and it sounds like an absolute insane idea.

**[12:56](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=776s)** Um, what's even more crazy is that it's kind of working.

**[13:01](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=781s)** This kind of detecting issues is something I've heard during this conference, but also a few other times, where you might have an external reviewer looking at the conversation and asking, "What could have been done better to reduce friction?"

**[13:12](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=792s)** One problem with that is that you get a pretty low signal-to-noise ratio because you're basically forcing an answer on every iteration, and the reality is that most iterations actually just work pretty well, and you will overfit to noise.

**[13:27](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=807s)** In this case, it's prompted to only send feedback if it is really frustrated, and you can tune that balance until you get a lot of signal.

**[13:36](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=816s)** So we gave our agent a vent tool, a way to complain to its creators. Um, it looks something like this. It's a vent/send feedback tool. You should use this when tooling docs or platform behavior materially slows or degrades your work, for example, missing or unsuitable tools, unclear tool names, parameters or schemas that are not matching what you

**[13:57](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=837s)** were expecting, confusing or conflicting docs or instructions, broken or unexpected platform behavior, repeated failed attempts at causing, uh, caused by environment limitations. So basically, a list of all the things we think we sh- we should be able to solve and that we hope is not an issue, but if it is, please tell us.

**[14:16](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=856s)** And our users generally don't know what the cause of a problem is. When I'm using Lovable and I get stuck, I generally don't know, but the agent actually has a lot more context.

**[14:25](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=865s)** It has literally been working on the issue, sometimes several turns, and it generally has a lot of context on this problem.

**[14:34](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=874s)** So it can look something like this. [laughs] It actually gets sent directly to our Slack, and the agent says something like, "I'm so annoyed at Framer Motion's TypeScript types for, uh, generating," I think this is a cubic Bézier.

**[14:48](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=888s)** "I just wanna be able to send a list of four numbers. That should be fine. That's all I'm sending. I don't need all this casting gymnastics." Now we can ask ourselves, is this a relevant vent or not?

**[14:59](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=899s)** Um, but in this case, it, it probably just was not relevant for, uh, its use case, and we could have simplified things a lot.

**[15:07](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=907s)** Another benefit of this setup is that it's very easy to understand as a human. It's very relatable that you're complaining about your workflow, and that means that engineers sort of already have all this implicit context on how to alleviate the issue.

**[15:22](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=922s)** Another problem that got reported by the agent was, uh, our copy tool was struggling with certain file names. It couldn't copy it to, uh, another place where we store, store documents, and we were so confused by this.

**[15:36](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=936s)** Like, we checked the tool. It's working. Um, we didn't even know that this tool was failing so regularly until the agent told us. And it said, whenever there's a space, a raw space in the file name, it's failing to copy,

**[15:49](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=949s)** and we got like twenty complaints about this in the first hour of launching this tool, which is crazy. It turns out that, uh, there was an error where it could not copy files with a space in their name.

**[16:02](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=962s)** We fixed it, and we told it, whenever there's a space, just replace it with an underscore, and we kept getting the reports. And then we realized that when you screenshot something in WhatsApp or on Mac, it en- it enters a non-breaking space, which we did not replace in our regex.

**[16:17](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=977s)** And it kept, kept complaining for various other special characters until we did solve it properly, and now this issue never happens again.

**[16:25](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=985s)** I think this is an, a prime example of something that's pretty hard to detect in other ways. You can see the tool failure, but this is just a such a clear case of how to fix it, and we just do it.

**[16:35](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=995s)** I will skip this one. Um, it's essentially this is the flow. The agent experienced an issue. It uses the vent tool. It's sent straight to Slack.

**[16:44](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=1004s)** At first, I was very uncertain if this would work, and I didn't wanna spam, spam us. It was like a closed-down channel. I didn't invite so many people. Our head of product was very excited to see this.

**[16:54](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=1014s)** Uh, he was reading every single message. Now it's a bit more balanced, and we actually have an agent that's monitoring, removing duplicates, and investigating and creating a PR for all these issues all the time.

**[17:07](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=1027s)** And we're still at the point where devs are reviewing and then, in many cases, actually merging this to prod.

**[17:14](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=1034s)** This is the number of vents over time. Uh, do we have any guesses what these spikes are? Why do we see spikes in the number of vents caused per time?

**[17:23](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=1043s)** Server went down. Server went down. It's an incident, yes. Something broke in the platform. At some point, our sandboxes broke. At some point, something else broke, and the agent is very upset about this. [laughs]

**[17:34](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=1054s)** It's complaining a lot. So it turned out that this was actually a prime place to notice when our product was having an incident, and it actually gave a pretty good sense for what the problem was.

**[17:44](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=1064s)** It was complaining about the right things in general.

**[17:47](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=1067s)** Um, very brief. I'll keep this brief. Um, you get the strong model intelligence versus an external reviewer. You generally don't want top frontier-level intelligence to look through a lot of context, but if it's inline, it's very, very cheap comparatively.

**[18:04](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=1084s)** Um, this was an example where the agent was actually giving meta feedback on the venting tool. It said, "It's too easy to send feedback, and I can't pull it back."

**[18:11](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=1091s)** It was being ashamed of what it had sent to Slack.

**[18:14](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=1094s)** Um, and it's actually the case now that I just get, uh, review requests on my phone from this automation to, "Hey, review this PR that was completely automated." I look through it quickly, and we can merge it.

**[18:27](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=1107s)** And we're continuing to work to close this loop of detecting a shortcoming, merging a fix, and then continuously review and eval that. And if you think this is exciting, uh, you should join us and help us close this loop and fully automate, uh, continual improvements.

**[18:43](https://www.youtube.com/watch?v=KA5kPbdkK2E&t=1123s)** Thanks for listening. [audience applauds] [upbeat music]
