---
title: "The ROI of AI: Why you need Eval Framework - Beyang Liu"
video_id: "0oTlgBfzNJ0"
url: "https://www.youtube.com/watch?v=0oTlgBfzNJ0"
upload_date: "2024-12-31"
date_precision: "exact"
duration: "25:28"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 5007
---

# The ROI of AI: Why you need Eval Framework - Beyang Liu

[Watch on YouTube](https://www.youtube.com/watch?v=0oTlgBfzNJ0) · uploaded 2024-12-31 · 25:28 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/0oTlgBfzNJ0-roi-ai-why-you-need-eval-frameworks))

## Transcript

**[00:00](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=0s)** [upbeat music] I want to introduce our first speaker, uh, Beyang Liu, um, CTO of Sourcegraph, and I won't spoil the topic of the talk, but it's gonna be a good one.

**[00:19](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=19s)** Thank you very much.

**[00:20](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=20s)** Awesome. [clapping] Thank you, Peter. How's everyone doing this morning?

**[00:25](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=25s)** Good. Yeah? Everyone, uh, awake, bright and early. Thanks for coming out. Almost awake. Awesome. Um, so before I, uh, dive into the talk here, I just wanted to get a sense of, you know, who we all have in the room.

**[00:36](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=36s)** So, um, you know, who here is, like, a head of engineering or a VP of engineering?

**[00:42](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=42s)** Okay, a good number of you. Who here is just a, a, you know, IC dev, interested in kind of like evaluating how things are going? Okay. And then w- what do you-- what, what do the rest of you do?

**[00:54](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=54s)** Just shout out, uh, your roles. Anyone? Anyone? Middle management. Middle management. Okay, cool. [laughing] And who here has a really, you know, quantitative, very precise, thought-through, uh, evaluation framework for measuring the ROI of AI tools?

**[01:10](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=70s)** Okay, one hand in the back. What company are you from, sir?

**[01:16](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=76s)** Broadsignals. Broadsignals. Broadsignals. Okay, cool. So we got one person in the back. And then who here is sort of like, "We kind of are evaluating it, but it's really kinda like vibes at this point"?

**[01:26](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=86s)** Anyone? Anyone brave enough to... Okay, cool. So you're in the right place. Now, who am I? Why am I qualified to talk on this topic? So I'm the CTO and co-founder of a company called Sourcegraph.

**[01:38](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=98s)** Uh, we're a developer tools company. Uh, if you haven't heard of us, we have two products. One is a code search engine. So we started the company because we were developers ourselves, my co-fou- co-founder and I, and we were really tired of the slog of diving through large, complex codebases and trying to make sense of what was

**[01:53](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=113s)** happening in them. The other product that we have is an AI coding assistant. Uh, so what this, uh, product does is it's essentially...

**[02:04](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=124s)** Oh, sorry. I should mention that we have great adoption among really great companies. So we started this company ten years ago, uh, to solve this problem of tackling, uh, understanding code in large codebases, and today we're very fortunate to have, uh, you know, customers that range from early stage startups all the way through to the Fortune 500

**[02:22](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=142s)** and even some government agencies. So what's the tie-in to AI ROI? So about two years ago, we released a new product called Cody, which is, uh, an AI coding assistant that ties into our code search engine.

**[02:36](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=156s)** So you can kind of think of it as like a Perplexity for code, whereas, you know, your kinda vanilla, run-of-the-mill AI coding assistant, uh, only uses very local context, only has access to kinda like the open files in your editor.

**[02:49](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=169s)** We spent the past ten years building this great code search engine that, uh, is really good at surfacing relevant code snippets from across your codebase. And it just so turns out that, like, that's a great superpower for AI to have, right?

**[03:01](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=181s)** Um, you know, for, for those of us that have started using Perplexity, we can kinda see the appeal. And a big piece of the puzzle is not just the language model itself, but the ability to fetch and rank relevant context from, you know, a whole universe of data and information.

**[03:16](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=196s)** And so we had to solve this problem, uh, in order to sell Cody into the likes of, uh, 1Password, uh, Palo Alto Networks, and, uh, Leidos, which is a big government contractor.

**[03:28](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=208s)** If you flew in here from, uh, somewhere else, you probably entered through one of their security machines. We sold Cody to all these organizations, and so each one of these organizations has kind of like a different way of measuring ROI.

**[03:39](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=219s)** They have different frameworks that they apply. And so we had to answer that question in, uh, a multitude of ways, and that's what I'm here to talk about.

**[03:50](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=230s)** Okay, so I wanna start out with how I would describe the value prop of AI to someone who's actually using it, to a developer.

**[03:58](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=238s)** So coding without AI, I think, you know, we've all felt this before if you've ever written a line of code. Uh, you start out by asking yourself, like, "Oh, this task, it's straightforward.

**[04:08](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=248s)** It should be easy. Let me just go build this feature." I should mention, I poached these slides, uh, from, um, a, a director of engineering at Palo Alto Networks.

**[04:18](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=258s)** He's actually giving another talk, uh, at this conference, Gunjan Patel. I thought he did an excellent job of describing the value prop that he was solving for as a director of engineering when they were purchasing, uh, a coding AI system.

**[04:29](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=269s)** So this is the way he described it. You think it should be straightforward, but then there's all these side quests that you end up going on as a developer.

**[04:37](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=277s)** It's like, "Uh-oh." Like, "I gotta go install a bunch of dependencies," or maybe, you know, there is this, uh, UI component that I have to go and figure out, this framework that I need to learn.

**[04:46](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=286s)** So the gaps appear, and then without AI, bridging the gaps, uh, takes both time and focus. You kinda have to, you know, spin off a, a side process or go on a little mini quest, uh, and then, you know, thirty minutes and two cups of coffee later you're like, "Okay, I got it.

**[05:02](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=302s)** I filled the gap, but what was I doing again?" And so AI helps bridge those gaps. It helps solve this problem. It helps, uh, developers really stay in flow and stay, uh, kind of like cognizant of the high level of what they're trying to accomplish.

**[05:18](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=318s)** And so what this means is that more and more developers can actually do the thing that, that we wanna do, which is build an amazing feature and deliver an amazing experience, um, instead of giving up.

**[05:26](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=326s)** Now, the question is: How do we measure this in a way that we can, uh, demonstrate the business impact of what this does to the rest of the organization?

**[05:36](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=336s)** And so the answer is beans. Okay, who here drinks coffee?

**[05:43](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=343s)** Okay, cool. Do you know the difference between a really great, uh, coffee bean and, you know, your kinda run-of-the-mill Folgers or, you know, the thing that you buy at the supermarket? [clears throat]

**[05:54](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=354s)** Okay. Turns out we're all in the bean business. We think we're in the software business, but We're really selling beans, in a way. So in every company, there's someone, uh, let's call him Bob, who grows the beans, essentially the developer.

**[06:09](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=369s)** Uh, there's another person, let's call, uh, him Pat, who sells the beans. That's your kinda CRO or sales lead. And then you have Alice on the side, who's kinda your CFO, uh, or, or CEO.

**[06:20](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=380s)** Uh, and Alice has gotta count the beans. At the end of the day, you know, uh, [laughs]

**[06:24](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=384s)** not to diss the finance people if there are any in the room, but, like, it's all about counting the beans and seeing how they add up. Now, I don't know if any of you have been paying attention, but in the past two years, the bean business has been revolutionized.

**[06:36](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=396s)** This thing called AI has appeared. And so what does the bean business look like now?

**[06:42](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=402s)** Well, Bob grows the beans with AI, and Pat is selling beans, but with AI. And then Alice is on the side being like, "Well, I'm counting all the beans, and where's the ROI?"

**[06:53](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=413s)** And so this is the answer that, you know, B- basically Bob has to answer. Pat has kinda got it easy because Pat's job is just selling the beans. That's a much more quantifiable, uh, task.

**[07:04](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=424s)** Um, those of us that are involved in software engineering and product development, it's a bit harder to measure. So there's tension in the bean shop, you know? Uh, Alice is asking Bob, you know, "How many more beans are we growing now with AI, Bob?"

**[07:16](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=436s)** And Bob's like, "Well, it's complicated, Alice. Not all beans are the same. You know, there's some good beans, and there's some very bad beans. We're making our beans better."

**[07:23](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=443s)** And then Alice is like, "Well, okay, the bean AI tool costs money, and we gotta measure its impact somehow."

**[07:32](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=452s)** Anyone feel that tension? Anyone have this kinda, like, conversation? We, we've talked to a lot of heads of engineering who ha- see this tension very real with other parts of the org, specifically between finance and engineering.

**[07:45](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=465s)** And I think the core of the problem is that measuring AI ROI for functions where the work is not directly quantifiable through a number is what I like to call NP-hard.

**[07:56](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=476s)** So how many people are familiar with the term NP-hard here? Okay. Cool. We're all pretty technical. So NP-hard basically means if you have a tough challenge, uh, if you, if you have a problem, and you can basically reduce it to a class of very s- uh, difficult problems, it probably means your problem is not solvable.

**[08:14](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=494s)** And measuring AI R- ROI reduces to measuring developer productivity or the productivity of whatever class of knowledge worker, uh, that you're managing. Uh, and so that implies if you can measure the AI ROI precisely, you can also measure developer productivity.

**[08:28](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=508s)** And who here knows how to measure developer productivity?

**[08:33](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=513s)** It's kind of an open question, right? So, uh, using the logic of your standard reduction proof, uh, this problem is intractable. So that's the end of my talk. I'm just here to tell you that this problem is intractable, and we should give up, right?

**[08:47](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=527s)** Well, in the real world, we often find tractable solutions, uh, to intractable problems. And so, uh, what the meat of this talk is, is really sharing a set of evaluation frameworks that we've presented to different customers.

**[08:59](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=539s)** Uh, not all of these are used by, uh, you know, any given customer. Um, but I wanted to give kind of like a, a sampling of the conversations that we've had.

**[09:07](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=547s)** Uh, and hopefully there'll be some time for Q&A at the end where we can kind of talk through this and, and, uh, see what other people are doing.

**[09:15](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=555s)** Okay, so framework number one, uh, is the famous roles eliminated, uh, framework. So this question gets asked a lot these days, especially, you know, on social media. Like, AI is here to take your job.

**[09:29](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=569s)** So how does this framework work? Well, in the classic framing, you buy the tool, the, the labor-saving tool. You observe ... You know, you're in the bean business or the, the widget business.

**[09:37](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=577s)** You observe that this tool yields an X percent increase, uh, in your capacity to build widgets. And then you can cut your workforce to meet the demands for whatever widgets you're selling.

**[09:48](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=588s)** Now, in practice, we have not encountered this framework at all in the realm of software development. Um, we do see it more prevalent in other kinda business units, you know, things that are more viewed as, like, cost centers, like, uh, support and things like that, um, especially like, uh, consumer-facing customer support.

**[10:07](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=607s)** But for software engineering, uh, for whatever reason, we haven't encountered this yet in any of our customers. And we think that the reason here is that, number one, you know, if you view your org as a widget factory, uh, then you're gonna prioritize outputting widgets.

**[10:22](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=622s)** But the, the thing is that very few engineering leaders, effective engineering leaders these days view themselves as widget builders. You know, the widgets are kind of an abstraction, uh, that don't apply to the craft of software engineering.

**[10:33](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=633s)** The other observation here is that the widgets that we're building, which is software at the end of the day, great user experiences, they're not really supply limited. So if you have, like, an extensive backlog, the question is, you know, if we made your engineers 20% more productive, would you go and, you know, do more, uh, 20% more

**[10:50](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=650s)** of your backlog? Or you just cut down 20% of your workforce and say, like, "You know, it's fine. We don't need to get to the backlog." And for 99% of the companies out there that are building software, the answer is no.

**[11:01](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=661s)** We wanna build a better user experience. These issues in our backlog are very important. We just can't get to them. So framework number one is kind of like, uh, talked about frequently, but in practice, we haven't really seen it as an evaluation criteria.

**[11:16](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=676s)** Framework number two is what I like to call A/B testing, uh, velocity. So how this works is you basically segment off, uh, your organization into two groups, uh, the test group and the control group.

**[11:29](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=689s)** And then, uh, you say group one gets the tool and group two does not. And then you go through your standard planning process. Most people, uh, as part of that planning process, what you do is you go and estimate the time that it will take to resolve, uh, certain issues.

**[11:44](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=704s)** So, you know, how long is this feature gonna take to build? How, how long is it gonna, uh, take to work through these bug backlogs? And then because you've divided the groups into two now, uh, you have some notion of, like, you know, how well you're executing against your, your timeline.

**[11:57](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=717s)** So you basically run this A/B test. Um, so Palo Alto Networks, one of our customers, uh, ran something similar to this. Uh, and the conclusion they drew was the, the approximate timelines got accelerated 20 to 30%, uh, using Cody.

**[12:12](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=732s)** And so this is a very kind of, like, rigorous scientific framework. Um, we see it come up now and then, uh, especially when, when companies are of a certain size and, and they, they're very thoughtful about this question.

**[12:24](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=744s)** Um, the criticisms about this framework are no two teams are exactly the same, right? Like, if you lop off your development org, you have, you know, your dev infrastructure on this side, maybe backend, and then you have front-end teams on this side.

**[12:35](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=755s)** It's hard sometimes to compare these, th- these different teams to each other because, uh, software development is very different, uh, in different parts of your organization. There's also confounding factors.

**[12:46](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=766s)** You know, maybe Team X, you know, had, a, an important leader or contributor depart. Uh, maybe Team Y, uh, you know, uh, suffered a bout of COVID that, you know, uh, blew through the team or, or things like that.

**[12:59](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=779s)** So you have to account for these things when, when make your evaluation. And this framework is also high-cost and effort. You basically have to do the subdivision. You give one group access to the tool, and then you have to run it for an extended period of time in order to gain enough confidence.

**[13:12](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=792s)** But provided you have the resources and the time to estimate it, we think this is a pretty good framework for honestly testing the ef- efficacy of, of an AI tool.

**[13:24](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=804s)** Okay, framework number three. Um, I call this time saved as a function of engagement. So if you have a productivity tool,

**[13:32](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=812s)** um, using the product should make people more productive, right? So if you have a code search engine, uh, the more code searches that people do, uh, that, that probably saves them time.

**[13:42](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=822s)** If it didn't save them time, there would be no reason why they would go to the search engine. And so in this framework, what you do is you basically go look at your product metrics, and you break down all the different time-saving actions, uh, you identify them, and then you kinda tag them with an approximate estimate of

**[13:58](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=838s)** how much time is saved in each action. And if you wanna be conservative, you can lower bound it. You know, like, you could say, like, "A code search probably saves me two minutes."

**[14:07](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=847s)** That's maybe, like, a, a lower bound because there's, there's definitely, like, searches where, oh my gosh, like, it saved me, like, half a day or, uh, maybe, like, a whole week of work because it prevented me from going down, uh, an unproductive rabbit hole.

**[14:20](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=860s)** But you can lower bound it and just say, like, "Okay, we're gonna get a lower bound estimate on the total amount of time saved." And then, uh, you go and ask your vendor, "Hey, can you build some analytics and share them with me?"

**[14:30](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=870s)** So this is something that we built for Cody, uh, you know, very fine-grained analytics to show, uh, the admins and the leaders in the org exactly what actions are being, uh, taken.

**[14:42](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=882s)** You know, how many explicit invocations, you know, how many chats, how many questions about the codebase, how many inline code generation actions, and those all map to a certain amount of time saved.

**[14:52](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=892s)** There's one caveat here, which is in, uh, products where you have, like, an implicit trigger, like an autocomplete, um, you can't rely purely on engagement because it's not the human opting in to engage the product, uh, each time.

**[15:05](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=905s)** It's sort of, like, implicitly shown to you. Um, and so there you tend to go with, uh, more of an acceptance rate criteria. You don't wanna do just raw engagements because then the product could just push a bunch of, like, low quality, uh, completions to you, and that would not be a good, uh, meas- metric of, of

**[15:20](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=920s)** time saved. So we have a lot of customers that do this. They appreciate it. One of the nice things about this is that because we're lower bounding, it makes the, the, the value of the software very clear.

**[15:31](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=931s)** Um, so a lot of, uh, developer tools, us included, I think, like, Cody is, like, nine dollars per month, and Sourcegraph is a little bit more than that, but it's like if you back out the math of how much an hour of a developer's time is worth, you know, typically it's around, like, a hundred to two hundred

**[15:45](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=945s)** dollars. It's like if you save, you know, a couple minutes, uh, a month, this kinda pays for itself in terms of productivity. Um, the criticisms of this framework is, of course, it's a lower bound, so you're not, uh, fully assessing the value.

**[15:59](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=959s)** If you go back to that picture I showed earlier of, you know, the dev journey where you're kind of bridging the gaps, uh, I think a big value of AI is actually completing tasks that hitherto or, uh, beforehand were just not completed because people got fed up, uh, or they got lazy, or they just had other things

**[16:15](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=975s)** to do. So this doesn't capture that. Um, it doesn't account for the second order effects of the velocity boost. Um, and it's good for kinda, like, day to day, like, "Hey, is this speeding up the team?"

**[16:26](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=986s)** But it doesn't capture some of the impact on key initiatives of the company.

**[16:32](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=992s)** So that leads to the fourth evaluation framework. So a lot of our customers track certain KPIs that they th- they think are correlated with engineering quality and business impact.

**[16:42](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1002s)** So lines of code generated. Does anyone here think lines of code generated is a good metric of developer productivity?

**[16:50](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1010s)** Okay, I think i- in twenty twenty-four, we can all say that it's not. We have seen this resurfaced in the context of measuring ROI of AI because, uh, it's almost like we've forgotten all the lessons that we learned about human developer productivity, and with AI, uh, generated tools, now it's like, oh, like, you generated, like, you know,

**[17:08](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1028s)** hundreds of lines of code for, uh, uh, a developer in a day. And so we, we noted that we were actually losing some deals on lines of code generated, and when we actually went and looked at the product experience, we were like...

**[17:19](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1039s)** At first, we were like, "Hey, you know, maybe we should... There's a product improvement here that we should be making because people aren't accepting as many lines generated by Cody."

**[17:26](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1046s)** But when we dug into this, we were like, oh, like, you know, the competitor's product, it's just more aggressively kinda, like, triggering and, and that's not, like, the sort of business that we wanna be.

**[17:35](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1055s)** So more and more, we're kind of pushing our customers to not tie to generic metrics or, like, high-level metrics, but identify certain KPIs that attend to changes that you wanna make in your organization.

**[17:48](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1068s)** So with Leidos, um, our, our big kinda government contracting, uh, customer, they identified a set of, uh, zones or actions that they felt were really important. Uh, they wanted to reduce the amount of time spent answering questions, spent bugging teammates, and m- uh, spend more developer time in these areas that they identified as value add.

**[18:09](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1089s)** Uh, three things mainly, building features, writing unit tests, and reviewing code. And so that's what we tracked for, for their evaluation period.

**[18:19](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1099s)** A fifth framework is impact on key initiatives. So this is the kinda like map your product to OKRs, uh, framework. Uh, and so there are a couple of companies where they're in the midst of a big code migration, like they're trying to migrate from, you know, COBOL to Java or, uh, maybe, you know, from, uh, React to

**[18:37](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1117s)** Svelte or the, or the latest JS framework. And these are kinda like top-level goals that the VP of engineering, um, really cares about. And so if you have a product that accelerates progress, uh, towards this, then the ROI is really just what's the value of bringing that forward by, you know, X number of months or, in some

**[18:55](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1135s)** cases, X number of years, or making it possible at all.

**[18:59](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1139s)** How do you measure how much you pulled it forward? Uh, that's a good question. So the question was how do you measure how much you pulled it forward? It is really a kind of judgment call with the engineering leader at that point.

**[19:10](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1150s)** Um, by the time they have this conversation with us, they've typically already started it or have had a few of these under their belt, and they have to have an idea of the pain.

**[19:19](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1159s)** Uh, and then they can assess kinda the shape of the product and, and the things that we do and estimate how much quicker it'll be done. We also have case studies demonstrating, like, hey, this thing that used to take, you know, a year or longer, we squished it into the span of, you know, a couple months.

**[19:35](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1175s)** Okay. And then the last framework is what I'll call survey. So this sounds like the least rigorous framework, but I think it's still highly valuable. Basically, it's just run a pilot, uh, have your developers use it.

**[19:45](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1185s)** You can compare against another tool, and then at the end of it, just ask your developers, uh, you know, which one was best. Um, more and more nowadays, we don't see this in an unbounded fashion.

**[19:56](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1196s)** Like, you know, in the kinda like twenty twenty-one ZIRP period, uh, people were just like, you know, "Whatever makes the developers happy, let's just go buy that." Nowadays, we see it in more of a bounded fashion, which is, um, you know, a lot of orgs, uh, you know, uh, allocate some part of their budget toward investing in

**[20:14](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1214s)** developer productivity and developer productivity tools. So that chart over there shows kind of the range of orgs surveyed in, uh, a, a survey run by the Pragmatic Engineer, Engineer newsletter, and it typically ranges somewhere between five and twenty five percent.

**[20:28](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1228s)** And so within that budget allocation, you have a certain amount of budget to allocate to tools. Um, then you basically say, s- uh, subject to that constraint, let me go ask my developers what tools they want the most.

**[20:42](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1242s)** Okay. So I'm basically out of time, but hopefully this gave you a kind of like a sampling of, of the flavors of different frameworks that are involved. This is something that we've had to work through through a lot of customers, ranging from very small startups to very large, uh, companies in the Fortune five hundred.

**[20:56](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1256s)** I just wanna say, you know, be skeptical of anyone saying P equals NP, of saying they, they have, uh, a precise way to measure AI ROI or developer productivity.

**[21:04](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1264s)** No framework is perfect. The most important thing I think is define clear success criteria. Um, that's something that both you, your internal teams, and stakeholders will appreciate, and also the vendor because they know what success looks like.

**[21:17](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1277s)** And then the last kinda final note here is productivity tools are often bottoms up, but we've actually found that top-down mandates with AI can sometimes help because developers can be a little bit of a skeptical crowd.

**[21:28](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1288s)** But if you believe firmly that this is where the future is going and that people have to update their skill set to make productive use of LLMs and AI, uh, to code more productively, we've actually seen success in this case, where a CEO basically says, "We're adopting Cody.

**[21:42](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1302s)** We're adopting code AI. Go figure out how to use this. It's not gonna be perfect, but it's something that is gonna play out over the next decade."

**[21:51](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1311s)** And then, sorry, one final thought. Um, as we move towards more automation, um, I like to think of two pictures in mind. So one picture is the graph on the right, which is a kind of like a landscape of, uh, code AI tools.

**[22:04](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1324s)** So on the left-hand side, you have the kinda like inline completions, you know, very basic, completing the next tokens that you're typing. And then on the far right, you have kinda like the fully automated offline agents.

**[22:15](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1335s)** And we're trying to make all these solutions more reliable, right? 'Cause like, uh, generative AI is sort of inherently unreliable. We're trying to make it more general and, and, uh, you know, uh, ma- make it productive in, in more languages and in more scenarios.

**[22:28](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1348s)** And we actually think that the, the, the path there is to go from the left-hand side to the right-hand side, you know, not ju- jumping straight to the full automation because that's a very difficult problem.

**[22:39](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1359s)** So we think the next phase of evolution for us is going from kinda like these inline code completion, uh, scenarios to more what we call online agents that live in your editor but can still react to human feedback and, uh, guidance.

**[22:52](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1372s)** And then the second picture is, you know, the Mythical Man-Month. I think a lot of people are familiar with this classic work. It talks about the classic fallacies with respect to, uh, developer productivity that a lot of companies make.

**[23:04](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1384s)** Um, one question I would pose to all of you is, have the fundamentals really changed? You know, as we have more, quote, unquote, "AI developers," uh, should we measure them by the same evaluation criteria?

**[23:15](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1395s)** And I would ch-- the, the, the challenge question I would pose to all of you is, you know, I think the lessons from the Mythical Man-Month is you prefer to have one very smart engineer who's highly productive over ten, maybe even a hundred mediocre developers who are kind of productive but need a lot of guidance.

**[23:32](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1412s)** And so as AI automation increases, the, the question is, do you want a hundred mediocre AI developers, or do you want a hundred X lever for, uh, the human developers, the really smart people who are gonna craft the user experience?

**[23:47](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1427s)** All right, that's it for me. Um, yeah, if you wanna check out Cody, [audience applauding] that's the URL. And, uh, that's my contact info if you wanna reach out later. Do we have time for questions or...

**[23:58](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1438s)** Um, we have time for perhaps one or two questions.

**[24:00](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1440s)** One or two questions?

**[24:00](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1440s)** I will run around with the microphone-

**[24:02](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1442s)** Okay

**[24:02](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1442s)** ... if anyone, just so we can catch it on audio. Cool.

**[24:09](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1449s)** Thanks. Thanks for Cody. You, you are the best guys. I tried them all. I'm staying with you. [laughs]

**[24:14](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1454s)** Oh, thanks.

**[24:14](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1454s)** Uh, you've got really good insight what's happening now with software development. So what is your intuition, uh, are we going to get away from coding, and the code would become a boilerplate, and we move to metaprogramming, or it will be still code, uh, as a main, uh, s- output of the senior engineer?

**[24:35](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1475s)** Yeah, that's a really good question. The, the usage patterns that we're observing now is more and more code is being written through natural language prompts. Like, I had an experience just on Friday, actually, where, like, Cody wrote eig- eighty percent of the code because I just kept asking it to write different functions that I wanted.

**[24:51](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1491s)** Uh, and that was nice because I was thinking at, like, the function level rather than the kinda like line-by-line code level. Yeah. And it was nice 'cause it allowed me to stay in flow.

**[24:59](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1499s)** But at the same time, like, the output was still code. And I, I really do think that, like, we're never gonna see a full replacement of code by natural language because it...

**[25:07](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1507s)** Code is nice because you can describe what you want very precisely, and that precision is important as a source of truth for what the software actually does.

**[25:15](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1515s)** Okay. I think that's probably it now.

**[25:17](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1517s)** Okay.

**[25:17](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1517s)** But thank you very much.

**[25:18](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1518s)** Thank you.

**[25:18](https://www.youtube.com/watch?v=0oTlgBfzNJ0&t=1518s)** Thank you. [audience applauding] [upbeat music]
