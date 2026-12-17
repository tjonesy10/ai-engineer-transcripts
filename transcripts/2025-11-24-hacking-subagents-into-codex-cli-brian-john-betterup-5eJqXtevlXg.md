---
title: "Hacking Subagents Into Codex CLI — Brian John, Betterup"
video_id: "5eJqXtevlXg"
url: "https://www.youtube.com/watch?v=5eJqXtevlXg"
upload_date: "2025-11-24"
date_precision: "exact"
duration: "13:39"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2207
---

# Hacking Subagents Into Codex CLI — Brian John, Betterup

[Watch on YouTube](https://www.youtube.com/watch?v=5eJqXtevlXg) · uploaded 2025-11-24 · 13:39 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/5eJqXtevlXg-hacking-subagents-into-codex-cli))

## Transcript

**[00:02](https://www.youtube.com/watch?v=5eJqXtevlXg&t=2s)** Hi, everybody. My name is Brian John, and I'm excited today to talk to you about hacking subagents into Codex CLI. So who am I?

**[00:12](https://www.youtube.com/watch?v=5eJqXtevlXg&t=12s)** I'm a principal full stack engineer. My current focus at work is AI enablement for R&D, so think helping our R&D team members get their work done faster and with higher quality using AI.

**[00:25](https://www.youtube.com/watch?v=5eJqXtevlXg&t=25s)** The company I work for is BetterUp. It's an awesome place to work. We've been using AI since the very beginning. I've been there for over eight years now, which is longer than any place I've ever worked before.

**[00:36](https://www.youtube.com/watch?v=5eJqXtevlXg&t=36s)** And our mission is to help people everywhere live their lives with better purpose, clarity, and passion. If that sounds interesting to you, and you work on-- wanna work on cool stuff with LLMs,

**[00:47](https://www.youtube.com/watch?v=5eJqXtevlXg&t=47s)** please hit me up. I'll have my contact info in the last slide.

**[00:52](https://www.youtube.com/watch?v=5eJqXtevlXg&t=52s)** So why would we wanna hack subagents into Codex CLI?

**[00:59](https://www.youtube.com/watch?v=5eJqXtevlXg&t=59s)** Well, I've been using Claude Code as my daily driver since the very beginning.

**[01:04](https://www.youtube.com/watch?v=5eJqXtevlXg&t=64s)** It's a great tool. It's got tons of bells and whistles. It's got great models,

**[01:10](https://www.youtube.com/watch?v=5eJqXtevlXg&t=70s)** and I use subagents all the time. But I don't wanna be locked into one tool, and I really don't wanna be locked into one model family.

**[01:19](https://www.youtube.com/watch?v=5eJqXtevlXg&t=79s)** I wanted to be able to use other tools, particularly Codex CLI, because the models look really good,

**[01:27](https://www.youtube.com/watch?v=5eJqXtevlXg&t=87s)** and I wanna be able to still use subagents with them so that I can use my workflows with other tools.

**[01:35](https://www.youtube.com/watch?v=5eJqXtevlXg&t=95s)** Context management. So as you all know, subagents are amazing for context management. The main agent can give a problem to a subagent. It can go off, do its work, use its tokens, and pass just the answer back to the main agent.

**[01:51](https://www.youtube.com/watch?v=5eJqXtevlXg&t=111s)** And all that context that got used up by the subagent doesn't end up in your main context window, which is incredible. [chuckles]

**[02:01](https://www.youtube.com/watch?v=5eJqXtevlXg&t=121s)** And I don't think I have to say any more about this one. We've all seen this way too many times, and it gets annoying. And I have to give credit where credit is due.

**[02:09](https://www.youtube.com/watch?v=5eJqXtevlXg&t=129s)** This talk by Dex Horthy changed the way that I work with AI.

**[02:16](https://www.youtube.com/watch?v=5eJqXtevlXg&t=136s)** The workflows he proposes here I found to be really effective, especially in working with large code bases. I'd recommend you check out this talk. He's also talking at AI Engineer Code this year, and I recommend you check out that one too, `cause I'm sure it's gonna be great.

**[02:36](https://www.youtube.com/watch?v=5eJqXtevlXg&t=156s)** All right. So let's talk about design. At the end of the day, a subagent is really simple. It's just another instance of the main agent. So our design can also be really simple.

**[02:49](https://www.youtube.com/watch?v=5eJqXtevlXg&t=169s)** In this case, we're gonna have our parent Codex session. We're gonna have it run a script. It's just gonna be a wrapper script that's gonna kinda take care of, like, figuring out what agent to run.

**[03:00](https://www.youtube.com/watch?v=5eJqXtevlXg&t=180s)** It's gonna build the prompt, et cetera. And it's gonna kick off codex exec, so that child Codex is gonna run as the subagent. It's gonna respond to the prompt.

**[03:09](https://www.youtube.com/watch?v=5eJqXtevlXg&t=189s)** It's gonna do its work, and it's gonna write its answer into a file. And then our wrapper script is gonna read that file, and it's gonna print that result to standard out and give it back to the parent Cod- Codex session.

**[03:22](https://www.youtube.com/watch?v=5eJqXtevlXg&t=202s)** Pretty straightforward. Well, this is simple, so it should be easy, right? Well, that's what I thought too. And I started to get all these errors from Codex when I tried it.

**[03:36](https://www.youtube.com/watch?v=5eJqXtevlXg&t=216s)** Codex's sandbox really seems to not wanna let you do this. Now, you can of course run it with dangerously skip permissions or whatever. I don't do that.

**[03:47](https://www.youtube.com/watch?v=5eJqXtevlXg&t=227s)** But to get it to work with a normal set of permissions actually was really, really hard, and I banged my head against the wall a long time trying to get this to work.

**[03:59](https://www.youtube.com/watch?v=5eJqXtevlXg&t=239s)** So figuring out the minimum required permissions is probably the hardest part about this, getting the combination just right. On the parent, you need at least --sandbox workspace-write to be able to run the Codex command.

**[04:12](https://www.youtube.com/watch?v=5eJqXtevlXg&t=252s)** You can always run that dangerously whatever, whatever command if you want. Again, I don't really do that. The child process is a little bit trickier. The sandbox prevents its access to the OpenAI credentials in your home directory since it's outside of the workspace.

**[04:30](https://www.youtube.com/watch?v=5eJqXtevlXg&t=270s)** The... You need at least --sandbox workspace-write again so that it can write the file that the, uh, wrapper script is gonna read. And you need to, to disable this thing called the rollout recorder,

**[04:44](https://www.youtube.com/watch?v=5eJqXtevlXg&t=284s)** which is like a logging thing. The-- Just because the parent sandbox, again, it prevents file system access to any subcommands that are outside of the workspace.

**[05:00](https://www.youtube.com/watch?v=5eJqXtevlXg&t=300s)** All right. Before we go any further, I have to give a quick note about security.

**[05:06](https://www.youtube.com/watch?v=5eJqXtevlXg&t=306s)** Meta recently wrote a great paper called "The Agent's Rule of Two" that I think explains this really, really well. And what it says is there's three things you need to care about with your agent when it comes to security:

**[05:17](https://www.youtube.com/watch?v=5eJqXtevlXg&t=317s)** whether it's processing untrustworthy input, whether it has access to sensitive systems or private data, and whether it can change state or communicate externally.

**[05:27](https://www.youtube.com/watch?v=5eJqXtevlXg&t=327s)** In our case, we're not processing untrustworthy inputs. We do have access to sensitive systems or private data because we're probably working with a proprietary code base.

**[05:39](https://www.youtube.com/watch?v=5eJqXtevlXg&t=339s)** And it can change state, and it also can, can communicate externally. Now, the state that it can change is really kinda dependent on your system. In my case, it's really not very high risk, and the communication it does externally is just to OpenAI's API endpoint.

**[05:56](https://www.youtube.com/watch?v=5eJqXtevlXg&t=356s)** So again, not a major risk, I would say, so that puts us in the lower risk category. But importantly, lower risk does not mean no risk. So your mileage may vary here You need to make your own determination on if this is something you feel comfortable with.

**[06:14](https://www.youtube.com/watch?v=5eJqXtevlXg&t=374s)** And with that, let's move forward. All right, so to get Codex to be able to use subagents with this wrapper script and everything, we have to tell it how to run them.

**[06:26](https://www.youtube.com/watch?v=5eJqXtevlXg&t=386s)** So in our AGENTS.md, we're gonna have just a little bit of information here that tells Codex, "Hey, when I say use the whatever subagent, go and actually, like, run this script and, you know, with these commands or whatever," and that's how you do it.

**[06:47](https://www.youtube.com/watch?v=5eJqXtevlXg&t=407s)** Also, we have to tell it when to run subagents. So that would be, you know, when the user asks or just when you think it'd be helpful. And then we wanna tell it what subagents are available and what they do.

**[07:04](https://www.youtube.com/watch?v=5eJqXtevlXg&t=424s)** All right. With that, let's do a quick demo.

**[07:10](https://www.youtube.com/watch?v=5eJqXtevlXg&t=430s)** I've put together a really quick and small proof of concept repository. It's open source, so you can go and take a look at it yourself. I'll have the URL at the end of the talk.

**[07:21](https://www.youtube.com/watch?v=5eJqXtevlXg&t=441s)** Let's just take a look at what's in here.

**[07:24](https://www.youtube.com/watch?v=5eJqXtevlXg&t=444s)** So first of all, let's take a look at our agents.

**[07:28](https://www.youtube.com/watch?v=5eJqXtevlXg&t=448s)** I just created a couple of toy agents here. Let's go take a look at them. They're defined.

**[07:35](https://www.youtube.com/watch?v=5eJqXtevlXg&t=455s)** You can see here each agent has a name. It also has a reasoning effort. So depending on what kind of work it's doing, you can give it a light, medium, you can give it a high reasoning effort, whatever you think is appropriate.

**[07:49](https://www.youtube.com/watch?v=5eJqXtevlXg&t=469s)** Then you just give it, you know, the prompt for the agent, so very similar to kinda how Claude Code subagents work. In this case, it's just counting words. You know, this other one is a file writer agent.

**[08:00](https://www.youtube.com/watch?v=5eJqXtevlXg&t=480s)** Just gonna take some text and put it in a file. Don't need much reasoning for that.

**[08:07](https://www.youtube.com/watch?v=5eJqXtevlXg&t=487s)** All right. So now let's look at our wrapper script.

**[08:15](https://www.youtube.com/watch?v=5eJqXtevlXg&t=495s)** It's really small, only 72 lines. Basically just takes in the inputs.

**[08:24](https://www.youtube.com/watch?v=5eJqXtevlXg&t=504s)** It's gonna call this AgentExecutor Python class, which I'll show in just a minute, also very small, and it's gonna return that, uh,

**[08:33](https://www.youtube.com/watch?v=5eJqXtevlXg&t=513s)** the agent's output to standard out so that the main agent can see it. Let's look at that AgentExecutor class.

**[08:42](https://www.youtube.com/watch?v=5eJqXtevlXg&t=522s)** Not gonna go through this whole thing. Again, it's pretty small. Basically just kicks off the child subagent with the proper permissions and with the right reasoning effort,

**[08:53](https://www.youtube.com/watch?v=5eJqXtevlXg&t=533s)** and it disables the rollout recorder, all that kind of stuff. Just does all that for you, so pretty handy. One thing that I think I didn't cover, if you look at AGENTS.md,

**[09:05](https://www.youtube.com/watch?v=5eJqXtevlXg&t=545s)** is, it's kind of important here, is this part. So when we're telling Codex how to invoke the subagent, we're gonna have it write the agent name to a file, we're gonna have it write the user's query to a file, and then we're gonna have it run this command.

**[09:22](https://www.youtube.com/watch?v=5eJqXtevlXg&t=562s)** You know, another alternative to this would be to actually pass the agent name and the query as command arguments. The reason why we don't wanna do that is because of Codex's permissioning system.

**[09:36](https://www.youtube.com/watch?v=5eJqXtevlXg&t=576s)** As long as the command looks exactly the same,

**[09:39](https://www.youtube.com/watch?v=5eJqXtevlXg&t=579s)** you only have to grant permission once. But if you have different arguments to the command, you have to approve it every time.

**[09:48](https://www.youtube.com/watch?v=5eJqXtevlXg&t=588s)** So it gets really annoying if you have to approve every time the C- Codex wants to call a subagent.

**[09:57](https://www.youtube.com/watch?v=5eJqXtevlXg&t=597s)** So in this case, we make the command look exactly the same. Codex is just gonna run it.

**[10:03](https://www.youtube.com/watch?v=5eJqXtevlXg&t=603s)** Now, if you run, again, with dangerously skip permissions or whatever, you don't have to worry about this.

**[10:09](https://www.youtube.com/watch?v=5eJqXtevlXg&t=609s)** But all right, let's go in. Oh, then we've got this also is wrapper script around Codex, so let's take a look at that real quick. Super simple. Uh, what it does is it takes the Codex home files from your home directory, it's gonna sync them into a subdirectory so it has access to them, and it's gonna set

**[10:25](https://www.youtube.com/watch?v=5eJqXtevlXg&t=625s)** CODEX_HOME to that directory, then it's just gonna launch Codex. In this case, I'm launching it in --full-auto mode, which is just, like, shorthand for workspace-write plus, I think, approval on a request or something like that.

**[10:37](https://www.youtube.com/watch?v=5eJqXtevlXg&t=637s)** I can't remember which one. Um, but pretty straightforward. Not much going on here. Really not much code.

**[10:45](https://www.youtube.com/watch?v=5eJqXtevlXg&t=645s)** All right, let's go ahead and launch this.

**[10:50](https://www.youtube.com/watch?v=5eJqXtevlXg&t=650s)** Okay. Now let's just give it just a quick

**[10:55](https://www.youtube.com/watch?v=5eJqXtevlXg&t=655s)** query. I'm gonna tell it to use its word counter subagent,

**[10:59](https://www.youtube.com/watch?v=5eJqXtevlXg&t=659s)** have it go off and do that. You're gonna see it

**[11:06](https://www.youtube.com/watch?v=5eJqXtevlXg&t=666s)** figure out that it needs to run this AgentExec. It's gonna go ahead and put the name of the agent in a file, it's gonna put the query in a file, then it's gonna ask me for permissions to run it, and it's really important here that I say yes and don't ask again for this command.

**[11:20](https://www.youtube.com/watch?v=5eJqXtevlXg&t=680s)** That way, it's not gonna ask me every time it has to run a subagent.

**[11:26](https://www.youtube.com/watch?v=5eJqXtevlXg&t=686s)** You'll notice that it's running everything in serial here. Codex does not have the ability to run things asynchronously like Claude does, so this is slower. And Codex in general, if you've used it, I think you'd find it's slower overall than Ch- than Claude Code, but I think that's really kind of intentional.

**[11:47](https://www.youtube.com/watch?v=5eJqXtevlXg&t=707s)** Seems like Codex is really kind of meant to be more of, like, a hands-off unattended type of a tool versus Claude Code is meant to be more kind of iterative.

**[11:56](https://www.youtube.com/watch?v=5eJqXtevlXg&t=716s)** And so, you know, I think that's actually okay. I found this okay for me the way that I've used Codex. All right. So we can see we got that result back, printed to standard out here, and then

**[12:09](https://www.youtube.com/watch?v=5eJqXtevlXg&t=729s)** Codex just gave us back the answer. So let's just do one more with this file writer subagent.

**[12:18](https://www.youtube.com/watch?v=5eJqXtevlXg&t=738s)** Again, it's gonna do the same thing. It's gonna write that agent name into a file. It's gonna write the query into a file. Then it's gonna call that same command.

**[12:29](https://www.youtube.com/watch?v=5eJqXtevlXg&t=749s)** It will not ask for permissions this time.

**[12:34](https://www.youtube.com/watch?v=5eJqXtevlXg&t=754s)** Oh, and we're using the timeout 600 here because some of these agents can actually take a long time to run. If you're having to do a big task that's gonna have it look across a whole code base and you have a large code base, it can take up to 10 minutes.

**[12:48](https://www.youtube.com/watch?v=5eJqXtevlXg&t=768s)** I've actually seen them take longer, up to 20 minutes sometimes, so you might even want a longer timeout here. This is what I've set for this example. In this case, this is a pretty easy one, so it only took about 40 seconds.

**[13:01](https://www.youtube.com/watch?v=5eJqXtevlXg&t=781s)** All right, so it wrote the file. Just go ahead and verify that.

**[13:06](https://www.youtube.com/watch?v=5eJqXtevlXg&t=786s)** All right. All right. That's all I have. The-- You can find the code at that URL.

**[13:14](https://www.youtube.com/watch?v=5eJqXtevlXg&t=794s)** You can find BetterUp at betterup.com. If you have any questions for me, you can use my email address, or you can DM me on X. I don't post anything on X, so really no reason to follow me, but go ahead if you want.

**[13:28](https://www.youtube.com/watch?v=5eJqXtevlXg&t=808s)** And I hope this was helpful for you. And again, if BetterUp sounds like an interesting place to you, please hit me up. Have a great day.
