---
title: "AGI: The Path Forward – Jason Warner & Eiso Kant, Poolside"
video_id: "OGCG_QkCcZo"
url: "https://www.youtube.com/watch?v=OGCG_QkCcZo"
upload_date: "2025-12-27"
date_precision: "exact"
duration: "15:56"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3009
---

# AGI: The Path Forward – Jason Warner & Eiso Kant, Poolside

[Watch on YouTube](https://www.youtube.com/watch?v=OGCG_QkCcZo) · uploaded 2025-12-27 · 15:56 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/OGCG_QkCcZo-agi-path-forward))

## Transcript

**[00:00](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=0s)** [on-hold music] How many people here know what Poolside is and does?

**[00:24](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=24s)** Anyone? Anyone? Yeah. [laughs] So let's talk about that real quickly. [laughs] Poolside exists to close the gap between models and human intelligence. That's literally it. That's what we're here to go do.

**[00:37](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=37s)** We're building our own models from scratch to do this. We're based on the idea two and a half years ago that we thought next-token prediction was an amazing technol- technological breakthrough, but it needed to be paired with reinforcement learning really to make that leap.

**[00:52](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=52s)** So that's what we've been doing for the past two and a half years. So we're on our second generation of models now, Malibu Agent, and instead of kind of like walking you through some slides and all that, we just thought maybe, I don't know, let's kind of show you what we're doing here.

**[01:07](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=67s)** So Eiso, are you there?

**[01:10](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=70s)** I got you, Jason.

**[01:11](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=71s)** So as I said, you were supposed to see him today, but there's...

**[01:16](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=76s)** I don't know. Our airline system kind of works sometimes maybe. So he's stuck in California. But, uh, we thought we'd just walk you kind of through some, um, some demos here today.

**[01:26](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=86s)** So what you're looking at here is a very modern programming language that the government uses to run all the world's critical infrastructure called Ada. Anyone familiar with Ada? Yes.

**[01:37](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=97s)** Yes. Okay, so everyone I saw put their hands up for Ada either has [REDACTED:physical_attribute] or [REDACTED:physical_attribute] like me. [laughs] So that should tell you what's going on here.

**[01:45](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=105s)** So Eiso, why don't we, uh, why don't we figure out what's going on with this code base here?

**[01:51](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=111s)** Well, let's start asking what the code base is about.

**[01:54](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=114s)** That's great. And what you're seeing here is obviously our assistant in, in Visual Studio Code backed by Poolside Agent, a model we trained from scratch using our proprietary techniques.

**[02:06](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=126s)** Um, and you can see what's going on here, kind of the stuff you expect from an agent. Uh, and obviously the form factors of all of these things are going to change a couple of times over the next couple of years, but, you know, people seem to like VS Code.

**[02:17](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=137s)** Uh, so we're gonna, you know, show you this demo here today. So you can see from this, it kind of went through, told you what this code base is all about.

**[02:24](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=144s)** But, um, you know, these things run on our satellites and, uh, I don't know anything about Ada, but I do know a lot about a couple of other programming languages.

**[02:33](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=153s)** So, uh, Eiso, what do we want to do here? Why don't we, uh, see what this thing might look like in Rust?

**[02:39](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=159s)** Let's do it. Let's ask it, convert this database to Rust.

**[02:47](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=167s)** So obviously you're gonna see what's going on here. Again, if you guys have used other tools, you're not gonna expect too much of the difference for what's happening here, except that, again, we're backed by our own model.

**[02:57](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=177s)** We're not using OpenAI, we're not using Anthropic. This is Poolside, and Poolside is, uh, a bottom-to-top stack that is right now, if no one's touched it, and I know no one in this room has touched this unless you work for a three-letter agency, a defense contractor, or you've sent missiles somewhere that we're not gonna talk

**[03:14](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=194s)** about in this session, um, 'cause that's where we're working. We're working in high consequence code environments for the last year inside the, the government and the, the defense sector, um, as you can see from this demo.

**[03:25](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=205s)** Um, so what you see here is, is kind of going through doing the conversions. What you see in the middle pane is something that we built to kind of show you as the streams come through all the different changes that are happening.

**[03:37](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=217s)** Um, one of the tricky parts about working on inside the defense sector and things like that is you can't have an agent that's just gonna run around and do stuff.

**[03:44](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=224s)** I mean, like, I can't walk into half of these buildings. You can't give an agent access to these data source and just say, "Hey, go nuts." You need to have the right permissions.

**[03:52](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=232s)** You got to actually really ratchet these things down to do things inside those environments that, you know, they feel comfortable with. So, uh, where are we on this now?

**[04:02](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=242s)** What is... Is it trying to fix itself yet?

**[04:05](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=245s)** Yes. So it's-- it cr- wrote about eleven hundred fifty-two lines of code, uh, and it just popped up a command, start and test it. [coughs]

**[04:15](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=255s)** Excuse me. Uh, so we see here all of the files on the left-hand side that it created. Uh, this is essentially our live diff view that's available.

**[04:24](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=264s)** Uh, and as we see, it's currently starting to actually test it out.

**[04:34](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=274s)** So this is the part where we just sit here and watch this for three minutes and I say nothing. No, what you see-

**[04:38](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=278s)** Well, the good thing is that this is a very fast inference.

**[04:41](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=281s)** Yes.

**[04:41](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=281s)** So eleven hundred lines of code.

**[04:43](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=283s)** Did it, uh-

**[04:44](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=284s)** Ten tasks completed.

**[04:45](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=285s)** Do we know if this works yet?

**[04:48](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=288s)** Well, let's have a look. So it actually wrote some build commands to test it,

**[04:53](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=293s)** and when we check out the output of those,

**[04:56](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=296s)** this actually looks pretty good.

**[04:58](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=298s)** Can we, uh-

**[04:58](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=298s)** Why don't we ask-

**[04:59](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=299s)** Can we verify that?

**[05:00](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=300s)** -it to run it. Let's go verify it. So of course, our agent came back and gave a summary of what it did, but let's just ask how to run this.

**[05:18](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=318s)** Okay. So I'm gonna go open up... So it says this is how I can run the Ada version, and this is how I can run the Rust version. Let's run the Rust version.

**[05:32](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=332s)** Perfect. Let's have a look at... Ooh, we might be hitting an actual bug.

**[05:38](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=338s)** An actual demo bug?

**[05:39](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=339s)** Let's have a look.

**[05:40](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=340s)** Let's see what happens.

**[05:41](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=341s)** Oh, no. No, no, just warnings.

**[05:43](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=343s)** Just warnings.

**[05:44](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=344s)** Sadly.

**[05:45](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=345s)** Do we have an unwrap in there that we need to take care of? I heard that those things are dangerous.

**[05:49](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=349s)** So right now there's a REPL. Uh, let's hit Help, see what we're able to do. So it looks like we have a set of commands. I'm gonna be lazy.

**[06:00](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=360s)** I'm gonna copy-paste these queries to create table users. Okay. So far, so good.

**[06:07](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=367s)** Let's insert a record. Okay, well let's find out if it actually did its job. So let's select * from users.

**[06:16](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=376s)** Okay.

**[06:17](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=377s)** We've got a record here.

**[06:18](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=378s)** That's nice.

**[06:19](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=379s)** Now, now I want to actually... Uh, you see if I use the up arrow,

**[06:25](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=385s)** it doesn't actually allow me to cycle through commands. Let's ask it to add a feature.

**[06:30](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=390s)** Uh, allows me to use the up arrow to cycle through. I think it will understand my intent here.

**[06:42](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=402s)** The one thing we know about Eiso is he actually does know how to read and write, but he can't type. So all those errors that you're seeing in there, uh, yeah.

**[06:52](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=412s)** So it looks like the agent's identified a package that we can use.

**[06:57](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=417s)** Let's just quickly look here, compare this to version one.

**[07:02](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=422s)** And it looks like it's adding a library called rustyline and changing the files accordingly.

**[07:09](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=429s)** It's currently built it, and it looks like the build output is successful. There's some warnings. We'll ask it to clean those up later on, and it's now starting to test it.

**[07:25](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=445s)** Okay. Okay, apparently it works. It's gonna... It wrote itself a little bash script to test the history.

**[07:33](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=453s)** It's wrote itself a little final demo script.

**[07:36](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=456s)** So let's let it... Okay, so and it gave us the summary. Well, now how do I rerun this? I do kinda know that, though, so let's just-

**[07:46](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=466s)** You should know that. That was thirty seconds ago.

**[07:49](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=469s)** Let's build it and let's run it again. Okay, let's do a help. Let's... And oh, yeah, that's the up arrow. It works.

**[07:59](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=479s)** Very nice.

**[08:01](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=481s)** Now, our models aren't just capable coding agents. They're capable in lots of areas of knowledge work. They're also emotionally intelligent. They're fun. They're great to write bedtime stories with for the kids.

**[08:12](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=492s)** So I'm gonna ask it to write me a poem about all these changes, but that's just more for fun. [chuckles]

**[08:18](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=498s)** So as Eiso was saying, this is just an interface into our platform. There's other interfaces into it if you're inside one of those organizations that has adopted Poolside, so this is the coding interface into it, but we also have other plate-- ways in which you, you can interact with it, web as well as an agent that you

**[08:33](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=513s)** can download on your machine. But, um, yeah, we don't really tout the poem writing or the songwriting, though I did send this to my wife to see, and I have been sending her love letters written by Poolside, so I kinda hope that she did not enter this session to know exactly how I've been doing that for the

**[08:50](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=530s)** past six months. But, uh, yeah, so this is kinda Poolside. This is what we've been up to. Um, so as I said, Malibu Agent is our second generation.

**[08:59](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=539s)** We've got a ton more compute coming online, and that's when we're train-training our next generation. That is be-gonna be the one that comes out publicly to everybody very early next year.

**[09:08](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=548s)** We're gonna have it behind our own API. It'll be on Amazon behind the Bedrock API. Anybody in the world who's building out any sort of, on a one side engineering assistance, like the Cursors, Windsurfs, Cognitions, Replits of the world, you can use ours.

**[09:22](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=562s)** Or if you're building out on any other side of the fence, the Harveys, the Writers, the whatever applications of the world, there's gonna be a fifth model out there that's gonna be at that level that you can, you can consume.

**[09:33](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=573s)** But we're dead set on doing this and bringing this out to everybody in the world and kind of advancing that state-of-the-art, and we're just gonna keep pushing that out.

**[09:39](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=579s)** So that's kinda who we are, um, and, uh, you can find, find out very little more at our website since we don't put much out there. [audience laughing]

**[09:47](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=587s)** But Eiso, anything else you wanna say before you, uh, try to go make your flight this time, please?

**[09:55](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=595s)** So I would say that it's been a pretty incredible journey for the last two and a half years of starting entirely from scratch and now building to a place where we see our models have grown up to become increasingly more intelligent.

**[10:07](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=607s)** And the kind of missing ingredient that we had was compute. And now that's unlocked for us and, and with a large number of over forty thousand GB300s coming online, we see how we can start scaling up some of those models, uh, to get even further, uh, in their, in their level of capabilities in software development and other

**[10:23](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=623s)** types of long-horizon knowledge work. What I think is exciting about this conference and this audience is of all the work that's happening of evolving the form factor, right? Right now what we looked at was this asynchronous way of operating with agents, but, you know, Jason, you and I, we have agents running that are doing tasks for, for

**[10:38](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=638s)** hours, and I think that in the near future we can see a world where they're able to start doing tasks in days in, in the coming years. And so I think the interface will continue to change.

**[10:47](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=647s)** Uh, we're really focused on the fundamentals, building intelligence and being able to scale up and serve it, and it's why we go full vertical. It's why we go from our multi-gigawatt campus in West Texas, where we're building out data centers to our team building out models, and the interface that you saw today is just our version of

**[11:02](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=662s)** an expression. But I think this audience is gonna do an incredible job at building lots of better versions of how to express using that intelligence, uh, into actually, you know, valuable, economically valuable work.

**[11:13](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=673s)** Couldn't have said it better. Can't wait to see what you guys build on this, uh, in the future when it's publicly available. And if anyone really does wanna build a data center campus, we are hiring for that.

**[11:22](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=682s)** Um, it is weird to be putting shovels in ground again like we did in the '90s and early 2000s, but that's what you gotta do to scale intelligence these days, so...

**[11:30](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=690s)** I would make one other non-scheduled statement.

**[11:33](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=693s)** Oh, no.

**[11:33](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=693s)** I don't know if you're gonna be okay with this one, Jason. Uh,

**[11:37](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=697s)** as, as our models are, are getting more capable, we'd love to also see who wants to build with them. Right now the, the vast majority of, uh, you know, companies that are doing additional reinforcement learning and fine-tuning on top of models are, are doing it on what I would consider right now the, you know, best-in-class open source

**[11:54](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=714s)** models, the Qwens and Kimis and MiniMaxes of the world. And, uh, we'd like to start figuring out of how we can, you know, partner with you with our, our models anywhere from any checkpoint early on to where we are today for you to be building closer together with us on top of things.

**[12:08](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=728s)** Uh, we haven't really figured out the approach to it yet, uh, but I think since we have this audience, it's, uh, it's not a bad place to put it out there.

**[12:14](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=734s)** And so definitely reach out to us, uh- We think the world till date was built by intelligence. The world in the future is being built on top of intelligence, and so be a, a great way to partner.

**[12:25](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=745s)** Well, thanks, Eiso. Thanks everybody here. And now we do have five minutes left. I don't know if we're supposed to take questions, but I'm happy to, so if anyone does.

**[12:31](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=751s)** But if not, I'm just gonna go that way. Is Eiso AI? What was that? Is Eiso AI? Sort of. I mean, I think of him that way. Here, for, here's a fun story.

**[12:42](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=762s)** Here's how I met Eiso. I like to tell this story because, um, Eiso's a fun, fun dude. I met Eiso because it started with a failed acquisition at GitHub.

**[12:51](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=771s)** So back when I joined GitHub in 2017 as the CTO, I wanted to take GitHub from a kind of collaborated, collaborative code host with open source bent and turn it into an end-to-end software development platform infused by intelligence.

**[13:02](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=782s)** And so you know the, the products that we launched from '27 on, or '17 on, GitHub Actions, Packages, Alerts, Notifications, eventually Codespaces, um, and then Copilot was the last thing that the office of the CTO did before I left with Nat Friedman, Oege de Moor, and a couple of other folks inside there.

**[13:19](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=799s)** But Eiso, in 2017 when I joined, uh, he had working code completion before the transformer architecture was, had landed fully, he had it on LSTMs. And so I quickly tried to acquire his company and he just, he just said no. [laughs]

**[13:33](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=813s)** He just said no to me. Uh, but we had... That was a long, drawn-out process talking about what we thought neural networks were gonna mean for the world. And so during that process, which was a lengthy one, we became really good friends, and we'd stayed in close contact over the years.

**[13:47](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=827s)** And then '22 rolled around, obviously ChatGPT comes out, Anthropic's out, and we kinda saw the end game at play, and we said, "Do we jump back in or not?"

**[13:55](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=835s)** And of course, yes, we jumped back in. But I like to tell that story about how he just kept saying no to me, and I just kept asking him questions, and eventually he said, "Yes, we should found a company."

**[14:04](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=844s)** 'Cause by the way, when I asked him if we should do this, he said, "Oh, goddamn no." [laughs] That was word, his exact words. He's like, "No, we should just learn how to paint and sail."

**[14:12](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=852s)** But here we are. [laughs] So.

**[14:15](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=855s)** Yeah. It's, it's been a great road journey together, Jason. I, I think the reason we ended up doing this is because of our, our opinionated view on what it was gonna take to build more capable intelligence.

**[14:27](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=867s)** And, and the first 18 months of this company, you know, obsessing and focusing on reinforcement learning combined with LLMs felt like one of the most contrarian opinions in the world.

**[14:35](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=875s)** But I think today it's absolutely not, and it's super exciting to see the, the progress that's continuing to make. Like, we're... In the coming years, we're gonna see the world that started in completions and went to chat and is now agentic increasingly approach more autonomous.

**[14:49](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=889s)** And we're... A little bit is stemming effectively from the combination of bringing highly capable models that are constantly evolving together with real world problems. And, and I think what we're starting to see now is we're entering these kind of awkward teenage years ahead of AGI, where everybody in this room who's building out incredible companies and applications is

**[15:08](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=908s)** bridging this gap of what it really takes to make intelligence that in its raw form actually be valuable. And we, uh, we wanna be a, a small, humble part of that.

**[15:18](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=918s)** We've got a lot of work still ahead of us. Uh, the team is growing. Uh, but hopefully what you've seen today, uh, is what our, our customers and enterprises have been having access to and seen for a while, is that we're, you know, hard at work at, uh, at really pushing those capabilities, but also wanna make sure

**[15:32](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=932s)** we make them available to build together with others.

**[15:35](https://www.youtube.com/watch?v=OGCG_QkCcZo&t=935s)** Well, that's it. Thanks everybody. [audience applauds] [upbeat music]
