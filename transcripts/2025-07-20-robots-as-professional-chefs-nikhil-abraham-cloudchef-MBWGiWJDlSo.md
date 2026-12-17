---
title: "Robots as professional Chefs - Nikhil Abraham, CloudChef"
video_id: "MBWGiWJDlSo"
url: "https://www.youtube.com/watch?v=MBWGiWJDlSo"
upload_date: "2025-07-20"
date_precision: "exact"
duration: "18:58"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3380
---

# Robots as professional Chefs - Nikhil Abraham, CloudChef

[Watch on YouTube](https://www.youtube.com/watch?v=MBWGiWJDlSo) · uploaded 2025-07-20 · 18:58 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/MBWGiWJDlSo-general-purpose-robots-as-professional-chefs))

## Transcript

**[00:00](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=0s)** [on hold music] Hey everyone, I'm Nikhil.

**[00:16](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=16s)** I'm the co-founder and CEO of CloudChef. Today, I'm gonna tell you guys how we took a general-purpose robot that was not meant for cooking, it was just a robot with two hands, how we trained it or put it through culinary school, and it's now a professional chef that's working in various different kitchens doing actual real work like

**[00:36](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=36s)** a chef. So before we get into that, a quick thing about CloudChef. Our mission basically is to make high-quality, nutritious food affordable to everyone, and the only way we know how to do it at this point is by automating all commercial labor or all commercial kitchen labor with what we call culinary intelligent robots.

**[00:56](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=56s)** So robots that can act, sense, and reason and behave in the real world like a chef. So you guys probably all have seen the Tesla Optimus dancing, and like I've seen it too, and the immediate question that comes to mind is, maybe this is how a robot chef will be. [laughing]

**[01:14](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=74s)** Where, you know, it's, it's, it's in the kitchen, it's beating down equipment, whatnot, right?

**[01:21](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=81s)** But turns out that those guys are a little too expensive. They're not really there yet. There are lots of problems with humanoids. But on the other hand, if you look at form factors like these, they're also general purpose.

**[01:32](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=92s)** They're basically just two hands and a mobile base that can move around and actually do all the work that a regular chef would be able to do. And as compared to humanoids, these are now way cheaper than human labor.

**[01:48](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=108s)** Like humanoids, if you plot them on this cur- curve, you'll probably not even see them at this point because of like how unreliable they are, how much maintenance it requires.

**[01:55](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=115s)** But these wheeled robots with two hands, no problem. Way cheaper than a human. Uh, way cheaper than any human, uh, chef. But what's missing is actually, you know, software.

**[02:09](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=129s)** And what we did was we took that-- we took this robot, like I said, we put it through culinary school, and now we have chef-like robot labor. So you, uh, commercial facilities can hire this robot, pay it hourly wages, like $12 an hour.

**[02:22](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=142s)** It'll always show up, no overtime, no turnover, no, uh, calling in sick. And just or m- even better than a human, it plugs and plays into any arbitrary novel kitchen.

**[02:33](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=153s)** So it learns new recipes from one expert demonstration, and it is robust to ingredient variation, appliance variation, and can cook on arbitrary portion sizes. This is actually a task that's actually harder for humans to do, too.

**[02:46](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=166s)** Like when I say we put these robots through culinary school, what we actually do is... Like what is culinary school for a robot? It needs to learn all the motion primitives that come with human beings.

**[02:56](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=176s)** So how do you pick something? How do you stir a pot? And to do that, we have these robot foundation models that we fine-tune. We have teleoperation f- to fall back for all these edge cases.

**[03:07](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=187s)** But that's not enough. Like you still need the robot to understand food. Like are the onions brown enough? Are, uh, are the onions brown enough if you're cooking steak?

**[03:16](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=196s)** Is it like shrinking well enough if you're cooking shrimp? Uh, do you-- can you sense when the shrimp is done? And these are like ingredients that vary seasonally, daily.

**[03:25](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=205s)** Like onions today might require seven minutes to sauté. It'll require like nine minutes to sauté tomorrow. And we basically,

**[03:32](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=212s)** uh, have thermal and visual embeddings that are specific to cooking that help us reason through these like unseen environments. And we've basically modeled recipes as state machines based on these embedding models at the core.

**[03:45](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=225s)** And now, even if, even after you have this, the next thing that you need is it needs to adapt to any, any new kitchen that it has never seen before.

**[03:54](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=234s)** So it needs to be able to see a recipe once, understand what to do, and interact with real humans in a workflow and actually do work. So we put our culinary understanding to the test, and we, at this point, do better than even expert chefs in their cuisine of training.

**[04:15](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=255s)** And like if you take-- So basically, we evaluated more than 1,000 recipes across a mix of cuisines. We got, uh, given-- The task was given live cooking data, an expert demonstration, and a text recipe, can you estimate where in the cooking process you are?

**[04:31](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=271s)** Can you track progress, uh, like a human being? We put it through this. Expert human chefs who get paid more than $150,000 a year still perform worse than our tiny model that's doing perception in this case.

**[04:44](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=284s)** And in fact, when we put like state-of-the-art models like Gemini 2.5 or o3, they actually perform way worse than our own models, and that's partly because they don't have any thermal modality.

**[04:56](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=296s)** And the thing is, thermal modality does not have internet-scale data. So what we did is we went and installed sensors in active commercial kitchens, collected hundreds of thousands of, uh, uh, collected data worth hundreds of thousands of live cooked meals in various kitchen environments across various different recipes, cuisines, and seasons.

**[05:18](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=318s)** So we collected this private data. We trained a model. We scraped a bunch of public data, like, uh, trained some self-supervised models on that. And a combination of this is basically what our culinary system, uh, banks on, and it is what I, like I said, is now way better than human chefs at just decision-making during cooking.

**[05:38](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=338s)** But motor skills, on the other hand, it's not as good as a human, but it is getting there. So we, again, put it through all these different evals. So sautéing, it's almost as fast as a human cook.

**[05:50](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=350s)** Picking and pouring, slightly less fast. Grilling, stirring. So, so all a bunch of evals that we did on top of motor skills, and this is how. In fact, our system is right now about 95% autonomous, 5% teleoperated, and it's way faster and way more reliable than just teleop or just foundation models And basically, the robot comes into

**[06:12](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=372s)** a kitchen, re- uh, like I said, uh, looks at a recipe once from a chef, and it's just able to do it. So for example, here, it's cooking a recipe from a two-Michelin-star chef who's based out of San Francisco.

**[06:23](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=383s)** And basically, while it's cooking, it's looking at how the onions are browning. It's comparing it to how brown the onions were getting when the chef was cooking it, takes it to the right amount of brownness.

**[06:34](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=394s)** It knows exactly what to do for the next recipe, where the ingredients are kept. It's not

**[06:40](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=400s)** pre-programmed to know where the ingredients are, what kind of, uh, what kind of variation you'll find. It is doing all that reasoning within the system itself. So, uh, yeah.

**[06:53](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=413s)** So if you go further in this recipe, we will see how, uh, it's cooking this chicken. It's basically getting clean readings every single, uh, uh, every few minutes. And at the end of it, I will basically show you what happens.

**[07:12](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=432s)** And yeah, at the end of it, you have actual... So these are actually recipes that go into the, the stomachs of actual real customers. So the robot's cooking at various different facilities at this point.

**[07:25](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=445s)** It's, sorry. It's deployed in the real world, and yeah. So it's about, it's deployed in the real world. It's being used in, uh, all, all these sorts of kitchens.

**[07:37](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=457s)** Uh, on the right, you can see it cook recipes in our in-house kitchen. On the left, it's also like CCTV footage of the robot doing some operation. Uh, I'm, I'm not even sure.

**[07:48](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=468s)** I just pulled it off, off our, off the CCTV before getting on stage and just pulled it up here. And this is video from a couple of months ago where the robot's doing, uh,

**[07:58](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=478s)** regular cooking like a human being. And outside of, uh, our own facilities, this is how, for example, the robot's working at one of our customer's facilities doing chicken wings.

**[08:10](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=490s)** It's basically fetching the chicken wings from some, mm, place, uh, kept to the side, waits for the, uh, cook to be done. Uh, now it'll basically collect the cooked chicken, put, put it inside a bowl, and goes ahead, sauces it and mixes it like a human being.

**[08:30](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=510s)** And w- while doing this, the robot has weig- a robot is practically a weighing scale itself, so it knows exactly what am- amount of ingredients it has put in.

**[08:39](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=519s)** It knows how much it has stirred. And yeah, so basically, we are CloudChef, like I said. Uh, at this point, we are hiring. Uh, we are a very small team.

**[08:48](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=528s)** We are growing super fast, and we are looking for people in software, ML, and robotics. If you know anyone, please, uh, reach out to me. My email address is [REDACTED:email_address].

**[08:59](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=539s)** And yeah, thank you. If any of you have any questions, I'm happy to take it. [audience applauding]

**[09:05](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=545s)** Thank you. Yes.

**[09:11](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=551s)** You said that, uh, it's almost the same as human. How are you benchmarking success?

**[09:16](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=556s)** So for us, success means two things. One is, how good is the robot at understanding what's happening in the cooking process? So, uh, very simple intuition for that is, okay, if you give the entire cooking feed to a human being, and if you give the entire cooking, like video, video and, uh, infrared feed to our system, which

**[09:35](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=575s)** estimate's state better? Because once you have a cooked recipe, you can use that as labeled data to understand, okay, if, uh, the system predicts that this is 40% done, was it actually 40% done or was it actually 50% done?

**[09:47](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=587s)** That's actually a supervised learning signal that we can get after we, uh, uh, uh, have data from like recreations. Like any food recreation from any chef with thermal and, uh, RGB footage, we are able to do that.

**[10:02](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=602s)** The other part is like motions. Like how fast is the robot able to do physical motions as compared to a human being? Which I said, we are not as good as human beings yet.

**[10:11](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=611s)** It's, it's basically a data problem. The more data we get, the better we, uh, the better and faster we get at doing any individual, uh, task inside a kitchen.

**[10:22](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=622s)** Does that answer your question?

**[10:23](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=623s)** Yeah. Well, I was thinking like the end result, the meal that's produced, how are you guys benchmarking that versus what a human can do? Like how does that play into your-

**[10:33](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=633s)** Yes. For the end taste, so the thing that we realized is as a professional ch- like no professional chef is cooking to chemical consis- like to consistency that's, that can be measured in any chemical way.

**[10:46](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=646s)** So our competition is not m- getting chemical-level consistency every single time. It's about, it's about getting consistency to a degree that is better than a chef can do a second time.

**[10:58](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=658s)** So a common benchmark that we do is we get a chef to cook a recipe once, and then we get our system, and then I, we get our robot recreate that recipe a couple of times, and then we do blind taste tests.

**[11:08](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=668s)** And so those are more unscalable evals that we do in-house, which act as a higher signal to, okay, actually the end product that we get is better than what, uh, chefs are able to do.

**[11:22](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=682s)** As far as your, what you're gonna retail, what does it include? The

**[11:29](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=689s)** arms for movement, the base that is motioned, um, can move around any kitchen. Those screens in that video, are those also part of the unit?

**[11:39](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=699s)** No. It's basically just hand, uh, two hands on a mobile base, th- uh, with some cameras and stuff on it. It shows up at the kitchen. You basically interact with it like a human being, and that's the form factor.

**[11:53](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=713s)** There, there's no, uh, additional screens, et cetera. Those are just for video's sake.

**[11:59](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=719s)** Did the, does the robot currently do measurements, or do humans have to prep the measurements?

**[12:03](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=723s)** Uh, it depends. Uh, ideally, humans don't need to, but today in some deployments, humans do end up doing it. But our idea is that because the robot ... ha- we, we, because we have joint torque data from, like, all the different motors from the robot, the robot itself is a weighing scale.

**[12:19](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=739s)** So when it picks up something, it already knows how heavy it is.

**[12:23](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=743s)** And then my last question would be, um, in a commercial kitchen, do the commercial appliances have to be altered to work with the robot?

**[12:30](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=750s)** So that is, uh, one thing that we've worked a lo- uh, worked on a lot, wherein we are able to work on arbitrary unseen appliances because our sensing stack is so good.

**[12:39](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=759s)** And, uh, th- the other thing is almost all appliances inside kitchens are controlled using knobs. So the motion primitive that the robot needs is to know how to turn a knob, and then, uh, our control systems take care from there.

**[12:54](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=774s)** Yeah, sure. Does this have wheels where it can move automatically? Yes.

**[13:01](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=781s)** Yeah.

**[13:02](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=782s)** Um, so I'm curious about speed mostly because I think this is incredible stuff so far, but I'm imagining a kitchen with a lot of these devices. How fast do you think you guys can go right now versus, like, a year from now?

**[13:14](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=794s)** So, uh, right now, for most motions, we are anywhere between, like, 80 to 95% the speed of a human being. And ideally, there's nothing stopping robots from being even faster than human beings.

**[13:25](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=805s)** It's mostly just a data problem. Right now, the reason why it's not as fast as human beings is because the data that we collect on these robots are done by human beings who teleoperate the robot.

**[13:37](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=817s)** And because human beings teleoperating the robot are not as intuitive at teleoperating the robot as their own bodies, they're not as fast as... So the data is kind of slow, and then over time we expect with RL and stuff it'll be faster.

**[13:49](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=829s)** Follow-up to this graph. You don't have chopping on here, which I guess raises, like, what is your vision for, like, just the dice move?

**[13:56](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=836s)** Yeah, so, uh, there's nothing stopping f- a robot from doing that either. It's just we don't have da- like, we haven't gone out collected data for those tasks yet.

**[14:05](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=845s)** So it's just something on our roadmap. We are very much planning to that.

**[14:10](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=850s)** Where can we eat this?

**[14:12](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=852s)** Oh, you can eat this in Palo Alto. So if you're in San Francisco, if you order from Wingstop, that's a customer of ours who uses it, so you'll get it from there.

**[14:20](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=860s)** If you're in Palo Alto, you can order from India's Top 20 and it'll s- uh, you can eat it from there as well. Or if you're in Menlo Park, you can go to this, uh, high-end Indian restaurant called Elan, and you, uh, h- uh, some of the food there is also cooked by it.

**[14:35](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=875s)** Yeah.

**[14:39](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=879s)** We've, uh, we've asked questions around, like, uh, chopping and food preparation and whatnot, and, like, uh, speed of the robot. But in terms of, uh, throughput in the actual process, uh, how much of that even matters?

**[14:50](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=890s)** Like, uh, you know, how much of the energy already goes in, you know, throughout the day into prep versus the, like, uh, 90, you know, percent or 80%? Like, does that matter?

**[15:00](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=900s)** This is not a manufacturing facility. Uh, when it comes to servicing, like, how much of the economic value is already taken care of because you have the teleoperator in the back to make sure things are ensured?

**[15:10](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=910s)** Have you guys found that meaningful, or is that not a big deal at all and not a... Like, is that trivial essentially at this point?

**[15:16](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=916s)** Great question. So basically what, uh, the quick answer to that is about 50% of the labor costs inside any kitchen is line cooking labor, and that's where we are going at first.

**[15:26](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=926s)** And the advantage there, I mean, uh, speed does play a factor, but there's another, uh, variable that we have in our control, which is we are able to speed up recipes, uh, more than any human being is able to do because we know exactly...

**[15:43](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=943s)** Like, we've had several instances where we've recorded rec- like, we've observed a chef in motion and realized that, oh, this process that takes them 20 minutes to do can actually be done in 14 minutes.

**[15:52](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=952s)** So if the robot is even, like, 10% slower, it doesn't really matter. That's how it works.

**[15:58](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=958s)** And then a tiny follow-up to that is, like, uh, uh, can, I guess the robot can, like, work longer, uh, in theory at least? Like, uh, does, you know, do you prep overnight then, or, like, how does that work and whatnot?

**[16:09](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=969s)** 'Cause I know you can, you know... Like, are there some recipes you work more than 40 hours a week? Does this, like, help with the throughput process, or, or is it just, like, you know, unit by unit when, when ready?

**[16:20](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=980s)** Yeah, unlike a human being who, uh, after working 40 hours a week, uh, goes into overtime territory, a robot can work for, like, 168 hours. Like, there's nothing stopping a robot from working for 24/7.

**[16:30](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=990s)** The practical constraint is most facilities don't operate 24 hours, so the robot will operate as long as the facility is operating, and then there are some tasks that you can do overnight.

**[16:38](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=998s)** So once we get into cutting, chopping, et cetera, the robot will just be doing that overnight before the actual staff comes in.

**[16:45](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=1005s)** Cool. Cool.

**[16:46](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=1006s)** Uh, sorry. Mine was kind of related to before. So did this, did you find new bottlenecks in things like dishwashing or cross-contamination, stuff that you maybe weren't expecting to deal with this process?

**[16:58](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=1018s)** So dishwashing, et cetera, not that much. And even for things like cross-contamination, we just put small gloves on the robot, and then, like, our customers switch that out every day.

**[17:08](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=1028s)** They were, these are washable small silicone pads. I can pull up a video on that. But basically, that's how we take care of it. And then, uh, for things like dishwashing, those are not tasks that we are, like, envisioning doing in the short term.

**[17:21](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=1041s)** We want to do more of the tasks that actually add to the quality of the food that's being, uh, put out. So that's why we are mostly focused on line cooking for now.

**[17:30](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=1050s)** Maybe sometime later, like prepping, chopping, et cetera.

**[17:34](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=1054s)** Last question.

**[17:35](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=1055s)** Oh, yeah. Uh, sorry. Um, so there was, uh... It learns from chefs, right? The recipes from chefs. Is it able to modify steps of a recipe to cook things faster?

**[17:49](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=1069s)** So that is still in experimental phase. There are cuisines in which we are able to do this really well, but we aren't yet able to do this across all cuisines.

**[17:57](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=1077s)** So for cuisines where the thermodynamic- dynamics modeling of, uh, what's happening in the process is straightforward, it is much more easier to, uh, basically make, uh, faster, like speed recipes up, uh, do minor variations, et cetera.

**[18:13](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=1093s)** And there are some cases where it's not that easy. It's a li- it, it is still, like, experimental territory. We're still working on that.

**[18:22](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=1102s)** Yeah, last question. I'll just take Percy's.

**[18:25](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=1105s)** Um, is a human responsible for making sure that all the ingredients for a control are available? What happens, uh, in the example if you run out of sauce, does the, does the robot stop working?

**[18:36](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=1116s)** Uh, in the current version, it alerts somebody in the facility that the robot needs ingredients to work, and then they, they take care of it. Hopefully, once there are enough robots in the facility, they'll just talk to each other and, uh... [laughs]

**[18:51](https://www.youtube.com/watch?v=MBWGiWJDlSo&t=1131s)** Thank you so much. [upbeat music]
