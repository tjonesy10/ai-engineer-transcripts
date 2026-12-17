---
title: "Why building eval platforms is hard — Phil Hetzel, Braintrust"
video_id: "_fQ7Z_Wfouk"
url: "https://www.youtube.com/watch?v=_fQ7Z_Wfouk"
upload_date: "2026-04-28"
date_precision: "exact"
duration: "25:39"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4307
---

# Why building eval platforms is hard — Phil Hetzel, Braintrust

[Watch on YouTube](https://www.youtube.com/watch?v=_fQ7Z_Wfouk) · uploaded 2026-04-28 · 25:39 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/_fQ7Z_Wfouk-why-building-eval-platforms-is-hard))

## Transcript

**[00:00](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=0s)** [upbeat music] All right. It's 11:15.

**[00:16](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=16s)** Uh, we're gonna go ahead and get started. Before we do, everyone say evals. Evals.

**[00:20](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=20s)** Evals. [laughs]

**[00:23](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=23s)** I was telling my colleague, Rose, uh, who, who's at, at the door, that I was a adjunct professor for a number of years and, um, the first, uh, year that I did it, I thought I was gonna have this full class of 130 people every single week eager to learn.

**[00:40](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=40s)** And then as the weeks went on, 130 became 60 became 30 became 10. So I always tell myself that whenever I give a talk that only about four or five people are gonna show up, but I'm gonna be really excited to teach those four or five.

**[00:53](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=53s)** Um, today is a, a, a, a real blessing because, um, you know, we have, we have a, a packed house here today. Everyone's excited to learn about, uh, evals, and I, I am excited to, to teach it.

**[01:06](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=66s)** Um, here's what we're gonna be talking about today. I'll give you a little bit of, uh, intro about myself and the company that I work for, um, an overview of, of the problem statement.

**[01:17](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=77s)** Uh, we'll go into the different stages of when people are building eval platforms, and after that we'll, we'll talk about, um, at least in, in my opinion, where I think e- eval platforms are going to go.

**[01:33](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=93s)** Um, but yeah, this is, this is me. My name is Phil Hetzel. I lead solutions engineering at Braintrust. I'll go i- into what Braintrust is in a second. Um, solution engineering, that basically means I'm the person, and my team are the people that make sure that people are getting the most value out of our platform, uh, and

**[01:52](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=112s)** as, as quickly as possible. So I'm fortunate because, uh, throughout all of our customers, I, I see, uh, what the state of the art is in, in both evals and, and agent observability.

**[02:05](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=125s)** Prior to Braintrust, I spent 12 years in consulting and systems implementation. I worked for KPMG for four years. I worked for a company called Slalom Consulting for eight years where, uh, I led the global Databricks business unit.

**[02:21](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=141s)** And I noticed that as I was, um, helping my, my clients with those implementations, they were great. So they were so good at generating these generative AI proofs of concepts, and none of them were getting to production.

**[02:36](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=156s)** And I wanted to be, um, I wanted to be helpful in making sure that those POCs could get to production. So I actually started using Braintrust 'cause I knew it helped out in this space.

**[02:48](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=168s)** I started using it as a user, and I liked the platform so much that I applied for a job, and I've been, uh, been here for about a year.

**[02:56](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=176s)** Uh, outside of work, uh, I, I like to play chess, but I'm, I'm, I'm very bad at it. And I like to spend time with my wife and, and my dachshund.

**[03:06](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=186s)** Uh, the dachshund is, i- is named Pistol Pete, and he's pictured... Um, he's the person in brown. He's not the person in black. Person in black is me. Um, has anyone heard of Braintrust before?

**[03:19](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=199s)** Anyone? Couple of hands. How many people have heard about Braintrust for the first time this week?

**[03:26](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=206s)** Really? Okay. Great. Wonderful. Uh, Braintrust, for, um, for just a reminder, um, I think of ourselves as an agent quality platform, and there's a lot of things that can go into quality.

**[03:40](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=220s)** Um, the way that we can get to agent quality, two main pillars through evals and through observability, which we think of as really similar problems to solve. Evals, that's what you're doing with your agent before it gets to production as you're experimenting so that you can become confident in your agent.

**[04:03](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=243s)** And then observability is really similar, but you're already in production. Your agent is, uh, in front of real usage from real users, and you wanna be confident, you wanna remain confident, I should say, that your agent is performing the way that you thought that it, it would when you were building it.

**[04:21](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=261s)** Um, so that's Braintrust. I was specifically told to not make this a sales pitch, so that's like really the last Braintrust slide that, that you'll get today. Uh, although, of course, I'm very happy to answer questions about our company this week.

**[04:36](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=276s)** But mainly, I wanted to talk, uh, more conceptually about, um, how people start to mature and, and build, uh, build these platforms, spoken from a, a place where we have a lot of experience in the space.

**[04:49](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=289s)** Uh, first, why evals are important. Evals are important because, um, this sounds obvious, but LLMs have extreme variability. Uh, we love LLMs because they're highly variable. There are so many different types of problems that LLMs can reason to solve.

**[05:08](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=308s)** That's why we're, that, why, you know, we're so attracted to, to them as a technology. Um, agents are also... Uh, of course, agents use LLMs as, as the brain of the agent.

**[05:19](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=319s)** Agents are becoming the norm in how customers are interacting with companies. People expect an agentic experience now. So if you combine both of those things together, you really need to be confident in how your agent is going to perform once it is in production.

**[05:38](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=338s)** Without doing so, you're going to incur, or you can potentially incur, a great deal of risk, um, from both a, a brand perspective, a compliance perspective, uh, and even more of a, a, a cost and, and, and maintenance and systems perspective.

**[05:55](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=355s)** So we wanna avoid all of those things happening and make sure that, you know, our customers are having a great experience and that our agents are, are, um, acting the way that we thought that they would act.

**[06:08](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=368s)** Um, how many people are, like, they're doing evals right now, but it's just on a Google Sheet or, or some spreadsheet? There's probably... There's no shame in that, my friend.

**[06:18](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=378s)** Raise that hand high. [laughs] That's great. Um, there's... I, I, I... And I, I think, I think that's great. Like, ju- just making the step is, is really important. It's an acknowledgement of the problem space.

**[06:29](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=389s)** And a lot of folks will, you know, they'll, they'll, they'll come to us and they'll say, "Well, I don't really understand Braintrust because, you know, I... All I need to know is, uh, how to loop through my agent with a couple of different inputs and be able to display some, you know, handwritten notes and scores about that

**[06:48](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=408s)** agent." So the things that I mentioned there, three things: some way to, uh, execute your agent, some UI, sometimes it's as simple as a spreadsheet to show those outputs and scores, and then, uh, also a way to, to gather input examples.

**[07:05](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=425s)** What, what I mean by input example is the, the thing that can initiate a run of an agent, the thing that can invoke an agent, whatever information that's necessary for that.

**[07:16](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=436s)** Um, it would be a really short presentation if, if this is all evals was. Uh, I would, I would thank you for your time, and I would walk out the room.

**[07:23](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=443s)** But that's not, that's not what you're here for. There is a whole other part of the iceberg.

**[07:28](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=448s)** It's way more complicated than that. There are a lot of things that you end up having to build when you're really serious about evals. We're not gonna talk about every single one of these things today.

**[07:41](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=461s)** Um, but we will touch on, uh, on many of them. Uh, and of course, if there's anything here that I don't cover that you're interested in, I'll leave some, uh, sometimes, uh, time for questions for that.

**[07:51](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=471s)** I also see, like, a, a lot of phones up, so I'm gonna... I'll pause for iceberg pictures. [laughs]

**[07:58](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=478s)** Um, a coup- a couple things while that's happening. Uh, why is this a complicated problem? We already talked about, a little bit about how the underlying technology is quite complex.

**[08:08](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=488s)** LLMs are, are, are not a superficial, um, engine. Uh, but it, it's also a multi-persona problem, uh, buil- building these agents. It's not just something that engineers do in isolation.

**[08:21](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=501s)** It's something where engineers, uh, whether, whether they're product engineers or AI engineers or both, systems engineers to get the thing running, um, uh, SMEs that have the domain knowledge, all of these people need to be involved.

**[08:37](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=517s)** Uh, and then lastly, uh, evals themselves become a systems problem. That'll be the last thing that we've, that we touch on today. So what are the different stages of, of building an eval platform?

**[08:47](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=527s)** Um, my f- my, my friend over, uh, over there that raised his hand proudly, um, a- about starting out in a spreadsheet, this is, this is a great place to start.

**[08:56](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=536s)** The, the most important thing is that you just get started. So you've got a spreadsheet and you've got a for loop. You've got a bunch of input examples that you can iterate through, and you have a way to execute your agent.

**[09:07](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=547s)** So you can say... You can see every time you tweak your agent how the outputs are different over time. Um, while this is a great place to start because there is no barrier to entry here, everyone has some way to access some type of, of spreadsheet technology, um, the, the returns can be diminishing for a couple of

**[09:27](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=567s)** reasons. Um, this is more... I would call this documenting. It, it's not really experimenting. So while you have this spreadsheet of, you know, a, a bunch of input examples, maybe you keep track across each time you are tweaking your agent, the, the different output that, that emitted.

**[09:47](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=587s)** Um, that can become cumbersome to, to manage over time, of course. Um, it's really challenging to be able to compare directly experiments over time. You're probably not doing a lot of analytics across those experiments, and the analytics that you, you are doing or performing, they're likely coming from some type of human scorer, which is, which is really

**[10:11](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=611s)** valuable but, uh, challenging to scale in practice. Um, evals are, are a team sport, kind of what I was talking about before. We wanna make sure that we're bringing a ton of people into the fold, not just technical folks, but also non-technical folks.

**[10:25](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=625s)** They can add a lot of value to, uh, to your agent because of their domain, unique domain expertise and proximity to users. They're probably not coming into the spreadsheet is, is my point.

**[10:36](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=636s)** Uh, and it's slow. Um, each, each time you, you eval, um, you have to go through probably a little bit of a cumbersome process to, to recreate or append to the spreadsheet.

**[10:47](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=647s)** Um, so, uh, probably the, one of the, uh, um, most fun conversations that, uh, I have in my job is I'll have, you know, a, a very proud product engineer that gets on a call with me and, you know, they, they puff their chest out and they smirk at me and they say, "Well, I can just vibe

**[11:05](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=665s)** code Braintrust. It's no problem." Um, and I think for, for, like, like if, if, if you're just getting started in your journey, it's a really nice step to, to go to.

**[11:15](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=675s)** So now instead of being i- in a spreadsheet land, you're making something a little bit more bespoke for other, other people to bring them into the fold. So now you've probably got a for loop.

**[11:29](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=689s)** You have a nicer UI now, so it's more approachable. And hopefully you've graduated into some database that, that isn't Excel or Google Sheets. You probably, um, you know, use, roll, roll a, a new database in, in something like Neon or, or something.

**[11:48](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=708s)** Um, so now you have a, a better story around persistence of evals. Uh, and because of this, you're bringing more people into the fold. You are, um, making UIs that are a little bit more bespoke for your specific users.

**[12:01](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=721s)** Um, the thing that's, that's a problem here is that you're still not really iterating yet. You're still performing work that is a little bit more, uh, just reporting, just documentation, rather than encouraging a lot of, a lot of iteration.

**[12:16](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=736s)** So more of a reporting tool here. How many people have vibe coded their own, uh, UI? Yeah. Makes sense.

**[12:25](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=745s)** Uh, next step here. So you wanna encourage a lot of, um, experimentation, not just with technical users, but with non-technical users. So, um, you know, I'm showing this, uh, image that is more aligned to allowing experimentation for non-technical users.

**[12:44](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=764s)** But of course, as you're building these platforms, you wanna allow for more SDK driven experience as well. Uh, that just doesn't make for, for a very nice image in a, in a presentation.

**[12:55](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=775s)** So experimentation to me means that you can give a user access to a, an agent, a, a configuration of an agent in a sandbox, and you allow them to tweak certain parameters within, within that agent.

**[13:11](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=791s)** In my example here, I'm allowing a user in the UI to change the system instructions to an agent running outside of my eval platform and allowing them to compare two different configurations of that, uh, of that, of that system prompt.

**[13:28](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=808s)** And I'm running evals across those two different agent runs so that I can bubble up scores. You can, you can see that in the image now. I can bubble up different scores to understand both technically and functionally how my agent is behaving.

**[13:44](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=824s)** Um, so this is like you'll hear about a lot of platforms have a playground feature. You're going to want some type of playground feature both for technical and non-technical users.

**[13:54](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=834s)** This is where the rubber starts meeting the road because the best way to perform evals is to, um, really think about the failure modes that your agent can fall into, um, and build scoring functions around those failure modes.

**[14:08](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=848s)** The best way to find those failure modes in the first place is to have access to production trace data, i.e., your agent in front of real users, u-users in, in real usage.

**[14:21](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=861s)** So the next step here is a really important one. We wanna make sure that we can connect what we, at least internally, we call the flywheel. Observability and evals to us is actually the same problem from a, from a systems perspective.

**[14:36](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=876s)** Um, funny story. We used to be, uh, three years ago when we started, we were only an evals platform. And then we noticed one of our customers was running this massive eval,

**[14:46](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=886s)** uh, like a, every hour of every day. So we reached out to this person, and they said, "Oh, yeah, I'm just piping all of my production traffic into this database, and I'm running an eval against it."

**[14:56](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=896s)** So we're like, "Okay, we should probably just make, make that ability to trace obs, uh, and, and observe actual traffic and be a- and, uh, account for that use case without having to cram it into offline evals."

**[15:10](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=910s)** Uh, so this is really important to make sure that we can observe things in production, understand the actual behavior of our agents. Uh, also understand the, the real lift that the changes that we're making to our agents are, are having.

**[15:24](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=924s)** Um, so we're analyzing that data. Uh, we pull that back, those actual examples back into an offline environment, and then we improve upon those using, uh, offline evals. This is a loop, so it's, it's not just a, a process.

**[15:39](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=939s)** Uh, you're gonna be performing this loop hopefully for the lifetime of the agent that, that you're pushing to production. You, you, you should be iterating this loop as many times as possible.

**[15:48](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=948s)** That's how you, that's how you improve. Um, so as a result of that, you've, you've changed your scope a little. You've widened your scope a, a lot actually. You are now a tracing pro- platform.

**[16:00](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=960s)** You're now a logging platform in addition to being an offline evals platform. Again, the benefit of that is that you got-- you're starting to get far higher signal from how users are interacting with, uh, with your agents, and you can use those real interactions.

**[16:19](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=979s)** Uh, so you can, um, almost think about eval as almost like you're rerunning production in a safe environment. You're now getting to, uh, to that point, um, with, uh, with, with this example.

**[16:31](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=991s)** Um, you can also perform online eval. So you can point scoring functions to your, uh, to your observability traffic, uh, and perform things like alerting, um, all things that you could build in when you're at this phase of maturity for, uh, for running evals.

**[16:49](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1009s)** Uh, the bad here, uh, if you build it, you have to manage it. So just because you've, you know, uh, vibe coded a platform, guess what? You might get a promotion for it.

**[16:59](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1019s)** But also, like, that's gonna be your job now, uh, is, is to, is to manage and, and continue to grow your eval platform at the pace that the industry is moving, um, which can be an e-exciting challenge.

**[17:12](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1032s)** That's kind of the bet that, that our company's making, and we're excited to solve that problem.

**[17:17](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1037s)** The more important challenge though is that agent traces specifically, if you kind of look on the, on the screen, these are really nasty. They're not like normal application traces.

**[17:27](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1047s)** Um, they are, they are really semi-structured. A lot of times they're unstructured. There's just a, a ton of text inherent to LLM problems that we're, that we're solving. Um, they're, um, just, like, very large in addition to being complicated.

**[17:43](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1063s)** So if you're trying to cram, you know, a, a, a one gigabyte trace into a Postgres row, that can lead to a lot of performance problems, uh, and they're numerous.

**[17:53](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1073s)** It's high velocity, uh, because there's so much usage happening in production, hopefully with the, with the agent that you've pushed.

**[18:02](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1082s)** Um, so this is how we used to solve this problem. Uh, just as an example, if, if you're at this stage in maturity, you've got traces coming in, you're gonna need to, uh, account for two query patterns.

**[18:13](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1093s)** One, if you're performing observability, you need a way for, for folks to instantly be able to see their traces. It's very important to people. So you'll need, uh, a, a, a very low latency way to ingest data.

**[18:28](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1108s)** And then, uh, you also need a, a second, uh, um, a second layer of persistence for the query pattern of, I wanna be able to analyze in, in aggregate these data.

**[18:40](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1120s)** So we used to use an open source data warehouse for this. And we used to stitch these two sources together, uh, through a, a, a domain specific language that we created called BTQL that no one liked, and, and including us.

**[18:55](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1135s)** We, we, we hated it. And then we would perform a, like a third level of, of aggregation with, uh, using DuckDB in the, in the browser. Um, this worked for us for, for a bit.

**[19:06](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1146s)** Uh, and then it, it didn't work when, um... I'll, I'll just use one of our customer examples. A, a customer like Notion for, um, as, as an example. Just a ton of a lot of, of unstructured data that they were sending us.

**[19:19](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1159s)** They wanna be able to perform things like full text search across a trace. None of these technologies are really equipped to perform text style, um, analytics, which is a challenge with, with the LLM domain 'cause there's just so much text.

**[19:35](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1175s)** So that leads us to this, um, measuring agent quality, performing evals, performing observability. It's actually a systems problem. It's not just a UI/UX problem. We recognize that it's quite easy to vibe code the UI of evals, um, but it's way, way, way more challenging to create that data layer of, of running a successful evals and, and observability

**[19:59](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1199s)** platform. And not just from a scale perspective, although that matters. Mostly from a functional perspective of allowing people to do the things that they would expect to do, like performing full text search across millions of traces, um, in, in their platform of choice.

**[20:15](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1215s)** Um, I talked about this a little bit. The, the reason why this is such a novel problem to solve is across a, a lot of these dimensions, which I, you know, I, I won't drain this slide, but, um, the data comes in really fast.

**[20:29](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1229s)** Uh, the data are, are, are like just really large when they come in. So e- even though traditional, uh, spans in a trace, a span is just like one part of a trace, traditional span would be like a couple kilobytes.

**[20:41](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1241s)** Here, we've seen spans that are ten, twenty megabytes in size, just be- there's so much context within those spans. Um, highly, highly unstructured. And then also there, there are a lot of different types of read patterns.

**[20:54](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1254s)** So, um, you might be performing, uh, aggregate types of read patterns, but also you want very low latency types of, of read, read patterns. So none of these problems are, are individually unique, but together they make a, make for a very, uh, unique problem from a sys- systems perspective.

**[21:13](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1273s)** Uh, so what we've done is, um, and you know, what you all would have to endeavor to do if, if you were building this yourselves is you really have to think about making the right data platform for traces so that you can perform some of the more functional, um, requirements that, that eventually come down the line.

**[21:34](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1294s)** The example that I have here is that, you know, let's say that you want to let a coding agent loose on your evals platform so that you can, um, be a little bit more self-healing with grabbing data in aggregate from your evals platform using a coding agent to grab that into context and change your agent, uh, within,

**[21:55](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1315s)** um, you know, with- with- within a, a coding agent session. That's something that's gonna be really challenging to do if you can't run a lot of just pure SQL on the data back end of, of your e- uh, evals platform.

**[22:09](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1329s)** We've actually noticed a lot of these headless style use cases come up where people aren't in- interested in the UI at all. The only thing that they're interested in is, "How can I perform evals in a way where I can use a Codex or I can use a Claude Code to, to help, uh, um, uh,

**[22:29](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1349s)** uh, help increase the quality of my agent for me?"

**[22:32](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1352s)** So the, the last problem here that, that I'll talk about is the so what problem. Um, and we- we'll, we'll skip this for now for the sake of time.

**[22:39](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1359s)** This is how Braintrust does this. We have a blog about this if, if you're interested that, that just got released. Um,

**[22:46](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1366s)** um, but what, what kind of comes next here for, um, uh, what you can expect to build into your evals platform is you wanna be able to tell folks the unknown unknowns of your agent, i.e., "Don't make me look across a whole bunch of traces.

**[23:01](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1381s)** Just tell me how people are, are using, uh, our, our agent." Uh, so you wanna be able to uncover those unknown unknowns, unknown unknowns through topic modeling techniques so that you know where to spend your engineering time.

**[23:14](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1394s)** Um, you wanna make sure that you are, uh, building your platform not just for humans but also for agents 'cause that's one of the main media for how people are, are creating technology now.

**[23:26](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1406s)** Um, we didn't even talk about the non-functional requirements that go into building these platforms like role-based access control, data masking. That's also something that, that's super important that comes up when you wanna operate at scale.

**[23:38](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1418s)** Uh, then lastly, uh, a consideration for adding, uh, uh, automatic tracing through some type of AI proxy or, or gateway so that people don't even have a choice but to trace their, their LLMs.

**[23:51](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1431s)** Um, you can govern very centrally by adding tracing automatically, uh, to, uh, to your eval platform.

**[23:59](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1439s)** Um, so I appreciate the time. I'm-- I've got like a minute and twenty seconds left for, for questions. I can probably take two of them if anyone has any questions.

**[24:09](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1449s)** Yes.

**[24:11](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1451s)** Okay. Um, I'm not sure about Braintrust with, with Langfuse and these kind of tools. Um, the problem is often that you create like dynamic prompts and not from only string, uh, interpolation but also like files and, uh, videos, uh, creating LLMs that like solutions struggle and then you often build like a custom, uh, version.

**[24:34](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1474s)** How does Braintrust, uh, yeah, get around that?

**[24:37](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1477s)** So like how does Braintru- Braintrust specifically handle multimodal outputs and inputs and traces?

**[24:44](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1484s)** Yes.

**[24:44](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1484s)** Yeah. We, uh, like just very technically, we, uh, uh, put them in some object storage, reference them, and then, um, display them directly into the trace. So if you have like an audio file or a video file, you can play it in the trace when someone's reviewing the, the trace itself.

**[25:00](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1500s)** We don't want people to have to exit the platform for that.

**[25:03](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1503s)** And the prompt management is in Braintrust?

**[25:05](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1505s)** It could be. Yeah. The question was, is prompt management in Braintrust? It, it, it could be or it doesn't have to be. Yeah.

**[25:15](https://www.youtube.com/watch?v=_fQ7Z_Wfouk&t=1515s)** Okay. Perfect. Thank you so much for your attention today. [clapping] [outro jingle]
