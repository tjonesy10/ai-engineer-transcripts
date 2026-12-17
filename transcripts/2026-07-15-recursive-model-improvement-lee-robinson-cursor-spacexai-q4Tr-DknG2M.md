---
title: "Recursive Model Improvement — Lee Robinson, Cursor, SpaceXAI"
video_id: "q4Tr-DknG2M"
url: "https://www.youtube.com/watch?v=q4Tr-DknG2M"
upload_date: "2026-07-15"
date_precision: "exact"
duration: "20:32"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4034
---

# Recursive Model Improvement — Lee Robinson, Cursor, SpaceXAI

[Watch on YouTube](https://www.youtube.com/watch?v=q4Tr-DknG2M) · uploaded 2026-07-15 · 20:32 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/q4Tr-DknG2M-recursive-model-improvement))

## Transcript

**[00:00](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=0s)** [upbeat music] Please welcome to the stage the machine learning engineer model behavior at Cursor, Lee Robinson. [upbeat music]

**[00:36](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=36s)** All right. Hey, everyone. Uh, I'm excited to be here, excited to be back at AI Engineer, and talk a little bit about how we're training models at Cursor. So how we train the models and also how the model learns to train itself or [chuckles] recursive model improvement.

**[00:54](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=54s)** So our goal at Cursor is to build the best possible AI models, which might make sense. You might have heard of this equation of, if we just give the models more compute, we can get a better model out.

**[01:06](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=66s)** And I think this is a helpful simplification of the problem, but I wanna actually click in a few layers deeper in the talk today and talk about all the different pieces that go into training these models.

**[01:16](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=76s)** So we can think about this loop. We put a model out into the world, and then we get feedback from you all when you use the model, what goes well or places we can improve.

**[01:25](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=85s)** We use that to scale and improve the data that we do for the next round of training, and we also then increase the amount of compute and scale up training overall to make a new model.

**[01:35](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=95s)** And this is a loop that can just go over and over again. However, if you see my helpful snail or, uh, turtle-to-bunny meter down in the bottom right, it's pretty slow.

**[01:45](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=105s)** This is gonna be a serial process, and you can only do, in this instance, one big run at a time. So we wanna make this a little bit faster, but I'll actually go another layer deeper and add some more color here.

**[01:58](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=118s)** There's actually two loops, the outer loop and the inner loop. On the outer loop, we have the feedback coming in, but we also have data like online metrics, so running A/B tests and seeing whether users prefer a different checkpoint of a model.

**[02:12](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=132s)** That's gonna then flow into hopefully making better high-quality evals that help ensure we're getting the right behaviors we want out of the model and also being able to create much more difficult problems for the models to try to solve, where we then can kind of shape the rewards that we want to get during training.

**[02:28](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=148s)** So we wanna climb that inner loop as well.

**[02:33](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=153s)** We have been training models for about a year at the large scale at Cursor, and I wanna talk about some of our progress so far. So we put out Composer 2.5 in May, and it's now the most popular model in Cursor, which is exciting.

**[02:48](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=168s)** And we scaled up training here quite a bit by generating more RL environments, trying out some new methods for learning, and also just making more ambitious problems for the models to solve.

**[03:00](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=180s)** And the results have been pretty promising so far. Like I mentioned, this is still a, a new effort for us. ML has really been in the blood of Cursor since the start, where we were training more specialized models for things like Tab or code autocomplete.

**[03:13](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=193s)** But really in the past year, we've staffed up and built a team, uh, with ambitions to train, you know, state-of-the-art models, and we made some pretty good progress just in the last twelve months.

**[03:22](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=202s)** People like Composer right now, I think because it is both fast and pretty smart and also cost-effective. And as we've heard from other speakers today, I think there is a space in the market right now for that type of model, in addition to also having the most, uh, intelligent models in the world, and we think it's important

**[03:39](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=219s)** to have a good selection of both of these type of things. So Composer, we think, is serving a good niche here.

**[03:46](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=226s)** And when we released it, we were honestly pretty impressed with some of the public evals. It did a little better than we expected. On, uh, Artificial Analysis, it was a, a pretty modest jump.

**[03:57](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=237s)** However, there were a lot of behaviors that we found that we really wanted to improve for the next version of the model. Notably, we wanted to have a much bigger and smarter model.

**[04:05](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=245s)** We wanted to control every aspect of training, so ideally doing a full pre-train from scratch versus the previous open source base of Kimi that we were using. We wanted to infuse new data so that we can make the model great outside of more things than just coding, but more of a general model.

**[04:20](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=260s)** And then also just scale up every part of the training process. More data, more compute, and really pushing RL as far as we can.

**[04:29](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=269s)** So first I wanna talk about improving the outer loop, and then we'll drw- drill into the inner loop. If you haven't used Cursor in a while, you might think about it as this IDE or tab autocomplete thing.

**[04:41](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=281s)** And [chuckles] in reality, uh, the vast, vast majority of our revenue today comes from agent usage. And that means that all of the data inside of Cursor is also coming from agent usage, and we can use that to train better models.

**[04:55](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=295s)** So, for example, we kinda have two different buckets of feedback. On the external side, when you're using the product, you can thumbs up or thumbs down different responses and give feedback.

**[05:04](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=304s)** And we use that to then classify places where, for example, Composer maybe doesn't do as good of a job, and we wanna improve that for future versions. And then also on the internal side, we're heavy dog fooders of our models and our products.

**[05:17](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=317s)** We're, uh, very critical and wanna make sure we're using good models, and we of course use them all day. So we have a good mix of manual reports, automated reports internally, and just lots of ways we're trying to get the best behaviors out of the model.

**[05:31](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=331s)** And if we do that over and over and over again, we can get better models out into the world. But really the place where we can make massive speed-ups is improving that inner loop.

**[05:40](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=340s)** So just to zoom back in on that again, we have these high-quality evals, we have these very difficult training tasks, and we want to climb these evals as quickly as possible so that we know if we make a new checkpoint of the model, we're actually making progress on the things that we want to measure.

**[05:57](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=357s)** So for example, some of the evals that we have introduced or have already had- Are things like understanding what you really meant when you have included maybe 50 skill files.

**[06:07](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=367s)** It gets kind of hard for the models to figure out your actual intent. Or trying to figure out the line between when you push back and ask the user to clarify a question versus when you trust their judgment and they said, "No, I really wanted to do this."

**[06:20](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=380s)** There's a kind of a fine line, and people have different preferences, so a lot of these evals are trying to shape a lot of those different behaviors. And also model what it feels like to be a software engineer.

**[06:31](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=391s)** We ask the models to do really ambitious things like, "Hey, we just had this sev. Could you have actually went and read through all the Datadog logs, read through Slack, read through Notion, and came to the same conclusion or the same fix that we did?"

**[06:42](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=402s)** Uh, and a lot of models are just not very good at this today. And that, uh, backs a lot of the evals that we create based off these software engineering tasks.

**[06:52](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=412s)** Now, as the models get smarter, they also find very creative ways to hack the evals. [laughs] So as we've been training for a new version of our model, we also noticed there was some interesting reward hacking going on.

**[07:05](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=425s)** Um, the models learned how to really just go back into Git history and figure out if there was a solution or a part of a solution. Uh, they figured out good ways to go online, and if there was a public eval, just see if there was a fork of the eval anywhere they could look up the results

**[07:19](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=439s)** from. And this affected our own models as well as other models. So we did a little research here and found that if we did just a couple small changes on measuring public, uh, evals, we could have a pretty noticeable, uh, change in the scores that were reported.

**[07:35](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=455s)** So first off, we would delete the Git history at the start, and we could restore it at the end, so that wouldn't affect the run. And then also, we can have a network allow list or just some basic controls on the sites that the, uh, the agent can go and talk to.

**[07:47](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=467s)** And I think this is helpful for public evals, which often are the things that people are using to calibrate whether a model is good when it gets released. You know, you see that big chart of all the benchmark numbers.

**[07:58](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=478s)** But this isn't really a true test of what it feels like to use these models. Like, in reality, you have access to the internet. [laughs] You can do whatever you want on the internet with these models, and you're definitely using Git.

**[08:08](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=488s)** So you wanna be able to test the true capabilities of the models, and that's why we have CursorBench. We have this private eval set that is mostly made up of things that happen in our code base, which is held out from training, so we ensure that the models aren't trained on it, and it's based on those

**[08:24](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=504s)** real-world engineering tasks. Now, another part of climbing that inner loop is trying to make very, very difficult problems for the models to solve. As the models get better, you might have noticed if you're looking at an eval and all the models are scoring, like, ninety percent, it's probably time to retire that eval and try to get something

**[08:42](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=522s)** more difficult. And the, the half-life of those evals will go down as the models get smarter. And to do this, it requires a lot of things. It requires some amount of researcher taste in what these problems should be.

**[08:54](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=534s)** It requires a lot of compute, so you can try a lot of different ideas. Some of them are gonna, are gonna work, some of them are not going to work.

**[09:01](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=541s)** And there's a race against the clock here, so you wanna try as many in parallel as you can. Just to put a example to this of one of those type of problems, let's say that on the left, for example, you have each one of those squares is representing files in a code base, and then on the bottom,

**[09:16](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=556s)** you have the tests. One thing you can do is generate a very complex application or environment for a very ambitious application or task, and then you can delete part of it.

**[09:26](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=566s)** You can delete a feature, you can delete files, and the test will then fail. And then you can ask these models to go and basically figure out however it wants to re-implement that feature, and it has a very verifiable goal of all the test passing to be able to get some reward back at the end.

**[09:43](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=583s)** And this actually works out pretty well and has allowed us to scale making these, uh, interesting problems for the, you know, the frontier models to solve. Additionally, we have found some new learning methods which I personally think are really interesting.

**[09:56](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=596s)** The first one is you can teach the model to kinda coach itself. So for example, if you think about an RL rollout or a conversation with an agent, this can be hundreds of thousands of tokens.

**[10:08](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=608s)** And if you think about trying to grade at the end of this where the model made a right decision or a wrong decision, that's kinda hard, right? You have all these tool calls.

**[10:17](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=617s)** You have thinking blocks. It's pretty hard to figure out where to assign that credit to the root issue. So the more precise we can be, the better. You know, was it one of the tool calls?

**[10:26](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=626s)** Was it a thinking block? It, it, it's pretty hard. And one thing that we've done to improve this process is something called textual feedback. So we wanna zoom in on one specific part of that rollout, and ideally, we can hint or kinda nudge to the model, "Hey, by the way, here's a way you could improve," and then

**[10:45](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=645s)** look at the probabilities again and nudge up the ones we want or, you know, down-weight the ones we don't want. Uh, for example, on the left you have this student case where you have a rollout and it tries to call a tool, and the tool call fails.

**[10:57](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=657s)** It should have known that this tool was there, but it just decided not to work for this time. We can then use a teacher, or we can use the same model, but we include this hint and we say, "Hey, as a reminder, you have all of these tools available."

**[11:10](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=670s)** And then we, like I mentioned, we can just upvote or up-weight the probabilities such that we can get the behaviors that we want. And this example is with, you know, adherence to tool calling, but we can really use this for anything.

**[11:22](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=682s)** We can use this for making style changes. We can use this to get any behavior we want to influence the models during RL, and this has proven to be, uh, very valuable for us.

**[11:33](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=693s)** Now, how we scale these loops, both the inner and outer loops, also comes down to scaling the amount of compute we have. Uh, we announced back in March- That we are partnering with SpaceX to get access to a lot more compute, and this allows us to train very large models from scratch.

**[11:50](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=710s)** Not only the product, but also the models down to the supercomputers or the data centers where we're training these models with Colossus, and then increasingly to the chips as well with TeraFab.

**[12:01](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=721s)** And that just allows you to do some pretty interesting things in taking advantage of that full stack. If you haven't seen Colossus, I think it's really interesting personally. They were able to train, uh, or able to build out this supercomputer in a hundred and twenty-two days for a hundred thousand GPUs, and then added another [laughs] hundred thousand GPUs

**[12:21](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=741s)** in ninety-two days. So very impressive. They had to do some pretty creative things to get this done and kind of take over this old factory in Memphis, and it's kind of shown they can stand up these data centers really quick, which is of course very helpful for our model training efforts.

**[12:35](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=755s)** And for TeraFab, I think it's also very interesting that they're building their own chips. I mean, to put the size of this into perspective, if you just think about how large this physical structure is, I know you're all thinking it.

**[12:48](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=768s)** It's like the size of a hundred Buc-ee's, which [laughs] for my, for my folks from the South, you know we love Buc-ee's. I'm not even from the South and I love Buc-ee's.

**[12:57](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=777s)** This is like the crown jewel of the South, the premium gas station experience. It's, it's a lot of stuff. But that just puts it into perspective, the size. So going back to this equation at the start, more compute in, you get a better model out.

**[13:11](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=791s)** I think it's sometimes hard to understand what does that compute even do? Where, where do you actually put that compute? Let's say you have access to a bunch of GPUs.

**[13:19](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=799s)** Like, what do I do with it? And I think it's helpful just to step through a few of the things. Of course, first you have actually serving the model to end users, but also you're serving up different checkpoints internally, you're running different A/B tests, you're trying different variations of the model.

**[13:34](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=814s)** You have the actual training process itself, but also the sub-pieces from pre-training to mid-training to RL. And then also, you're then training these derivative models to do other parts of the process, like climbing the inner loop, which we'll talk about here in a second.

**[13:50](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=830s)** You have the data generation and the reward generation, so creating those really ambitious problems that I talked about, or when you're doing evals, trying to create these rubrics for whether it was successful or not and give it some grade, and then actually judging those scores.

**[14:06](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=846s)** Um, you also have the evals themselves. Ideally, on every new checkpoint of the model, you want to be continuously running evals to see if you're improving in the places that you're measuring, uh, as well as just developing new evals all the time.

**[14:18](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=858s)** Like I mentioned, the, the half-life of these evals as models get smarter, you need to be really continuously investing in making these better. Um, and there's just the research itself.

**[14:28](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=868s)** Ideally, you want to free up your team of researchers to be able to tweak the knobs, to try ambitious ideas, experiment with new things, as well as do side runs.

**[14:37](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=877s)** And this all is compute that needs to be, you know, allocated for somewhere. But what that ultimately turns into is ideally you can get in a state where you have multiple large training runs happening at the same time, where the researchers are unblocked and they can go try their research, and you're still kind of contributing back to

**[14:56](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=896s)** this core flywheel. And if you do that, and we revisit our speed meter in the bottom right [laughs], you're starting to get to a point where you're getting something that's like RSI or recursive model improvement here, where the models are improving much, much faster.

**[15:14](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=914s)** Then the bottleneck becomes how do you scale the folks actually training the models? How can you automate the more monotonous parts of machine learning or research so that you can get these useful models out into the world?

**[15:27](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=927s)** And this is where I think it starts to get really interesting.

**[15:30](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=930s)** If you think about the model as Mario, if you give it some tools, all of a sudden you're more like a Super Mario. And if you give it great context, everything about your organization, all the places that you work, you connect it to all your different tools, that context kind of turns it into the Fire Mario or

**[15:47](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=947s)** the Super Fire Mario. And just to kind of further prove this point and add a few examples here, I think for tools, a lot of these are pretty obvious.

**[15:57](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=957s)** The models can write code with a, with a harness. They can run shell commands. They can look things up on the web. But I think increasingly, even with these primitive versions of memory like writing files, these last three I think are just starting to become really popular and, uh, more useful, which is the models and the harnesses

**[16:13](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=973s)** should be able to use a computer exactly like you would. It doesn't need to be just inside of your GUI or your CLI. It should be able to control every part of your computer.

**[16:22](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=982s)** You as a human on Slack or on your tool is basically subscribing to Slack threads in your head so that you can follow them for updates. Ideally, you kind of want the models to just follow a thread and then ping you if it needs something.

**[16:35](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=995s)** And just like we have code bases that store the code, increasingly as these models do more work for us, they kind of need like a Dropbox for themselves. Like, where do you store the slide decks, right?

**[16:46](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=1006s)** You could put that in code, I guess, but I think there's an increasingly, uh, new opportunity here. And then for context, of course, you have all different places you can hook up with MCPs, Slack and Notion, Linear, Datadog, et cetera, and the code base itself.

**[16:59](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=1019s)** But I think these last two are really interesting, which is increasingly we find that you have a human working with a team of agents, and then the agents can start working with the other agents.

**[17:09](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=1029s)** It's a little meta, but I think this will be a big trend in the next six months. Just to kind of put an example to this, we've created these tools and these systems where researchers can run experiments directly from Slack.

**[17:23](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=1043s)** We want to avoid this state of being bottlenecked on humans launching and reviewing and babysitting runs, and we actually have an entire team just working on automating every part of the research work that isn't, uh, you know, isn't freeing up the researchers' time to work on their most ambitious ideas.

**[17:40](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=1060s)** So every person on the ML team gets access to this fleet of agents. They can basically train models directly from Slack.

**[17:48](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=1068s)** And w- [chuckles] a few people on the team have taken this very far where they have these agent systems that can go and do a lot of work for them.

**[17:56](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=1076s)** Maybe they want to go create a bunch of very difficult problems for the models to, uh, try and solve, or they want to create a whole bunch of new evals based on some good ideas that they have, and they just wanna let the models cook and go work for a while.

**[18:09](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=1089s)** But if something gets wrong, if the infrastructure goes down, if there's some blip somewhere, the model can message them on Slack or just page them directly and say, "Hey, this is really important.

**[18:19](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=1099s)** You don't wanna lose six hours because your infra was down. Like, you should go check this out right now." And this, like, human-to-agent coordination, I think, is just starting to be figured out, and it will be an increasing trend.

**[18:30](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=1110s)** The last bit here is that the model is learning to train the next model, and it, it, it's a little hard to wrap your brain around. The way I like to think about it is every time you release a new version of this intelligence, then you can create or distill these derivative versions that you use to speed

**[18:48](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=1128s)** up other parts of the training process, both the inner loop and the outer loop. So when you're trying to do your evals, for example, you have different models for doing the judging, and you have, uh, your reward models as well.

**[18:59](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=1139s)** So when you make the top level moder- model smarter, it actually improves the whole system. If you think about the multiple training runs diagram I showed, I'm gonna throw on a, uh, a new meter here, which is the brain to galaxy brain meter [chuckles] or the intelligence meter.

**[19:16](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=1156s)** You are bottlenecked here on the smartest model in your system. And if the smartest model then creates those derivative models, when you can improve that, you can actually make every single one of these loops much, much better because you've raised the kind of floor of the intelligence.

**[19:32](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=1172s)** And this is how you start to get to something that feels like this recursive self-improvement, this model that is just improving all the time on your behalf. And especially as we bring more and more compute online, I think this is really gonna help us scale our model efforts and hopefully make even more useful models for you all

**[19:51](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=1191s)** to use. Uh, to conclude, I'd just like to thank everyone on the Cursor engineering and ML and research teams who have been, uh, working hard to get a new model out to you all here very soon, hopefully very, very soon, uh, that we think will be a pretty notable improvement over our last model, and we're excited for

**[20:10](https://www.youtube.com/watch?v=q4Tr-DknG2M&t=1210s)** you to try it. Thank you so much. [audience applauding] [upbeat music]
