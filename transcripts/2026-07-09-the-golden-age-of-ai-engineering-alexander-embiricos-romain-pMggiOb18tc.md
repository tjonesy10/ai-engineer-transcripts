---
title: "The Golden Age of AI Engineering — Alexander Embiricos & Romain Huet & Peter Steinberger, OpenAI"
video_id: "pMggiOb18tc"
url: "https://www.youtube.com/watch?v=pMggiOb18tc"
upload_date: "2026-07-09"
date_precision: "exact"
duration: "25:13"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4603
---

# The Golden Age of AI Engineering — Alexander Embiricos & Romain Huet & Peter Steinberger, OpenAI

[Watch on YouTube](https://www.youtube.com/watch?v=pMggiOb18tc) · uploaded 2026-07-09 · 25:13 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/pMggiOb18tc-golden-age-ai-engineering))

## Transcript

**[00:00](https://www.youtube.com/watch?v=pMggiOb18tc&t=0s)** [on-hold music] Good morning, everyone. I'm Romain.

**[00:17](https://www.youtube.com/watch?v=pMggiOb18tc&t=17s)** Hey, everyone. I'm Alexander.

**[00:19](https://www.youtube.com/watch?v=pMggiOb18tc&t=19s)** Wow, this room is incredible. There's open-- there's over seven thousand AI engineers here today with us. And, you know, it's not just about who's talking about this technology. It's also about who's actually using it and pushing the frontier every day.

**[00:34](https://www.youtube.com/watch?v=pMggiOb18tc&t=34s)** So we couldn't be more proud to be here with all of you today. And when we were thinking about this event with Alex, we kept coming back to the World's Fair.

**[00:42](https://www.youtube.com/watch?v=pMggiOb18tc&t=42s)** And the World's Fair made actually the future visible to everyone by building it in public, you know? Ideas that previously sounded impossible were actually suddenly there. People could see them, they could walk into them, and they could even start to believe in them.

**[00:57](https://www.youtube.com/watch?v=pMggiOb18tc&t=57s)** And honestly, this event has the exact same energy. The future of engineering is not arriving from somewhere else. It's really being built here by the people in this room and much faster than most expected.

**[01:09](https://www.youtube.com/watch?v=pMggiOb18tc&t=69s)** And that's why it's a little surprising that people keep saying that engineers are going away. The argument is that coding is, you know, abstracted away and therefore, eventually, we won't need engineers.

**[01:18](https://www.youtube.com/watch?v=pMggiOb18tc&t=78s)** Well, in fact, we think it's quite the opposite. You know, software ate the world, and then AI ate software. But now what we're here to say is that the AI engineers are eating the world.

**[01:31](https://www.youtube.com/watch?v=pMggiOb18tc&t=91s)** AI engineers are the people here pushing the frontier. Yes. [audience applauding]

**[01:37](https://www.youtube.com/watch?v=pMggiOb18tc&t=97s)** And you all are figuring out how this new capability can reach everyone. And there has never been a better time to be an engineer, in fact, because engineering was never about writing code.

**[01:47](https://www.youtube.com/watch?v=pMggiOb18tc&t=107s)** Engineering has always been about solving problems for yourself and for other people as well. It's about taking the latest science and combining it with design, with taste, with judgment, and most of all, imagination, to make something that people can actually use.

**[02:02](https://www.youtube.com/watch?v=pMggiOb18tc&t=122s)** And in that sense, it's not the end of engineering. We think it's a return to the roots of engineering.

**[02:08](https://www.youtube.com/watch?v=pMggiOb18tc&t=128s)** And the technology we're building on is accelerating, getting faster and faster. For example, we used to ship a new model every fifteen months or so, and now it's about roughly every six weeks.

**[02:21](https://www.youtube.com/watch?v=pMggiOb18tc&t=141s)** And in case you missed it, last week, we launched a preview of the 5.6 series, and we're super excited to get it into all of your hands. Now, building on top of all these models, the rate of product progress is relentless, and as a result, I don't have to tell you, engi-- the engineering feels completely different.

**[02:40](https://www.youtube.com/watch?v=pMggiOb18tc&t=160s)** So just to go over a couple years of what, for me, were successive, like, mind-blowing experiences. You know, obviously, for a long time we've had, you know, completion. And then we went to inline prediction.

**[02:50](https://www.youtube.com/watch?v=pMggiOb18tc&t=170s)** And then finally we had, then we had Command-K, where you could ask the model to make a change, but they wouldn't test the work. Then models started testing the work.

**[02:57](https://www.youtube.com/watch?v=pMggiOb18tc&t=177s)** And now we have models taking on long, hard goals until they're done. And for me, each of these phases, I remember the first time was just mind-blowing. And then obviously afterwards, you just get used to it, and you're trying to get your work done.

**[03:09](https://www.youtube.com/watch?v=pMggiOb18tc&t=189s)** Yeah. In fact, like, I can't believe that build and test loop was not even part of the models just two years ago. This was a picture of me at DevDay 2024, and I used o1 in preview at the time to build a mini drone in, drone interface from scratch.

**[03:22](https://www.youtube.com/watch?v=pMggiOb18tc&t=202s)** And the slightly insane part is the model could not actually run the code or verify its own work. And I knew the demo would work most of the time, but surely not all of the time.

**[03:31](https://www.youtube.com/watch?v=pMggiOb18tc&t=211s)** So I had to cross my fingers. You can kinda see here that I was pretty nervous, but hey, that's me. I only do live demos, so I never know what's actually gonna happen each time.

**[03:40](https://www.youtube.com/watch?v=pMggiOb18tc&t=220s)** Luckily, it did work, and by DevDay of last year in 2025, I was confident enough now the models could test their own work to kind of control an entire camera system and lighting system live.

**[03:50](https://www.youtube.com/watch?v=pMggiOb18tc&t=230s)** But yeah, we've come a long way.

**[03:51](https://www.youtube.com/watch?v=pMggiOb18tc&t=231s)** Yeah. So we refer to Romain as the demo god. And, you know, before the demo, like, I'll ask him, "So hey, how often does demo work?" And he'll be like, "You know, three times out of four."

**[03:59](https://www.youtube.com/watch?v=pMggiOb18tc&t=239s)** And we're like, "All right. Good luck." [laughs] Um, obviously we've come miles since then. And this year alone has been crazy. So what we're putting up here are all the things that we've shipped so far-- and actually not even all.

**[04:09](https://www.youtube.com/watch?v=pMggiOb18tc&t=249s)** A selection of the things that we've shipped so far this year. Uh, my favorite things that we've shipped are like Codex app, Goal Mode, Remote. These are things that really changes how it feels to do work.

**[04:20](https://www.youtube.com/watch?v=pMggiOb18tc&t=260s)** You know, obviously, we couldn't do these things if we didn't use Codex to build Codex. But I think to me, what is most interesting is that now Codex can do, and agents can do any task that you can do on your own computer.

**[04:31](https://www.youtube.com/watch?v=pMggiOb18tc&t=271s)** And so that means they're not just helping you with the coding, but they're helping you with what happens before the coding, and they're helping you with what happens after the coding.

**[04:39](https://www.youtube.com/watch?v=pMggiOb18tc&t=279s)** And this is really key, right? I think there's been a lot of talk, there will be a lot of talk today about loops. And if you can connect the agent to not only the work that you have to do, but why it has to be done, that's how you can get the agent to start to begin much

**[04:50](https://www.youtube.com/watch?v=pMggiOb18tc&t=290s)** more work. And then if you can connect it to what you do afterwards, review and deploy, that's how you help it land much more work. So with all of this, of course, we can move much faster.

**[04:59](https://www.youtube.com/watch?v=pMggiOb18tc&t=299s)** But to me, as a product person, the most exciting thing is actually that we make better decisions around what to build. For instance, we try, we prototype many more ideas, and we spend much more time with users.

**[05:10](https://www.youtube.com/watch?v=pMggiOb18tc&t=310s)** So yes, that's all of you. So wanted to pause and just give you all a big thank you, both for the love and the constructive feedback. I would say it's safe to say that we, Codex, and actually the entire industry wouldn't be here without you.

**[05:25](https://www.youtube.com/watch?v=pMggiOb18tc&t=325s)** Yeah. Thank you so much for all the feedback. We're constantly listening to all of you. [audience applauding] Thank you.

**[05:30](https://www.youtube.com/watch?v=pMggiOb18tc&t=330s)** Okay. So the models are getting really good. I would say if you pick like a medium-length computer task and you give me and the model the same amount of time to get that task done, probably, at least in my case, the model will do a better job than me for the average task.

**[05:48](https://www.youtube.com/watch?v=pMggiOb18tc&t=348s)** And so, okay, we're, we're getting these models, you know, in some ways they're smarter than us. They can do almost anything. How should we shape that? What should the products that we use feel like?

**[05:57](https://www.youtube.com/watch?v=pMggiOb18tc&t=357s)** And so to answer that, we look to our mission. The part of it here that I've got up is, you know, AGI that benefits all of humanity. And I think in order to do this, there are two main questions that I think about now.

**[06:09](https://www.youtube.com/watch?v=pMggiOb18tc&t=369s)** One is, how do we set up the agents to actually do things in the world? So what can they do? You know, gradually agents are getting connected to more and more things.

**[06:16](https://www.youtube.com/watch?v=pMggiOb18tc&t=376s)** Then where do they run? More on that later. And then the other question is: how do we use these agents? For us, you know, what, what should the product feel like around them?

**[06:24](https://www.youtube.com/watch?v=pMggiOb18tc&t=384s)** And for us, the goal is squarely not to automate engineers. Instead, the, the product shape that we want is one that maximally empowers engineers. So, you know, if we think about what that product shape is, we actually think it's pretty simple.

**[06:38](https://www.youtube.com/watch?v=pMggiOb18tc&t=398s)** I, I read a lot of sci-fi and, you know, watch superhero movies, and I actually think that the, the simple ideas in there are approximately right. So there are two modalities, roughly.

**[06:48](https://www.youtube.com/watch?v=pMggiOb18tc&t=408s)** Chat. I actually think-- I know some people think chat is dead. I think chat is underrated. Uh, and some kind of hands-on experience. So what you want is a single entity that you can ask for help with anything, anywhere, and then you want a si-- a powerful, collaborative UI that you can use when you want to inspect,

**[07:07](https://www.youtube.com/watch?v=pMggiOb18tc&t=427s)** steer, or shape things yourself. And so I had Codex image gen me an illustration of this to help understand when you might wanna use these things. And so my analogy for you-- Yeah, I hope you like the image gen.

**[07:19](https://www.youtube.com/watch?v=pMggiOb18tc&t=439s)** Uh, my analogy for you would be it's just like working with a team. Most of the time, you're just talking about stuff, and your team is just doing stuff.

**[07:27](https://www.youtube.com/watch?v=pMggiOb18tc&t=447s)** You don't actually wanna watch over the shoulder or, like, have to walk over to the workbench of your teammate for every single unit of work. Mostly, you just wanna talk and let them cook.

**[07:35](https://www.youtube.com/watch?v=pMggiOb18tc&t=455s)** And then every now and then, you wanna dig in and really dig in all the way to the weeds of things and dig into that problem together. And for us, as we build product, we have this idea that we want to make it so that you can retain this feeling of mastery of the work that we're doing,

**[07:49](https://www.youtube.com/watch?v=pMggiOb18tc&t=469s)** because that's really powerful. We don't want to make it feel like, actually, it's really hard to, like, get to the details and, like, you know, disassemble the hardware in this case.

**[07:57](https://www.youtube.com/watch?v=pMggiOb18tc&t=477s)** So the way that we're bringing to this to life is just the beginning, but this is why we built the Codex app. You get a very simple chat interface that you can use for coding and for anything else, and, you know, you can have a conversation and then go as deep as you want.

**[08:10](https://www.youtube.com/watch?v=pMggiOb18tc&t=490s)** So in the case here, we have Romain's predicted score of this upcoming World Cup match.

**[08:15](https://www.youtube.com/watch?v=pMggiOb18tc&t=495s)** I hope I'm right. [chuckles] I hope I'm right. We'll see. [chuckles]

**[08:19](https://www.youtube.com/watch?v=pMggiOb18tc&t=499s)** Okay. Um, and what you can do here is you could go in and you can point at a very specific thing and say, "Hey, I want you to make this change," or you can make this change yourself.

**[08:27](https://www.youtube.com/watch?v=pMggiOb18tc&t=507s)** And a fun story here is that actually, I remember pitching some of you who I know are in the audience, uh, this idea before we started, and I was told squarely, like, "We-- I will never use such a tool.

**[08:38](https://www.youtube.com/watch?v=pMggiOb18tc&t=518s)** I will never leave my terminal, uh, or Vim or Emacs." Um, but actually, those people are now using it. And even internally, like, within our team, there were a lot of questions like, "Why should we build this?"

**[08:49](https://www.youtube.com/watch?v=pMggiOb18tc&t=529s)** People love the CLI, they love the IDE, and it's a little subtle, but our take is that you can't really build that collaborative interface for any kind of work in a CLI.

**[08:58](https://www.youtube.com/watch?v=pMggiOb18tc&t=538s)** It's mostly chat. And then in IDE, the order is wrong, so you're starting with the code, but now it's time to transition to, like, working with teammates where you chat first, then you dig in when you need it.

**[09:09](https://www.youtube.com/watch?v=pMggiOb18tc&t=549s)** Totally. And we're moving really fast on this, on the product surface and the model layer, of course, but we're also trying to keep pace with all of you, right?

**[09:17](https://www.youtube.com/watch?v=pMggiOb18tc&t=557s)** Honestly, half the time I open X, I see someone in this room doing something that I had not realized Codex could actually do. And honestly, this is what pioneers do.

**[09:26](https://www.youtube.com/watch?v=pMggiOb18tc&t=566s)** You guys experiment, you set up tools for yourself, for your team, and in turn, we get inspired. We learn from you, and eventually, everyone benefits. And so we are helping-- uh, uh, you are helping us figure out, like, what to, uh, what to build next and also what the future of engineering should look like.

**[09:42](https://www.youtube.com/watch?v=pMggiOb18tc&t=582s)** But for that to work, one thing that we, we really care about is that Codex cannot be a closed product that only OpenAI can improve. So we've intentionally designed Codex as a set of layers that anyone can build on.

**[09:54](https://www.youtube.com/watch?v=pMggiOb18tc&t=594s)** And we wanna show you a little bit of that stack today and how it, it, it manifests.

**[09:59](https://www.youtube.com/watch?v=pMggiOb18tc&t=599s)** First, it starts with the model, and Alexander showed how quickly we're progressing on models. And you guys use these models through the Responses API, and guess what? This is how we build the Codex app, right?

**[10:09](https://www.youtube.com/watch?v=pMggiOb18tc&t=609s)** We use the same models and through the same API. And we actually are building on the same thing that we give to developers, and when Codex needs something new, we always try to bake it into the API first so you can benefit as well.

**[10:22](https://www.youtube.com/watch?v=pMggiOb18tc&t=622s)** One example recently was compaction. Codex needed a way to compact long contexts for long-running tasks, and so we built that into the API. So that means your agents can use the same primitives that we build for ourselves.

**[10:35](https://www.youtube.com/watch?v=pMggiOb18tc&t=635s)** Moving on to the next layer, the Codex Harness is also open source, so you can inspect it, you can fork it, you can adapt it, and we also took the same approach with AGENTS.md.

**[10:45](https://www.youtube.com/watch?v=pMggiOb18tc&t=645s)** Instead of reinventing a new file format, uh, for Codex for, to follow instructions, we thought, let's pick a name that other agents can actually use as well. The models are the de-default in the, in the harness, the models from OpenAI, but they are not hard-coded in there, so if you wanna use an open model and keep the

**[11:01](https://www.youtube.com/watch?v=pMggiOb18tc&t=661s)** same agent loop, you can. And we also bring this Codex Harness into the post-training process of our models, so that means the models can learn to call tools and navigate an environment that's actually something that's open source.

**[11:15](https://www.youtube.com/watch?v=pMggiOb18tc&t=675s)** Now, take the OpenCode team, for instance. They actually were able to inspect how we have this, like, reference implementation, and they could reuse the parts that make sense to them or change entirely all the rest and make different choices.

**[11:28](https://www.youtube.com/watch?v=pMggiOb18tc&t=688s)** I know, for instance, they were trying to see how we did, like, sign-in with ChatGPT, and so they could look at the code a-and-and learn from it. And we think it's better than having developers reverse engineering how we build, uh, w- and, and how we launch.

**[11:43](https://www.youtube.com/watch?v=pMggiOb18tc&t=703s)** But now let's say, speaking of subscriptions, that we wanna go a level higher, and how you bring this harness into an app, and how do you let people sign in with their existing Codex subscription, for instance?

**[11:53](https://www.youtube.com/watch?v=pMggiOb18tc&t=713s)** Well, it turns out we had the same problem ourselves 'cause we wanted to build a VS Code extension and the Codex app, and we wanted to have a unified way to, like, actually control this harness.

**[12:02](https://www.youtube.com/watch?v=pMggiOb18tc&t=722s)** So we built app-server, and we also made that open source. And the app-server is not kind of a, a community adapter. It's really the path that we use for our own products, and you can use it too.

**[12:13](https://www.youtube.com/watch?v=pMggiOb18tc&t=733s)** Uh, Thomas, for instance, here, uh, AKA [REDACTED:username] on X, uh, he built his own native app for, uh, Codex called Codex Monitor before we even launched the Codex app, 'cause he could build that, uh, using the App Server.

**[12:25](https://www.youtube.com/watch?v=pMggiOb18tc&t=745s)** And now he works on our team, and he actually built, uh, Codex, uh, for iOS.

**[12:31](https://www.youtube.com/watch?v=pMggiOb18tc&t=751s)** And moving up the stack at the app layer, we also wanna make sure that innovation is not blocked on our own ideas. And so we build extensible primitives here, uh, like the in-app browser that we showed on the screen and plugins.

**[12:44](https://www.youtube.com/watch?v=pMggiOb18tc&t=764s)** So if you take, for instance, browser_use and computer_use, these were built as plugins using the same extension points that we have available for, for all of you. And lastly, we also recently built role-specific plugins for Codex, say, to make it easier to, to customize for people who work in data science or design, for instance.

**[13:04](https://www.youtube.com/watch?v=pMggiOb18tc&t=784s)** And these plugins are also open source, so you can see under the hood and get inspired from them if that's useful. Our goal is really to keep making this as open and flexible as we can, and the best part is people can use their existing subscription in more and more places, from OpenCode, Pi, Droid, OpenClaw, to

**[13:21](https://www.youtube.com/watch?v=pMggiOb18tc&t=801s)** even Xcode and JetBrains as IDEs. And you can see how they're becoming quite a meaningful part of how people use these tools, and that's really why we wanna care about building this open ecosystem with all of you.

**[13:33](https://www.youtube.com/watch?v=pMggiOb18tc&t=813s)** So really, if there's one thing I want you to take away from this section and this stack, it's this: we're not building one system for OpenAI and a second system that's simplified for developers.

**[13:43](https://www.youtube.com/watch?v=pMggiOb18tc&t=823s)** At every layer, we actually use the thing that we give to you. And we want to thank all of you, 'cause every time you fork the harness, every time you find the edge of capabilities of the models, it means we get to learn and improve.

**[13:55](https://www.youtube.com/watch?v=pMggiOb18tc&t=835s)** And honestly, with seven thousand of the finest AI engineers in this room today, I'm confident that all of you will define a lot of how we, uh, will experience AI and how the world will experience AI in the future.

**[14:07](https://www.youtube.com/watch?v=pMggiOb18tc&t=847s)** So thank you. [audience applauding]

**[14:14](https://www.youtube.com/watch?v=pMggiOb18tc&t=854s)** I wanna give a shout-out to whoever over there is injecting energy. [laughs] That's you? Okay, thank you so much. Um, so with all of your help, we are making agents explosively useful.

**[14:25](https://www.youtube.com/watch?v=pMggiOb18tc&t=865s)** Um, and so now the question is: how do we get value out of them? And, you know, that's not token maxing. We have a term for this that maybe you use as well.

**[14:34](https://www.youtube.com/watch?v=pMggiOb18tc&t=874s)** I don't know, is it on screen? Value maxing. So, you know, when we talk to engineering leaders, most of the conversation is about some themes relating to the idea of value maxing.

**[14:43](https://www.youtube.com/watch?v=pMggiOb18tc&t=883s)** So we're gonna walk you through a few common topics that come up, some things where we've already made a lot of progress, and some things where actually there's a lot more progress to still be made.

**[14:51](https://www.youtube.com/watch?v=pMggiOb18tc&t=891s)** So the first one of these is cost efficiency. Everyone wants frontier intelligence. Pick your favorite eval. You want the best model. So with Terminal-Bench here, for instance, that's GPT-5.6 Sol, and like I said, we can't wait for you to have it.

**[15:07](https://www.youtube.com/watch?v=pMggiOb18tc&t=907s)** But okay, you also want as much intelligence as you can get, and that's where efficiency comes in. Cost efficiency has been a focus for us for quite some time, and the results are continuing to pay off.

**[15:18](https://www.youtube.com/watch?v=pMggiOb18tc&t=918s)** So for example, GPT-5.6 Terra, I think it's in like dark blue in there, brings GPT-5.5-level intelligence but at half the cost. And Luna there beats some pretty notable models in this eval, but at only $1 per million input tokens and $6 per million output tokens.

**[15:37](https://www.youtube.com/watch?v=pMggiOb18tc&t=937s)** I'll leave it up to you to compare those costs, but that is insane value.

**[15:41](https://www.youtube.com/watch?v=pMggiOb18tc&t=941s)** Yeah, we re- we really can't wait to, uh, to see all of you build, uh, with GPT-5.6 and these new family of models. Now, the next thing I wanna touch on is speed, right?

**[15:49](https://www.youtube.com/watch?v=pMggiOb18tc&t=949s)** GPT-5.3-Codex-Spark showed you what speed can unlock, but we also know that you all want frontier intelligence. You don't wanna have a model that's, like, not as great as what you can operate at the very best.

**[16:01](https://www.youtube.com/watch?v=pMggiOb18tc&t=961s)** Well, this is GPT-5.6 Sol running on Cerebras, the frontier intelligence at now 750 tokens a second. We can't wait to see what you can build with this next month.

**[16:12](https://www.youtube.com/watch?v=pMggiOb18tc&t=972s)** And honestly, to put that in perspective, this is kind of like having a pretty substantial PR written in like 10 seconds. And it's not just about getting one answer faster, right?

**[16:22](https://www.youtube.com/watch?v=pMggiOb18tc&t=982s)** It's about what can you do with that speed. You can think about an agent taking different approaches, maybe like five or six in parallel, maybe like, you know, coming back and picking the best one in the time it would have taken to not even generate just one.

**[16:36](https://www.youtube.com/watch?v=pMggiOb18tc&t=996s)** So we really can't wait to see what that can unlock when you have frontier intelligence, the very best at that speed. It really starts to feel less like waiting for an AI to respond and much more like a coworker that's, like, already showing you the results as it goes.

**[16:51](https://www.youtube.com/watch?v=pMggiOb18tc&t=1011s)** Speaking of working with coworkers, um, can I get a show of hands, who, who is familiar with this kind of sight in offices?

**[16:59](https://www.youtube.com/watch?v=pMggiOb18tc&t=1019s)** Okay. Okay, wow, a lot of you are very well-behaved. At least some people up front. Um, so yeah. A lot of people are keeping their laptops open so that agents can keep working.

**[17:09](https://www.youtube.com/watch?v=pMggiOb18tc&t=1029s)** And this is funny, but, you know, what we really want is to be able to shut our computers, um, and we wanna be able to run many tasks in parallel, isolated on their own box.

**[17:20](https://www.youtube.com/watch?v=pMggiOb18tc&t=1040s)** Now, we've been actually aiming at this from the start. Our first major launch was Codex Cloud, and it is due for some major upgrades coming soon. But better yet, as we think about this, the future shouldn't have this awkward distinction between, like, a local task and a cloud task, and you have to decide where to run everything.

**[17:40](https://www.youtube.com/watch?v=pMggiOb18tc&t=1060s)** Really, what you should have is kinda going back to what I was saying earlier. You should just have an agent, you talk to it wherever, whenever, about anything, and it should figure out, "Okay, what do I need to do?

**[17:50](https://www.youtube.com/watch?v=pMggiOb18tc&t=1070s)** Which environment is right for my work?" And use whatever is available.

**[17:53](https://www.youtube.com/watch?v=pMggiOb18tc&t=1073s)** In fact, Theo made this prediction over the weekend on this very topic, and it's a pretty acute tweet. Like, Alex, what do you think? Sooner or later than six months?

**[18:02](https://www.youtube.com/watch?v=pMggiOb18tc&t=1082s)** I think the-- not, maybe not the exact details, but the vibe of this tweet, much sooner than six months.

**[18:07](https://www.youtube.com/watch?v=pMggiOb18tc&t=1087s)** Yeah, I mean, at, at the pace at which everything is go- is going, I would not be surprised if it's sooner indeed. Um, well, so now- You might be wondering, where's the live demo today?

**[18:17](https://www.youtube.com/watch?v=pMggiOb18tc&t=1097s)** Uh, well, for this AI Engineer, we wanted to do something a little different this time around. And we think it's a very unique moment for all of us to kinda reimagine how we work and how we build.

**[18:29](https://www.youtube.com/watch?v=pMggiOb18tc&t=1109s)** And so we wanted to bring a special guest who has bent what's possible with agents and really has pushed us to be more AGI-pilled, uh, at OpenAI. So with that, please welcome to the stage, the Clawfather, Peter Steinberger. [audience cheering and applauding]

**[18:50](https://www.youtube.com/watch?v=pMggiOb18tc&t=1130s)** Peter, take it away.

**[18:51](https://www.youtube.com/watch?v=pMggiOb18tc&t=1131s)** Thank you, all. [audience cheering] Good morning, everyone. You know, I love this picture because it reminds me just how much has changed in a few months. I was juggling ten or more terminal windows, always waiting for one of them to finish so I could steer the agent and queue new work.

**[19:16](https://www.youtube.com/watch?v=pMggiOb18tc&t=1156s)** In, in January, that felt like peak productivity. Today, it feels a little bit silly. I thought I was orchestrating. Really, I was polling. I was the scheduler, the router, and the memory.

**[19:33](https://www.youtube.com/watch?v=pMggiOb18tc&t=1173s)** You know, at first, I paired with one agent. With ten terminals, I was no longer pairing. I was managing ten direct reports. Now, I mostly talk to a long-running manager, which delegates work to a team.

**[19:50](https://www.youtube.com/watch?v=pMggiOb18tc&t=1190s)** For tricky work, I can still drop down and pair directly with a worker, but my default changed. I manage the manager of a small company of agents.

**[20:02](https://www.youtube.com/watch?v=pMggiOb18tc&t=1202s)** Three changes made that possible. Number one, server-side compaction made long-running tasks reliable enough that I stopped optimizing around fresh se- sessions.

**[20:16](https://www.youtube.com/watch?v=pMggiOb18tc&t=1216s)** Coordination lets one thread create and steer the right projects. And third, automation can wake the same manager when something happens. So we have persistent context, delegation, and triggers.

**[20:32](https://www.youtube.com/watch?v=pMggiOb18tc&t=1232s)** There's your loop. And once the loop starts working, you discover the next problem. The bottleneck keeps moving. You know, last year, I was primarily constrained by tokens.

**[20:49](https://www.youtube.com/watch?v=pMggiOb18tc&t=1249s)** Now, I fixed that by joining OpenAI. [audience laughing] I know, I know, this strategy does not scale.

**[20:58](https://www.youtube.com/watch?v=pMggiOb18tc&t=1258s)** Then my constraint shifted to token, uh, compute.

**[21:04](https://www.youtube.com/watch?v=pMggiOb18tc&t=1264s)** All these threads run at the same time, and my MacBook starts sounding like a jet engine. That's mostly fixed by using test boxes, so agents can run tests on a separate machine.

**[21:19](https://www.youtube.com/watch?v=pMggiOb18tc&t=1279s)** Now, I'm primarily constrained by attention. And unlike tokens or compute, I can't simply add more of it. So the most important skill is today is deciding where to spend it.

**[21:36](https://www.youtube.com/watch?v=pMggiOb18tc&t=1296s)** Are you still staring at the agent while the code flies by?

**[21:41](https://www.youtube.com/watch?v=pMggiOb18tc&t=1301s)** Yeah. [laughs]

**[21:43](https://www.youtube.com/watch?v=pMggiOb18tc&t=1303s)** I know, I know it's, it, it feels cool, but- [laughing]

**[21:47](https://www.youtube.com/watch?v=pMggiOb18tc&t=1307s)** With the earlier models, this was necessary. You know, you, you, you, you see the agent going a direction you don't like, you hit Escape, you steer it, you steer it back.

**[21:57](https://www.youtube.com/watch?v=pMggiOb18tc&t=1317s)** But the latest generation of models is so good at understanding intent that it's a little bit of a waste of time to watch the agent generate code.

**[22:08](https://www.youtube.com/watch?v=pMggiOb18tc&t=1328s)** Imagine someone files an issue on one of my open source projects. The manager wakes up, reads it against the project's goals, notes, and vision, and decides whether it might be a fit.

**[22:23](https://www.youtube.com/watch?v=pMggiOb18tc&t=1343s)** If it does, it creates a worker. That worker investigates, implements the change, runs the tests, and another agent can review the result. I don't need to watch those agents work or consume every intermediary message.

**[22:43](https://www.youtube.com/watch?v=pMggiOb18tc&t=1363s)** When the manager needs me, it returns a PR, the original issue, the proposed diff, maybe a video or even a, a running build I can VNC into. I review once, I re- leave a note, I maybe approve.

**[23:00](https://www.youtube.com/watch?v=pMggiOb18tc&t=1380s)** The loop continues, and it can land after the checks pass. The agent runs the inner execution loop. I set the direction, and I make decisions in the outer loop.

**[23:14](https://www.youtube.com/watch?v=pMggiOb18tc&t=1394s)** You know, Paul, Paul Salt is already running a version of this. He pinned his chief of staff. It wakes up every ten minutes, and it coordinates his GitHub work.

**[23:26](https://www.youtube.com/watch?v=pMggiOb18tc&t=1406s)** The agent creates threads in the sidebar so Paul can jump in whenever the work needs additional steering.

**[23:34](https://www.youtube.com/watch?v=pMggiOb18tc&t=1414s)** And you know, once the manager is long-lived, tying it to a laptop just feels wrong. Codex can already move work between hosts. OpenClaw has a gateway and nodes. But neither feels like the final form.

**[23:54](https://www.youtube.com/watch?v=pMggiOb18tc&t=1434s)** I don't even wanna think where I work. My agent should be able to connect to any of my machines. They should know which work can be done

**[24:07](https://www.youtube.com/watch?v=pMggiOb18tc&t=1447s)** in the cloud or which work requires my local machine.

**[24:13](https://www.youtube.com/watch?v=pMggiOb18tc&t=1453s)** The manager shouldn't be a session trapped inside your app. It should be an agent that I can text, steer from Slack, or hear from wherever I am. Really, why can't I talk to my agent and have it design the whole loop for me?

**[24:32](https://www.youtube.com/watch?v=pMggiOb18tc&t=1472s)** We haven't solved that yet. Models are advancing faster than the harnesses and organizations around them. Designing those things is the next engineering problem, and that's where all of you come in.

**[24:49](https://www.youtube.com/watch?v=pMggiOb18tc&t=1489s)** The future is not twenty terminals. It's better loops. Let's build them. Thank you. [audience applauding] [outro music]
