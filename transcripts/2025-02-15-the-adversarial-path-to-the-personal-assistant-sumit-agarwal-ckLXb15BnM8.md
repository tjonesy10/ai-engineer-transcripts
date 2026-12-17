---
title: "The Adversarial Path to the Personal Assistant: Sumit Agarwal"
video_id: "ckLXb15BnM8"
url: "https://www.youtube.com/watch?v=ckLXb15BnM8"
upload_date: "2025-02-15"
date_precision: "exact"
duration: "18:46"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3886
---

# The Adversarial Path to the Personal Assistant: Sumit Agarwal

[Watch on YouTube](https://www.youtube.com/watch?v=ckLXb15BnM8) · uploaded 2025-02-15 · 18:46 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/ckLXb15BnM8-adversarial-path-personal-assistant))

## Transcript

**[00:00](https://www.youtube.com/watch?v=ckLXb15BnM8&t=0s)** [upbeat music] Good afternoon, everyone.

**[00:15](https://www.youtube.com/watch?v=ckLXb15BnM8&t=15s)** God, I am so in love with generative AI. I don't think I've been this in love with anything since my [REDACTED:age]. I was a puppy. Uh, I love what Swig said at the last conference.

**[00:25](https://www.youtube.com/watch?v=ckLXb15BnM8&t=25s)** He said, "We're too late to explore the world, too early to explore space, but we're so lucky to be alive because we're the generation that gets to deliver on the promise of AI."

**[00:34](https://www.youtube.com/watch?v=ckLXb15BnM8&t=34s)** And we're all gonna make that promise come true for the world in a lot of different ways, and I wanna talk to you about one way that we at Ario are gonna make that promise come true, and it is by giving people back what I think is arguably the most precious commodity in the world, time.

**[00:51](https://www.youtube.com/watch?v=ckLXb15BnM8&t=51s)** Our goal at Ario is very simple. It's to give every single person that wants it one hour a day back in their lives. One real hour of things that they don't have to do.

**[01:01](https://www.youtube.com/watch?v=ckLXb15BnM8&t=61s)** Because there's so much that we have to do that isn't fun, that still has to get done.

**[01:06](https://www.youtube.com/watch?v=ckLXb15BnM8&t=66s)** I love this quote that someone put out. It's an author named Joanna. "I don't want AI to write poetry. I want it to do my laundry so that I can do the wonderful and beautiful creative things."

**[01:16](https://www.youtube.com/watch?v=ckLXb15BnM8&t=76s)** We love it so much that we got her permission to stick it on our homepage. This, I think, is what captures the real potential of what gen AI can do for people.

**[01:24](https://www.youtube.com/watch?v=ckLXb15BnM8&t=84s)** We're gonna deliver on this promise in a way that you've all heard about before, but there are gonna be some riffs that we talk about throughout the, uh, throughout the session.

**[01:31](https://www.youtube.com/watch?v=ckLXb15BnM8&t=91s)** We're building an AI-powered personal assistant. Not an executive assistant for busy executives that have lots of money, but a personal assistant that helps ordinary people in their lives. Now, you've heard a lot about that technology and that capability.

**[01:45](https://www.youtube.com/watch?v=ckLXb15BnM8&t=105s)** I'm gonna tell you how ours is a little bit different.

**[01:48](https://www.youtube.com/watch?v=ckLXb15BnM8&t=108s)** We're announcing today that we've raised $16 million to make our version of this come true. I'm gonna tell you why. Thank you so much. [audience applauding] I'll tell you why investors are so excited about that.

**[02:00](https://www.youtube.com/watch?v=ckLXb15BnM8&t=120s)** Our system is very simple. The foundation of the system is something we call adversarial ETL, the ability to get users' data, every Google search, every Facebook post, every DoorDash order, every Strava run, every Instagram, everything that they do online, even though the large systems that have that data don't actually want you to get it out.

**[02:21](https://www.youtube.com/watch?v=ckLXb15BnM8&t=141s)** I don't know how many of you have actually gotten a few hundred meg of your data out of those systems, but I bet that the percentage is less than one percent.

**[02:28](https://www.youtube.com/watch?v=ckLXb15BnM8&t=148s)** So we start with adversarial ETL as the foundation of our system, aggregate all of that user data on behalf of a user, then we build an agent architecture on top of that.

**[02:39](https://www.youtube.com/watch?v=ckLXb15BnM8&t=159s)** The LLM, the RAG, data management. We package all of that up in use cases that are simple and make sense to users that add value in their lives. So I'm gonna talk about as many of those components as I can in the time that we have remaining.

**[02:52](https://www.youtube.com/watch?v=ckLXb15BnM8&t=172s)** And before we dive in, I wanna tell you that I'm as tired as you are of rosy visions of the future that are ultimately mirages and fall flat on demo day.

**[03:00](https://www.youtube.com/watch?v=ckLXb15BnM8&t=180s)** So everything that I'm gonna show you today works, mostly. [audience laughing]

**[03:06](https://www.youtube.com/watch?v=ckLXb15BnM8&t=186s)** If you try it a couple of times, it should work for you. To that end, you can go to our iOS app in the App Store. You can take a photo of this.

**[03:13](https://www.youtube.com/watch?v=ckLXb15BnM8&t=193s)** It'll be online. The URL is heyario.com, and you can download it now, you can download it tonight, and you can play with these capabilities.

**[03:22](https://www.youtube.com/watch?v=ckLXb15BnM8&t=202s)** So let's start with the very first and most important thing, getting the data out and understanding the user.

**[03:30](https://www.youtube.com/watch?v=ckLXb15BnM8&t=210s)** I'm gonna show you a few examples of what we do and how we orchestrate this data from data sources like Google Calendar, Amazon, DoorDash, and a few others. Two quick notes.

**[03:39](https://www.youtube.com/watch?v=ckLXb15BnM8&t=219s)** Data privacy. One hundred percent of this data belongs to you. It actually belongs to you whether or not I say it. We simply acknowledge and respect that fact. We take no rights in the data.

**[03:49](https://www.youtube.com/watch?v=ckLXb15BnM8&t=229s)** We never move the data. It's your data. You have full CRUD, you're technical people. You can create it, you can read it, you can update it, you can delete it.

**[03:57](https://www.youtube.com/watch?v=ckLXb15BnM8&t=237s)** You have full ownership of the data. Uh, we will operate on it at your instruction to create value for you if you want. Second, when you use the app, I need to apologize in advance that connecting data sources is hard.

**[04:10](https://www.youtube.com/watch?v=ckLXb15BnM8&t=250s)** There is no easy way to deal with that from an authentication, authorization point of view. It is just painful, but if you suffer through that, there'll be some pots of gold at the end of the rainbow that I think are interesting.

**[04:20](https://www.youtube.com/watch?v=ckLXb15BnM8&t=260s)** With that said, I wanna show you the very first thing that we do after a user has downloaded our app and gone through, you know, one, two, three minutes or so of a little bit of friction in connecting their data sources.

**[04:31](https://www.youtube.com/watch?v=ckLXb15BnM8&t=271s)** We generate for them, and this is my co-founder Mung Mung's, uh, application, a data portrait. So that's not a random piece of generative AI artwork. That's a data portrait that represents her and reflects back to her things that she cares about and likes.

**[04:44](https://www.youtube.com/watch?v=ckLXb15BnM8&t=284s)** She loves photography. She has an SLR in her hands. She does drone photography. She has a young child, their toys, little bikes in the background. She's a big avid hiker with her husband.

**[04:53](https://www.youtube.com/watch?v=ckLXb15BnM8&t=293s)** So all of these facts about who she is and how we reflect back to her things about her come from her data, come from the various data sources that we have.

**[05:02](https://www.youtube.com/watch?v=ckLXb15BnM8&t=302s)** I'm gonna take you into a little bit of a wall of text, but that's what happens when you click Read More. We show the user all about themselves, what we've learned.

**[05:09](https://www.youtube.com/watch?v=ckLXb15BnM8&t=309s)** So she has been taking a lot of daycare appointments because she has to put her son in daycare. Uh, she likes going to Japanese restaurants with her husband. Uh, she has been ordering particular things in DoorDash from certain restaurants, and so those kinds of things are now captured in her profile and can inform her engagement with the

**[05:27](https://www.youtube.com/watch?v=ckLXb15BnM8&t=327s)** system. So all of the things that I'm showing you are auto-magically derived. You can edit these profiles. You can edit these forms. You can correct things that we've gotten wrong, and I'll show you a few things that we've gotten wrong.

**[05:39](https://www.youtube.com/watch?v=ckLXb15BnM8&t=339s)** But you also don't have to do that work. So there's no intake form, there's no essay, there's no 20 questions that just immediately go stale when you're done. It's an ever-evolving, ever-updating profile and understanding of you.

**[05:51](https://www.youtube.com/watch?v=ckLXb15BnM8&t=351s)** Let's click into this one for a second. There's that daycare thing again. Her son, Hunter, is really into Legos and trains. She took him recently to the California Academy of Art-

**[06:00](https://www.youtube.com/watch?v=ckLXb15BnM8&t=360s)** On Amazon, she bought for him sand toys and rash guards because they're planning trips to the Santa Cruz or to the beach. Uh, we guessed in here that he goes to kindergarten.

**[06:08](https://www.youtube.com/watch?v=ckLXb15BnM8&t=368s)** He's a little younger than that, so we're a little off on that. The precision is hard. Uh, and at the bottom, her mom is trying to avoid, uh, high-sugar foods because there's a glucose intake medical issue.

**[06:18](https://www.youtube.com/watch?v=ckLXb15BnM8&t=378s)** So these are the kinds of details that you pick up from people based on their data, on their Google searches, on the things that they tell the system explicitly in conversation, and then you use these things to serve the user much more effectively.

**[06:30](https://www.youtube.com/watch?v=ckLXb15BnM8&t=390s)** I'm not gonna take you through every single one of our data sources. That would take too much time. We do it with Amazon. We do it with DoorDash, right?

**[06:36](https://www.youtube.com/watch?v=ckLXb15BnM8&t=396s)** We extract an understanding of you to build that profile from each data source that you connect. We do it from your Twitter profile. We understand what you like to read, who you like to follow, who follows you, et cetera, et cetera.

**[06:47](https://www.youtube.com/watch?v=ckLXb15BnM8&t=407s)** So there's one last component that's not a data source, but it's memory. Based on the conversations that you have with the system, based on explicit things that you tell the system, like, "Hey, would you please remember..."

**[06:57](https://www.youtube.com/watch?v=ckLXb15BnM8&t=417s)** or, "I'm interested in XYZ," the system will remember important things about you in a separate section called Memory that you can go and edit and update. Uh, and I've compared this to ChatGPT, and I find that ours is a lot more robust.

**[07:10](https://www.youtube.com/watch?v=ckLXb15BnM8&t=430s)** We've put a lot more time and energy into tuning what needs to be remembered, and we're very excited about what this enables, and I'll show you how it comes into play in a minute.

**[07:17](https://www.youtube.com/watch?v=ckLXb15BnM8&t=437s)** So now we're gonna move to demos, and I'm not quite as brave as Emil, and so all of my demos are the real product, but they're just videos of the product so that I don't have to worry about them not working right now.

**[07:27](https://www.youtube.com/watch?v=ckLXb15BnM8&t=447s)** So here's the first one. Let's hit play. This is now a Copilot example in which we're gonna run one of the tiles that Copilot likes to promote, and we're gonna run that exact same query in Ario.

**[07:40](https://www.youtube.com/watch?v=ckLXb15BnM8&t=460s)** So this is the tile that says, "Where's a sunny, warm place I can travel to right now?" Copilot says, "You can go to Belize. Here's why. It's got beautiful beaches.

**[07:47](https://www.youtube.com/watch?v=ckLXb15BnM8&t=467s)** You can go to Mexico. You can go to Key West, Florida."

**[07:52](https://www.youtube.com/watch?v=ckLXb15BnM8&t=472s)** I would call this response really little more than Google Plus Plus. It's a natural language interface on a Google query that may as well say, "Top warm places to visit."

**[08:02](https://www.youtube.com/watch?v=ckLXb15BnM8&t=482s)** Like, it's fairly unanchored in anything that's likely to be highly relevant for you. Those are nice places to visit, but it's just a sort of hodgepodge of nice places to visit.

**[08:11](https://www.youtube.com/watch?v=ckLXb15BnM8&t=491s)** When you run that exact same query in Ario, you get something that's a lot more tuned to your interests and your likes, and the system even tells you why.

**[08:19](https://www.youtube.com/watch?v=ckLXb15BnM8&t=499s)** You might wanna go to Maui because of your love of Asian food and because of the activities there that are relevant to you. You might wanna go to San Diego because they have Legoland and you've been buying Lego toys for your son.

**[08:29](https://www.youtube.com/watch?v=ckLXb15BnM8&t=509s)** You might wanna go to Miami because there are certain things that you've been doing lately that match the things you've been doing in the Bay Area, and so on and so forth.

**[08:36](https://www.youtube.com/watch?v=ckLXb15BnM8&t=516s)** So it's early days, but you can see that adding a lot of personal data to that query allows us to give you far more intelligent, far more t- uh, tailored and tuned recommendations, and we haven't really even begun.

**[08:50](https://www.youtube.com/watch?v=ckLXb15BnM8&t=530s)** Oh, next slide. You can imagine that where this goes next. Find something that matches my schedule. Find something that harmonizes between Grandma, my husband, and me. Find something that matches my budget because you know what my budget is.

**[09:04](https://www.youtube.com/watch?v=ckLXb15BnM8&t=544s)** So as we add more and more data sources, we're able to perform more and more sophisticated queries that go way beyond just saying, "You should go to San Diego because you like Legos."

**[09:13](https://www.youtube.com/watch?v=ckLXb15BnM8&t=553s)** That's fairly easy. I would call that practically a string matching query. But how do you get to something that demonstrates an understanding of your life and gives you much better results as a result of that?

**[09:23](https://www.youtube.com/watch?v=ckLXb15BnM8&t=563s)** We'll do one more example. So here's a query that we ran in ChatGPT versus the one that we ran in Ario. This is one of the promoted tiles there.

**[09:39](https://www.youtube.com/watch?v=ckLXb15BnM8&t=579s)** Oh, we're having some networking here. Help me create a personalized morning routine. So this is a failure mode of AI that I call 20 questions. It's not very fun.

**[09:49](https://www.youtube.com/watch?v=ckLXb15BnM8&t=589s)** You ask a question, but really the response is a whole series of questions. By the time you're done answering all of those questions, you may as well filled out an intake form.

**[09:57](https://www.youtube.com/watch?v=ckLXb15BnM8&t=597s)** You can get that kind of a recommendation just by going anywhere. I mean, you can go to, uh, any number of websites that offer you the ability to sort of create routines if you're willing to answer so many questions.

**[10:06](https://www.youtube.com/watch?v=ckLXb15BnM8&t=606s)** You run a query like that in Ario, and you get a much different response.

**[10:11](https://www.youtube.com/watch?v=ckLXb15BnM8&t=611s)** So we type that same thing in, "Help me create a personalized morning routine that will boost my productivity." Great.

**[10:20](https://www.youtube.com/watch?v=ckLXb15BnM8&t=620s)** So you get kind of a play-by-play schedule. 7:00 AM, wake up. That's tuned to the time that this user actually wakes up. Hydration and light stretching. That's because there's a record of the kind of exercise this person does.

**[10:32](https://www.youtube.com/watch?v=ckLXb15BnM8&t=632s)** They actually do a small amount of exercise, only 20 minutes. Quick workout from 7:10 to 7:30.

**[10:38](https://www.youtube.com/watch?v=ckLXb15BnM8&t=638s)** We'll keep going. Shower and get ready. The food recommendations are based on what that user orders for actual food, actual ingredients based on the things that they like from DoorDash.

**[10:49](https://www.youtube.com/watch?v=ckLXb15BnM8&t=649s)** So you can see that adding in all of this personal context really, really takes us from what I like to call Google Plus Plus to something that is far more relevant, something that feels like it knows you.

**[11:04](https://www.youtube.com/watch?v=ckLXb15BnM8&t=664s)** I'm gonna skip two of the demos in the interest of time, and we're gonna get to the part where you guys figure out how you use this. We do the same thing in Gemini versus Ario.

**[11:13](https://www.youtube.com/watch?v=ckLXb15BnM8&t=673s)** I wanna show you one more that we really like. Uh, one of the use cases that we like to work on is busy people, busy parents that are managing complex households and lives.

**[11:22](https://www.youtube.com/watch?v=ckLXb15BnM8&t=682s)** Some of you that have children might be familiar with a schedule like this, and even if you don't have schedules or children, rather, everyone has schedules, uh, you might have seen something like this, a lot of information densely packed in a single place.

**[11:33](https://www.youtube.com/watch?v=ckLXb15BnM8&t=693s)** You take a photo of something like this and you upload it into Ario, and you get all of the information on here published into your calendar. Now, that's just standard sort of knowledge extraction.

**[11:44](https://www.youtube.com/watch?v=ckLXb15BnM8&t=704s)** You've seen a lot of people talking about that. But we marry that with the context of your life. We know what all the conflicts are on your calendar. We identify those conflicts and we tell you 24 hours, 72 hours, and 7 days in advance.

**[11:58](https://www.youtube.com/watch?v=ckLXb15BnM8&t=718s)** So you can kind of set and forget. You put this large amount of information into the system and now there is an entity that's looking out for you. All of those entries are now scattered across the calendar.

**[12:08](https://www.youtube.com/watch?v=ckLXb15BnM8&t=728s)** I'm gonna show you one more little detail here. This is so typical of schools in particular. They publish the schedule and they don't even have nailed down the first day of school.

**[12:16](https://www.youtube.com/watch?v=ckLXb15BnM8&t=736s)** So they're gonna tell you in email later. So you sort of live in fear of not even being able sh- being able to be sure of when the first day of school is.

**[12:24](https://www.youtube.com/watch?v=ckLXb15BnM8&t=744s)** And so you'll see that both of those calendar entries are on the schedule because the most important thing is holding them. You can figure out which one to let go of later.

**[12:32](https://www.youtube.com/watch?v=ckLXb15BnM8&t=752s)** And, oops, in the next version, uh, which is gonna roll out in the next four to six weeks, Ario will sit in your inbox and monitor your email for that particular thing.

**[12:42](https://www.youtube.com/watch?v=ckLXb15BnM8&t=762s)** We can't broadly monitor email yet. That's a little hard. That's a big problem, but we're special casing one category of information at a time, and a big one is where your kids are going to be, where you need to be.

**[12:53](https://www.youtube.com/watch?v=ckLXb15BnM8&t=773s)** So things like scheduling, things like the first day of school are actually gonna be monitored in the system, and then that incorrect calendar entry will be dynamically removed, you'll be notified, and now you know.

**[13:02](https://www.youtube.com/watch?v=ckLXb15BnM8&t=782s)** So the idea is to take some of this unnecessary headache of keeping track of all this disparate information away from you.

**[13:11](https://www.youtube.com/watch?v=ckLXb15BnM8&t=791s)** So I wanna share, uh, a couple of very, very high-level insights on RAG that we've been generating as we build these tools out. So I've shown you getting some data out, I've shown you orchestrating that data on behalf of the user, and I've shown you some use cases.

**[13:25](https://www.youtube.com/watch?v=ckLXb15BnM8&t=805s)** So rule number one of building tools and systems with LLMs is avoid the LLM at all costs. In other words, do as much data enrichment, as much processing, as much heavy lifting as you can with old, baked, cheap, reliable tools.

**[13:41](https://www.youtube.com/watch?v=ckLXb15BnM8&t=821s)** I'll give you one micro example. We were working with Strava data, which has a start time and an end time. Start the run at 1:05 PM, end the run at 2:00 PM.

**[13:49](https://www.youtube.com/watch?v=ckLXb15BnM8&t=829s)** How many minutes did I run? Who's fast with math? [snaps fingers] 55 minutes. But there was no column in the Strava data that said total runtime. So we would ask the LLM, "How long did this user run?"

**[13:59](https://www.youtube.com/watch?v=ckLXb15BnM8&t=839s)** And its first response would be, "Oh my God, it is unknowable how many minutes this user ran." Like, nobody on Earth can figure this out. And then we would give it an instruction.

**[14:07](https://www.youtube.com/watch?v=ckLXb15BnM8&t=847s)** We'd consume precious real estate in our prompt, and those budgets are small. We'd consume that real estate to say, "Hey, by the way, why don't you try manipulating various columns?"

**[14:17](https://www.youtube.com/watch?v=ckLXb15BnM8&t=857s)** We wouldn't say, "Subtract column 17 from column four." That's very prescriptive. We would give it a general instruction, like, "Try manipulating the columns and seeing if the relationship between them might give you a clue as to what the user wants."

**[14:28](https://www.youtube.com/watch?v=ckLXb15BnM8&t=868s)** And then it would come back and say, "Oh my God, thank you for that tip. That was amazing. I figured out that I could subtract end time from start time, and indeed you've run 55 minutes."

**[14:37](https://www.youtube.com/watch?v=ckLXb15BnM8&t=877s)** But this is a bad use of LLM because that math is trivial. All kinds of actions that the LLMs can do when given enough subtle instructions and prompting are not appropriately or best done in the LLM.

**[14:49](https://www.youtube.com/watch?v=ckLXb15BnM8&t=889s)** So we've kind of taken, as an operating principle inside our company, use the LLM last. Try five ways, try seven ways, try nine ways of doing something before you resort to the LLM.

**[15:00](https://www.youtube.com/watch?v=ckLXb15BnM8&t=900s)** There's a time and a place for it, to do magic, but subtracting two columns worth of data is not that place. Second, search is still king. It's, uh, something that we've talked about for such a long time.

**[15:09](https://www.youtube.com/watch?v=ckLXb15BnM8&t=909s)** You know, we were just talking about Google in the earlier presentation. Um, but everything really becomes a complex search problem as you scale. And so just taking data and vector embedding it, just having this raw data available to your system doesn't do a good enough job.

**[15:23](https://www.youtube.com/watch?v=ckLXb15BnM8&t=923s)** So one of the things that we've shown you here is that we take raw data, like the DoorDash or the Amazon data, we turn that into profiles. We try to abstract that, and we try to give processed and refined data to the LLM as an input so that it can figure out how to strategize properly about how

**[15:38](https://www.youtube.com/watch?v=ckLXb15BnM8&t=938s)** to answer the question and only go down into the level of raw data when it really needs to. The more questions you can answer closer to the edge of the system, closer to the LLM, without having to go all the way back to your raw data, the better off you'll be.

**[15:51](https://www.youtube.com/watch?v=ckLXb15BnM8&t=951s)** And lastly, make sure that you present the right data at the right time. Having a whole lot of data and just making that available in the system doesn't really produce the best results.

**[16:00](https://www.youtube.com/watch?v=ckLXb15BnM8&t=960s)** We spent a lot of energy in trying to actually avoid putting too much data into various parts of the pipeline, uh, which then causes the system to be very complicated and kinda get overwhelmed.

**[16:11](https://www.youtube.com/watch?v=ckLXb15BnM8&t=971s)** So I know those were very high level. Our experts like Karen, who's in the audience here, are going to be rolling out blog posts and videos trying to share with you as much as we can about the lessons we've learned along the way in building these things.

**[16:22](https://www.youtube.com/watch?v=ckLXb15BnM8&t=982s)** Now, I promised you that I would try to leave you with things that you could use on your own. Our mission in life is to unlock the power of user data on behalf of users.

**[16:32](https://www.youtube.com/watch?v=ckLXb15BnM8&t=992s)** I think this is a huge mission. I intend to spend the next 20 years on it. So you can use tools like Ario Boost without having to buy into our system.

**[16:40](https://www.youtube.com/watch?v=ckLXb15BnM8&t=1000s)** So Ario Boost is a browser extension. You can use it in one of two ways. If you wanna use it as part of using the Ario mobile app that you might download from that QR code, click the button on the left that says Log in with Ario.

**[16:52](https://www.youtube.com/watch?v=ckLXb15BnM8&t=1012s)** Then, when you access your data from lots of different data sources, it's immediately available in the mobile app. But let's say that you don't trust me because you don't know me, which is absolutely how you should feel.

**[17:02](https://www.youtube.com/watch?v=ckLXb15BnM8&t=1022s)** You wanna use it by clicking the right-hand side button. That button is effectively the offline or developer mode. You just say, "Skip logging in." So if you skip logging in, then we don't know who you are.

**[17:10](https://www.youtube.com/watch?v=ckLXb15BnM8&t=1030s)** There is no online account on your behalf. You can still use this tool to download your data from 15 or 20 different data sources, and I'll just give you a quick visual of what that looks like.

**[17:21](https://www.youtube.com/watch?v=ckLXb15BnM8&t=1041s)** So we're doing this in developer mode. We're skipping the login step. There's no account created for you. And you can just auto-magically enjoy the benefits of the adversarial ETL system that we've built, which is logging into various systems on your behalf, which is using screen scraping when possible, APIs when possible, automating GDPR data downloads when possible, using

**[17:41](https://www.youtube.com/watch?v=ckLXb15BnM8&t=1061s)** all the different techniques that we've learned about to download your data. And this is showing you locally that data. You can perform search on it. This is showing you my Sutter Medical Health.

**[17:49](https://www.youtube.com/watch?v=ckLXb15BnM8&t=1069s)** Logs in on your behalf and pulls those after-visit summaries and downloads them all to your device. So in this mode, all of that data is on your local device.

**[17:58](https://www.youtube.com/watch?v=ckLXb15BnM8&t=1078s)** It has not gone anywhere. You can do whatever you want with it. You can feed it up to a different LLM. You can use Llama. You can build, you and your users can build.

**[18:06](https://www.youtube.com/watch?v=ckLXb15BnM8&t=1086s)** You can do whatever you want. So this is part of our sort of passion for helping everybody learn and enjoy the benefits of personal user data.

**[18:16](https://www.youtube.com/watch?v=ckLXb15BnM8&t=1096s)** And that brings us more or less to the end. Uh, thank you so much for your time today. I really do wanna hear from you. That's our email, and we're growing in all areas.

**[18:25](https://www.youtube.com/watch?v=ckLXb15BnM8&t=1105s)** Thank you. [upbeat music]
