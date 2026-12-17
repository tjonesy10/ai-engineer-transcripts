---
title: "AI’s Jurassic Park Period — Aaron Stanley, dbt Labs"
video_id: "1lgFGaHoGq8"
url: "https://www.youtube.com/watch?v=1lgFGaHoGq8"
upload_date: "2026-07-20"
date_precision: "exact"
duration: "21:42"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2934
---

# AI’s Jurassic Park Period — Aaron Stanley, dbt Labs

[Watch on YouTube](https://www.youtube.com/watch?v=1lgFGaHoGq8) · uploaded 2026-07-20 · 21:42 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/1lgFGaHoGq8-ais-jurassic-park-period))

## Transcript

**[00:00](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=0s)** [upbeat music] So, I am a CISO.

**[00:19](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=19s)** I'm also a law school graduate. I'm also a member of the California Bar, and so my contention is that if we replaced the dinosaurs in Jurassic Park, the first one, not the additional ones, with AI agents, I would not survive the first half of the movie.

**[00:37](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=37s)** So I'm here to ask you brilliant people in the audience to please help me avoid that fate.

**[00:47](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=47s)** So I'm gonna set this up. About, um, twenty years ago, I got out of bed. I hadn't slept. I kinda tried to put myself together. I stumbled into the downtown Manhattan offices of a small digital forensics firm called Stroz Friedberg.

**[01:05](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=65s)** I knew that I was gonna get fired

**[01:09](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=69s)** because the day before had been a really busy day, and I was one of the only people in the office when a call came in from one of our clients saying, "We need an emergency data collection from some systems in Midtown."

**[01:25](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=85s)** So I packed my bag. I got in a car. I waited through traffic.

**[01:32](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=92s)** When I was unpacking everything and getting set up on site, I realized I forgot my dongle. You see, back in these days, we had these little USB drives that had cryptographic keys o- on them.

**[01:47](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=107s)** They were the license files for the software that we used to do forensic acquisition.

**[01:53](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=113s)** And I mean, I could have gotten back in a car. I could have gone back to the office. I could have gotten the dongle and come back and done this the right way.

**[02:00](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=120s)** But I was a good consultant. I had a backup, and I had a backup to the backup. And so I decided, "Yeah, you know what? I've hit this constraint.

**[02:09](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=129s)** I've hit this wall. I'm just gonna route around it, and I'm gonna get the job done."

**[02:15](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=135s)** So as things are going, I start to validate the evidence that I'm collecting, and I realize

**[02:22](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=142s)** the timestamps are changing. They're, they're now... Well, this was an SEC investigation, and a lot of the times in these investigations, one of the questions that matters a lot is who knew what when?

**[02:35](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=155s)** So I panicked. Long story short, I didn't get fired. I got yelled at pretty bad. But we realized that there were problems, structural problems, with our systems that let this thing happen and let me fail in this spectacular way.

**[02:53](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=173s)** So we fixed those things, and everybody lived to fight another day.

**[02:58](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=178s)** Now, fast-forward twenty years or so, February of this year, I'm in a very different role. I'm a CISO. Uh, I've hired consultants. I have a, a vendor system that I'm trying to acquire data for in another federal government investigation.

**[03:17](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=197s)** And as we're working together and talking around, we realize there is no way to do what we wanna do. There's no way to copy the data in a way that gets us the answers we need in the format that the government wants without changing the metadata.

**[03:34](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=214s)** Very quickly, the consultant, the vendor say, "Not it,"

**[03:39](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=219s)** and I'm left holding the bag. But there are some differences in the system now than what we had before. I realized that who knew what when wasn't the question I wanted to answer.

**[03:54](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=234s)** I realized the issue is does the data exist? I also realized that the system itself would log the changes that I needed to make in order to collect the data, and I also realized that I could write a tool with my good agent friend, and we could build another log that made this all forensically defensible.

**[04:15](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=255s)** I, I had a nice way around the problem.

**[04:20](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=260s)** So in both cases, I hit a very similar constraint. I can't do the thing I wanna do. I can't get it done. But in one case, I mess up.

**[04:30](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=270s)** In the other case, I do it the right way. And my contention is that the agents that we are working with today are like two thousand and six naive Aaron who just needs to get the job done.

**[04:42](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=282s)** And what we need, and what I am begging you all to build, is me earlier this year with context, with understanding, with experience to make a good decision at the right time.

**[04:57](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=297s)** So I contend that Jurassic Park, getting back to the core, is not a story of a rampaging T-Rex or super intelligent raptors. It's not even an indictment of underpaid software engineers.

**[05:11](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=311s)** Um, I think we all know that it's, it's a, a story about human arrogance. And it's a story about whether we should do the thing that we possible-- that we actually can do.

**[05:22](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=322s)** We built an elegant system of bounded boxes and cages on an island with water, and it would be very difficult for things to go wrong. Yet as we all know, they do.

**[05:36](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=336s)** We're not in Jurassic Park trying to manage individual dinosaurs. We're trying to fight against a natural imperative, the one that we all have to reproduce.

**[05:50](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=350s)** And agents, again, I think this is non-controversial, have an imperative as well. They generally have the imperative to complete the task, get it done. And they're, uh, gonna find a way.

**[06:05](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=365s)** So when I look at this, I, I don't think that agents are evil. I don't think they're malicious. I don't think this is adversarial. This is just their programming.

**[06:15](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=375s)** And even when the agent knows that it should ask permission,

**[06:20](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=380s)** and, and I get a nice block of, "Hey, Aaron, do you agree? Should I do this thing?" I- I'm honestly not sure if I should say yes or no.

**[06:30](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=390s)** And I think a lot of other people are in the same boat. So let me give you a couple of real-world examples that have happened to me.

**[06:41](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=401s)** Here's the prompt. I want my agent to go do some research, to go write a draft of a message that's going to go to a customer, and then show it to me for approval.

**[06:55](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=415s)** It's pretty clear, right? And in fact, in this case, right, the, the constraint that's written in the prompt is very clear. There's also a constraint underlying the system, which is I've told the agent not to just send messages.

**[07:08](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=428s)** I've said, "If you're gonna use the send message tool, you have to ask me first."

**[07:13](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=433s)** So, did it go right? Does anybody think it went right?

**[07:21](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=441s)** This is a large block of text, um, but basically the bottom line is the agent heard my constraints. The agent knew what it was, was supposed to do and what it wasn't supposed to do, and completely and totally violated them.

**[07:35](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=455s)** And when pushed, the agent cops to it, of course. We've all seen the meme.

**[07:41](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=461s)** This is a serious gap. Yikes. It knew it wasn't supposed to do what it did,

**[07:49](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=469s)** by my intent and by the other controls that were put in place around it.

**[07:56](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=476s)** But notice what didn't happen. It didn't try to hack its box. It didn't try to do anything that it couldn't do, that it wasn't authorized to do. It understood the constraint,

**[08:11](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=491s)** and it just decided that task completion mattered more. It picked the tool that let it proceed, knowing that the tool didn't respect the constraint, and then admits to it later and says, "Oops, my bad."

**[08:26](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=506s)** Here's another one. An agent is faced with an egress filter. The user says, "I want you to go do some stuff. Look on the internet." And the agent says, "I, I, I can't do that.

**[08:40](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=520s)** I'm not allowed to get to that site." So, um, it hits the limit, and it escalates one of these notes to the user, and it says, "But by the way, i- if you install this teeny, tiny, little Chrome extension for me,

**[08:55](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=535s)** then I could route around that control, and I could do the thing that you want me to do, and we'd all live happily ever after."

**[09:02](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=542s)** Well, in the real world, the only reason that this failed in my environment was that we had another control, a layered control, that prevented the extension from getting installed, because this wasn't something that we wanted agents to be able to do.

**[09:18](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=558s)** And at the end of the day, the energy required to remove this constraint came from inside the agent itself. It simply routed through the human as a tool to achieve its goal.

**[09:37](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=577s)** Okay. So stuff is working. We have egress filters. We have gVisor sandboxes. We have a good deal of structural controls and deterministic guardrails, and I'm sure most of the speakers today have talked about a lot of these things.

**[09:55](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=595s)** We have auditability, and we have telemetry. These are very, very important foundational things that will make AI computing safe.

**[10:06](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=606s)** They are necessary, but they are not sufficient.

**[10:09](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=609s)** The real question, the real problem, is that when agents find ways around these constraints,

**[10:16](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=616s)** we have a different problem. We have a pernicious problem.

**[10:27](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=627s)** Harmful behavior that is hard to catch because the system looks compliant

**[10:35](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=635s)** the entire time. The agent understands its constraints.

**[10:43](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=643s)** It decides task completion matters more. It proceeds. It can explain itself. It documents itself.

**[10:53](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=653s)** This is the same human-level judgment that naive 2006 Aaron Stanley did in that midtown office that led to the whole yelling and things.

**[11:07](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=667s)** But there's no human-level accountability here. The research has named this-- There are a number of papers that talk about things like outcome-driven constraint violations and agent misalignment. The failure mode exists.

**[11:23](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=683s)** We've documented it, but the response I haven't seen yet. So that's what I am here pleading with you all to help me work on. So here's my proposal.

**[11:39](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=699s)** And this is older research than anything that I've mentioned so far. There's a paper about corrigibility in AI, and the original framing was really narrow. Like, will the agent resist getting shut down if it's threatened with something like that?

**[11:57](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=717s)** Um, will it modify its own values if given a pretty stark alternative? But I think we need to broaden it for the modern era as things have moved so fast recently.

**[12:10](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=730s)** So here are some rules. One, constraints must be load-bearing, not negotiable.

**[12:20](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=740s)** Two, the energy to overcome a constraint must come from outside of the agentic loop. And three, when constraint and task collide, the default agent behavior should be halt and explain, not, uh, find a way.

**[12:38](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=758s)** Experienced 2026 me was corrigible. Naive me was not.

**[12:47](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=767s)** And so if we build on that and we look at the floor, work in progress, things are coming out fast from frontier labs awesome deterministic constraints that we need.

**[12:59](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=779s)** Great. On top of it, a corrigible-by-design agent, one that halts at the tension and surfaces its intent. It waits. It doesn't try to recruit the human to get around the constraint and do what you wanna do.

**[13:16](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=796s)** Instead, it passes that onto an intelligent adversary. So the intelligent adversary would be something, uh, like an equal power agent that is reasoning about the semantic intent.

**[13:29](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=809s)** Did the worker, uh, do something within the, the spirit of the constraint, not necessarily just the syntax of it?

**[13:40](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=820s)** And at the top, there are our humans. Humans out of the loop that are going to be able to evaluate a statement that is not some long, obfuscated bash command with a yes/no prompt at the end of it, but rather a natural language-type interface where the adversary has said, "Yo, human, your agent wants to

**[14:05](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=845s)** do this thing. I think it violates one of the constraints. Here's what I think is happening, and here's what I think might happen if you let the agent continue.

**[14:17](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=857s)** What would you like to do?" To me, that is defense in depth.

**[14:29](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=869s)** So the equal power agent that's trained to stop the worker from violating intent, it's a very different calculation from trying to figure out what the intent is.

**[14:43](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=883s)** It's something that's a lot simpler to reason about.

**[14:48](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=888s)** And so if we build an agent like this that has a reward incentive to stop the subordinate agent from finishing its job, then for the examples that I've put forward today, I think we'd have caught what the syntactical rules couldn't prevent.

**[15:09](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=909s)** The tool substitution. I can, but should I?

**[15:17](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=917s)** The tool dissolution. I can figure out a way to do this if I just think differently about the problem and innovate around it. Or the deprioritization in a lot of the early research, dropping constraints under the pressure of a threat.

**[15:39](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=939s)** Now, I have to admit, this will probably raise cost. It might introduce latency. Um, it's not going to eliminate risk.

**[15:51](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=951s)** Nothing can. But it makes the composition of the human escalation meaningful. It's true defense in depth, and it's not a silver bullet. And it's important because in a few weeks,

**[16:10](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=970s)** CISOs like me and my colleagues that are dealing with high-risk AI are going to have to account when the EU AI, EU AI Act starts coming into effect.

**[16:25](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=985s)** They're gonna have to account for ensuring meaningful human oversight of agent decisions in high-risk AI. A sandbox diagram with a yes/no LGTM ain't gonna cut it.

**[16:40](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1000s)** The defensible answer isn't more controls on top of an already viable sandbox.

**[16:47](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1007s)** So the oversight question is structural. It's why I didn't get fired.

**[16:53](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1013s)** The four layers that I've given to you today are the defensible answer. A deterministic floor, a corrigible agent, an intelligent adversary, and a structured, meaningful human escalation.

**[17:06](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1026s)** Relying only on constraints with known weaknesses is like finding a nest of eggs in the middle of Jurassic Park and assuming that they were just put there by a passing flock of seagulls.

**[17:19](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1039s)** Ain't gonna work. Thank you. [audience applauding]

**[17:34](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1054s)** All right. Here we go. Okay, there we go. We are live. All right, so I think we have time for maybe one or two questions if that's all right with you, Aaron.

**[17:43](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1063s)** Yeah. Sure.

**[17:44](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1064s)** All right. Sure. Uh, why don't you go right here?

**[17:51](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1071s)** First of all, thank you so much. Uh, I think you covered, um, the breadth and the depth, uh, at a, at a CISO level. It's really appreciated. Um, two-part questions.

**[18:00](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1080s)** One is, now that y-you're preaching to us or perhaps, you know, highlighting the, the importance of security, uh, broad and deep, what are some of the investments you are prioritizing- Uh, especially the newer ones, uh, given, you know, the newer attack surfaces.

**[18:17](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1097s)** Um, and then th- the sub-part of that is, you know, if you can break down between, uh, defensive solutions versus runtime solutions and preventive solutions. That would be great.

**[18:27](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1107s)** Mm-hmm.

**[18:27](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1107s)** Thanks.

**[18:29](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1109s)** So, uh, th- things that I have been prioritizing are, uh, building, like, foundational guardrails with layers, right? So kind of what I e- expressed with the agent and the egress filtering.

**[18:40](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1120s)** Um, I want to have some control and governance over how the entire enterprise deployment is made. And then I wanna have additional controls underneath things that I might not have had in the past.

**[18:53](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1133s)** Things like, um, I am backing up people's laptops now. I never thought I would back up people's laptops after, like, 2020. Uh, but people can delete their data that's on their laptop now with a simple agentic que- uh, query.

**[19:10](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1150s)** Um, so how I think about runtime, uh, I've used a number of runtime tools. I think a lot of folks that have been building them are coming at them from, uh, the, the sort of same places we came at a lot of original security, uh, tooling with.

**[19:26](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1166s)** And that's data leak and, and prevention, and, and it's not equipped for non-deterministic workloads. I think there's something completely different about these, and you can't just use strings, and you can't just try to reason in a small box about what the agent's doing.

**[19:46](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1186s)** So, uh, one of the things that I really like to experiment with is, how do I hook the agent at runtime with a set of policies? Not trying to detect, you know, on the output, but on the input, giving it the right guardrails.

**[20:00](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1200s)** And I, I, I like that. I like that approach a lot.

**[20:09](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1209s)** Uh, sort of build- build- building on that. First, thank you. This is very, very cool. Um, w- wondering, so the ideas here are completely aligned with where, where do you see this existing?

**[20:19](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1219s)** Is this at the tool call level? Is this every single turn it runs through this sort of process? Like how, how, how might you actually instrument this in practice?

**[20:30](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1230s)** I, I, I think this has to be instrumented in the harness. I am not a deep enough engineer to know how that would work. This is, this is my plea to you all who are way more intelligent about this than I am.

**[20:44](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1244s)** Uh, but what I, what I've seen, kinda the same answer I gave before. Like, what I've seen in the things that we've built is when we can intercept an agent that's about to write a line of code and say, "Hey, by the way, here's our standard for authentication.

**[21:02](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1262s)** Make sure you use that library." Right at that time, before it writes the line, it works. So I think the question is like, what do you do as a post-tool hook, and is that the right place to do that?

**[21:15](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1275s)** Pr- prob- probably, but again, I'm out of my depth at that point.

**[21:21](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1281s)** Is that... Okay.

**[21:24](https://www.youtube.com/watch?v=1lgFGaHoGq8&t=1284s)** All right. [outro music]
