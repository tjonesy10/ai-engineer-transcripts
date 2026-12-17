---
title: "Real ROI: Lessons from Enterprises that have already succeeded with LLMs at Scale: Raza Habib"
video_id: "khcMErjUB8k"
url: "https://www.youtube.com/watch?v=khcMErjUB8k"
upload_date: "2024-12-31"
date_precision: "exact"
duration: "20:01"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4385
---

# Real ROI: Lessons from Enterprises that have already succeeded with LLMs at Scale: Raza Habib

[Watch on YouTube](https://www.youtube.com/watch?v=khcMErjUB8k) · uploaded 2024-12-31 · 20:01 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/khcMErjUB8k-real-roi-lessons-from-enterprises-that-have))

## Transcript

**[00:00](https://www.youtube.com/watch?v=khcMErjUB8k&t=0s)** [laughs] Thanks, Sean. Uh, all right.

**[00:15](https://www.youtube.com/watch?v=khcMErjUB8k&t=15s)** Nice to, nice to meet everyone. Um, fundamentally, what I wanna talk about today is really similar to the previous speaker in that I just wanna try and share some examples of, uh, customers who have achieved significant real ROI from building with LLMs and generative AI products and try and tease out some of the lessons that are common

**[00:34](https://www.youtube.com/watch?v=khcMErjUB8k&t=34s)** across all of those people. What are they doing that's the same? Um, and then hopefully, once I've done the kind of basics, the fundamentals, um, if there's time, I'll try and do some more, uh, kind of tactical tips and tricks, things that are maybe less obvious.

**[00:47](https://www.youtube.com/watch?v=khcMErjUB8k&t=47s)** Um, I'm gonna try and run through a lot of stuff, and so if I run out of time, maybe that tactical stuff will end up in Q&A. Uh, but we'll, we'll see, we'll see how it goes.

**[00:55](https://www.youtube.com/watch?v=khcMErjUB8k&t=55s)** Um, but maybe to just start with just a little bit of background on, on who I am and what Humanloop is. Like, why have I-- what have I done to earn the right to come here and talk to you about these tips and tricks or what, what does and doesn't work?

**[01:04](https://www.youtube.com/watch?v=khcMErjUB8k&t=64s)** So fundamentally, we were probably the first LLMOps platform, and we've been doing this for a couple of years now since, you know, even before ChatGPT, and we've helped hundreds of companies, both startups and larger enterprises, to try and get AI into production.

**[01:17](https://www.youtube.com/watch?v=khcMErjUB8k&t=77s)** We've seen a lot of people succeed. We've also seen a lot of people fail. And so what I'm gonna try and tease out is, like, what are the things that the companies that are succeeding doing right, um, [REDACTED:username] a very high level?

**[01:27](https://www.youtube.com/watch?v=khcMErjUB8k&t=87s)** Um, I'll try and go into a lot of detail about evaluations specifically, and then [REDACTED:username] the, [REDACTED:username] the end, kind of open up for Q&A and maybe chat about a little bit more of tactical stuff.

**[01:36](https://www.youtube.com/watch?v=khcMErjUB8k&t=96s)** Um, and I also have a-- kind of the team's also deeply technical, so sort of research experience in the past as well before doing this more hands-on product work.

**[01:44](https://www.youtube.com/watch?v=khcMErjUB8k&t=104s)** Um, and, and the other core message that I want people to take away from this is I think over the last year, year and a half, there was a lot of experimentation, a lot of testing stuff.

**[01:52](https://www.youtube.com/watch?v=khcMErjUB8k&t=112s)** There was the initial hype wave about LLMs. Um, and the, the other message that I want people to take away is that we are now [REDACTED:username] the stage that people are actually generating real revenue and real cost savings from this.

**[02:02](https://www.youtube.com/watch?v=khcMErjUB8k&t=122s)** It's no longer a stage of, like, some promised land in the future where you'll eventually get there. I can give significant examples across this talk, but, you know, here's one concrete one.

**[02:10](https://www.youtube.com/watch?v=khcMErjUB8k&t=130s)** Filevine's a customer of ours. They're in the legal space, so a regulated industry, somewhere it's very sensitive. You might have thought it would be harder to succeed with, with LLM products.

**[02:18](https://www.youtube.com/watch?v=khcMErjUB8k&t=138s)** They've been able to launch six products in the last year, and they've roughly doubled their revenue. And for a very late-stage, fast-growing, in a series D, series E startup, that's a substantial revenue uplift from these new products.

**[02:30](https://www.youtube.com/watch?v=khcMErjUB8k&t=150s)** Um, and so we're well past the stage of kind of, will this deliver value? I think we have the evidence to suggest that it's already there. Um, okay. So before I get into the details of, like, what are the fundamental lessons, I want us just to have some-- to be on the same page about what is the

**[02:44](https://www.youtube.com/watch?v=khcMErjUB8k&t=164s)** thing that we're trying to optimize. What are the components of an LLM application, and how does this tend to fit in together in practice? And I like to try and simplify everything.

**[02:53](https://www.youtube.com/watch?v=khcMErjUB8k&t=173s)** So across the whole talk, I'm gonna be trying to take complicated things and just make them seem significantly simpler. And I think fundamentally, most LLM applications are composed of just four key components that get chained together in various different ways.

**[03:05](https://www.youtube.com/watch?v=khcMErjUB8k&t=185s)** And I completely agree with what people were saying in the discussion before, that what you're trying to do is very quickly put a pipeline together and then optimize each of these components towards making something that's sufficiently robust.

**[03:15](https://www.youtube.com/watch?v=khcMErjUB8k&t=195s)** Um, and you know, there's a lot of frameworks out there that would suggest that this is very complicated, but fundamentally, like, each block is actually very simple. You have some base model.

**[03:23](https://www.youtube.com/watch?v=khcMErjUB8k&t=203s)** Maybe it's the large model provider. Maybe it's something small and fine-tuned. There's a prompt template, just a natural language instruction to the model. Some select-- data selection strategy. Am I using RAG?

**[03:32](https://www.youtube.com/watch?v=khcMErjUB8k&t=212s)** Am I populating this from an API? And then maybe you also augment this with function calling. And you chain these things together. But there really isn't much more to it than that.

**[03:40](https://www.youtube.com/watch?v=khcMErjUB8k&t=220s)** What makes it hard is not the complexity of the applications. It's like, how do I make each of these components actually good? Um, and that's where most of the work lies.

**[03:48](https://www.youtube.com/watch?v=khcMErjUB8k&t=228s)** One concrete example of, like, this framework in action, just so we have, like, one, you know, real application to think about. I think GitHub Copilot was the first really successful LLM app to drive real revenue in production.

**[03:59](https://www.youtube.com/watch?v=khcMErjUB8k&t=239s)** And same structure, right? There's a base model. It's been fine-tuned in this case 'cause they care about latency. They have a data selection strategy. So what they're trying to do is suggest code for you.

**[04:08](https://www.youtube.com/watch?v=khcMErjUB8k&t=248s)** So they're looking [REDACTED:username] the previous code just behind your cursor, the last ten or so files that you touched, and they're, they're just grabbing the most similar code from that and populating it into the context.

**[04:17](https://www.youtube.com/watch?v=khcMErjUB8k&t=257s)** Um, and they're very, very rigorous about evaluation, which we'll talk about in a moment. But fundamentally, same structure. Base model, prompt template, some data selection strategy, chained together. And, and there was also a comment in the last section about, like, systems and chains becoming more complicated over time.

**[04:32](https://www.youtube.com/watch?v=khcMErjUB8k&t=272s)** I actually think we're gonna see the opposite trend as the models get better. Like, a lot of the chaining and complexity that's being added right now is a workaround around the fact that the models aren't that good [REDACTED:username] tool selection or aren't that good.

**[04:43](https://www.youtube.com/watch?v=khcMErjUB8k&t=283s)** So I actually think that, uh, keep things simple, don't overcomplicate it, um, and just make these individual components good. Okay. That's all background. So, like, what are the fundamentals that I think you need to get right before we talk about the more tactical tricks and things?

**[04:58](https://www.youtube.com/watch?v=khcMErjUB8k&t=298s)** Um, and Colonel Boyd of OODA loop fame used to famously go around the Pentagon shouting [REDACTED:username] people, "People, ideas, machines," in that order. I think roughly the same thing applies if you're trying to build, um, an LM application.

**[05:09](https://www.youtube.com/watch?v=khcMErjUB8k&t=309s)** Fundamentally, you want the right people. What's the skill sets you need? What's the right mix of that? I think the next thing you need on the ideas front is, like, starting from clear evaluation criteria and thinking upfront about what feedback you're gonna capture in your application.

**[05:21](https://www.youtube.com/watch?v=khcMErjUB8k&t=321s)** Like, how are you gonna measure whether the thing is actually working? Um, and then finally, like, then you can think about the tooling and the infrastructure you need to make that right.

**[05:29](https://www.youtube.com/watch?v=khcMErjUB8k&t=329s)** And the teams that have succeeded, I think, do all of these things in a, in a particular way. So I'm gonna go through each one, and then I'll try and give concrete examples from either some of our customers or just people that I've spoken to and, and learned from in this space.

**[05:41](https://www.youtube.com/watch?v=khcMErjUB8k&t=341s)** Um, okay. So team composition. There's really two takeaways that I would be pushing quite hard here, and the first is that you probably need less machine learning expertise than you think.

**[05:51](https://www.youtube.com/watch?v=khcMErjUB8k&t=351s)** So-

**[05:51](https://www.youtube.com/watch?v=khcMErjUB8k&t=351s)** On the teams that have succeeded, they tend to be staffed more by generalist full-stack product engineers, you know, maybe the term AI engineer that this conference is about is starting to drift in that direction, and less by people who are fundamentally focused on model training.

**[06:06](https://www.youtube.com/watch?v=khcMErjUB8k&t=366s)** So the people to kind of the right of the API line, they care about products, they do know about prompting, they know about the models, but they're, they're not fundamentally machine learning people.

**[06:14](https://www.youtube.com/watch?v=khcMErjUB8k&t=374s)** And the second big takeaway that I think is the most fundamental one and the most underappreciated is how important domain experts are in getting to success here. Um, and I see someone waving me there.

**[06:24](https://www.youtube.com/watch?v=khcMErjUB8k&t=384s)** I totally agree. Um, and domain experts- [laughs] It-- Yeah, I, I'm thinking about the, the numbers of people. So, like, you kind of got high volume, the engineers, probably the most important being these domain experts.

**[06:37](https://www.youtube.com/watch?v=khcMErjUB8k&t=397s)** Um, and the reason they're really important is I think traditionally in software, the role of the product manager or domain expert was they produce the spec, and then, you know, they figure out what's needed, and someone else goes and implements it.

**[06:46](https://www.youtube.com/watch?v=khcMErjUB8k&t=406s)** And what LLMs have made possible is a much more direct contribution of those domain experts into the building of the application. They can be helping you create prompts. They can be helping define evaluations, providing feedback.

**[06:58](https://www.youtube.com/watch?v=khcMErjUB8k&t=418s)** You need to make sure that however you set this process up, and we'll come to tooling [REDACTED:username] the end, that those people can still be central. Um, and then finally, I do think you want some machine learning expertise.

**[07:07](https://www.youtube.com/watch?v=khcMErjUB8k&t=427s)** So it's possible to go too far the other way, and there are fundamental concepts like how do I build a representative test set and how do I think about evaluation that you want someone on the team to know about and be teaching everybody else, but they don't need to be doing hardcore machine learning model training.

**[07:22](https://www.youtube.com/watch?v=khcMErjUB8k&t=442s)** So you don't need PhDs and, and kind of people who have a lot of experience training stuff. You just need people with good, uh, data science background and knowledge.

**[07:30](https://www.youtube.com/watch?v=khcMErjUB8k&t=450s)** Okay, so that's team composition. A few examples. So I think my favorite example on this one is Duolingo, um, because [REDACTED:username] Duolingo, um... So they're one of our customers.

**[07:38](https://www.youtube.com/watch?v=khcMErjUB8k&t=458s)** The linguists do a ton of the prompt engineering. In fact, one of the PMs told me, I don't know if this is still true 'cause about six months ago, that they don't let the engineers edit prompts, that actually the linguists do all the prompt engineering, and then there's a right-- there's sort of a one-way direction of travel

**[07:51](https://www.youtube.com/watch?v=khcMErjUB8k&t=471s)** from there into production code because they're fundamentally the ones who know what good looks like, how to change it, how to look [REDACTED:username] the outputs and understand it. Um, [REDACTED:username] Filevine, there's, you know, is another example I mentioned earlier, and Ironclad's a good one too.

**[08:03](https://www.youtube.com/watch?v=khcMErjUB8k&t=483s)** You have a lot of legal expertise being directly involved in the process. Um, in Ironclad's case, they actually don't use, um, l-legal experts to do prompting, but in Filevine's case, they do.

**[08:12](https://www.youtube.com/watch?v=khcMErjUB8k&t=492s)** So they actually have legal professionals and people with legal expertise prompting the models and, and actually producing what is effectively production code, um, but just happens to be in natural language.

**[08:21](https://www.youtube.com/watch?v=khcMErjUB8k&t=501s)** And the reason I put, uh, Fathom on here as an example is-- So Fathom is a meeting note summarizer, smaller company, but I think it's a really good, uh, mental model for why domain expertise is so important.

**[08:33](https://www.youtube.com/watch?v=khcMErjUB8k&t=513s)** So they're doing summarization, and you can think to yourself, like, what makes a good summary? They're summarizing meeting transcripts, and it's so context-dependent. There's no, like, answer to the correct summary for a meeting.

**[08:43](https://www.youtube.com/watch?v=khcMErjUB8k&t=523s)** It's like, who is it for? In what context? And there's one product manager [REDACTED:username] Fathom who's done the majority of the prompting for their different meeting summaries. So if you're a salesperson, you get a different summary.

**[08:53](https://www.youtube.com/watch?v=khcMErjUB8k&t=533s)** If you're a product manager doing a one-on-one, you get a different summary. But an engineer, how could you rely on them to have that domain knowledge? It wouldn't make sense.

**[09:00](https://www.youtube.com/watch?v=khcMErjUB8k&t=540s)** And so, you know, you really do want someone like the product manager to be, to be deeply involved. So, so point number one, team composition, center of domain experts.

**[09:09](https://www.youtube.com/watch?v=khcMErjUB8k&t=549s)** You don't need as much ML expertise as you probably think. The teams that we've seen succeed the most tend to have a balance of, like, lots of generalist engineers, lots of subject matter experts, a little bit of machine learning.

**[09:19](https://www.youtube.com/watch?v=khcMErjUB8k&t=559s)** Um, okay. The next point is that you need to make evaluation sort of baseline evaluation the core to what you're doing. We, we spoke about, you know, there's being that simple block that you're optimizing over, decisions over model, over data selection strategy, um, prompt templates and tools, but there's a combinatorially large number of decisions there very quickly.

**[09:38](https://www.youtube.com/watch?v=khcMErjUB8k&t=578s)** And if you don't have a good evaluation strategy in place, then it's really difficult to make those choices. A lot of teams spin their wheels, making changes, eyeballing things, thinking they're improving them, or they just don't trust it enough to put it in production, especially if it's something that's reasonably high stakes.

**[09:53](https://www.youtube.com/watch?v=khcMErjUB8k&t=593s)** So I think you have to start with evaluation, and I also think defining the evaluation is in some sense defining the spec. Like, you're saying what good looks like and what you ultimately care about.

**[10:02](https://www.youtube.com/watch?v=khcMErjUB8k&t=602s)** So how do the, the best companies do this? The companies that I've seen that succeed really well have evaluation [REDACTED:username] every stage of development in different forms. So during prototyping, you know, you're just va- trying to validate a new idea.

**[10:14](https://www.youtube.com/watch?v=khcMErjUB8k&t=614s)** It's highly iterative. You're experimenting. Like, is something even possible? And here you're trying to evolve the evaluation criteria alongside your, um, the development of the application itself. So people will often put out a, a shitty prototype very quickly internally, maybe even something that doesn't have the full UI wired up, and they're just trying to get a sense

**[10:33](https://www.youtube.com/watch?v=khcMErjUB8k&t=633s)** of, like, what does good look like? And usually from that comes some evaluation criteria. And so there's this kind of back and forth evolution of, like, what are-- what should I be evaluating?

**[10:43](https://www.youtube.com/watch?v=khcMErjUB8k&t=643s)** And they tend to then distill those down into evaluations that will be used more rigorously as they get towards production. And then once you're in production, then obviously you need to be able to monitor things, um, how are stuff behaving in the wild, and also to drill down and understand, like, if something goes wrong, why did it

**[10:59](https://www.youtube.com/watch?v=khcMErjUB8k&t=659s)** go wrong, and be able to fix that. And then finally, one concern that comes up a lot from people is, "I'm gonna go in and change a prompt. I noticed a problem, but how do I know that I'm not causing regressions elsewhere?"

**[11:09](https://www.youtube.com/watch?v=khcMErjUB8k&t=669s)** Or a new model's come out, and I wanna shift to it, but I don't know whether I'm gonna, like, introduce accidental mistakes. If you've built evaluation well from the start, then a lot of these problems solve themselves.

**[11:19](https://www.youtube.com/watch?v=khcMErjUB8k&t=679s)** And so that's why I think it's really critical to think about evaluation [REDACTED:username] the beginning. There's various reasons why it's hard. I'm not gonna have time to go into it in detail, and I think a lot of this now has become, um, kind of consensus knowledge.

**[11:33](https://www.youtube.com/watch?v=khcMErjUB8k&t=693s)** So I'm gonna skip past this one, but ask me questions [REDACTED:username] the end if we care about it. But I would say that ultimately the ground truth answer to evaluation is, like, your users know what right is, especially on the more subjective things, if you're doing summarization or question answering or whatever it might be.

**[11:49](https://www.youtube.com/watch?v=khcMErjUB8k&t=709s)** So end user feedback's really priceless. I give the example of GitHub Copilot here. They use quite a complicated, um, end user feedback mechanism to measure how good things are.

**[11:58](https://www.youtube.com/watch?v=khcMErjUB8k&t=718s)** So they're looking [REDACTED:username] both, like, was a suggestion accepted, but also did the code that they suggested stay in your code base, and how much of it [REDACTED:username] various different intervals?

**[12:06](https://www.youtube.com/watch?v=khcMErjUB8k&t=726s)** So they have a really rich signal from their end users about whether or not it's working. Um, but it's hard to get, right? So we do see lots of apps building this in.

**[12:14](https://www.youtube.com/watch?v=khcMErjUB8k&t=734s)** ChatGPT has it. We've seen it in others. Thumbs up, thumbs down, copy-paste, regenerate, right? All of these different, um, signals of end user feedback. Um, really priceless, like really important to try and build into your application.

**[12:26](https://www.youtube.com/watch?v=khcMErjUB8k&t=746s)** And the teams that succeed well think about this [REDACTED:username] the design stage. Like, how am I going to build these implicit signals of feedback into the application? It tends to be lower volume though than you would like, and you can't get it during development, so it's not a, it's not a panacea.

**[12:40](https://www.youtube.com/watch?v=khcMErjUB8k&t=760s)** I would say that we tend to see four different types of, um, feedback that get collected from in-appli- in applications. So one is actions, like what did the user do when they were-- received a generation?

**[12:52](https://www.youtube.com/watch?v=khcMErjUB8k&t=772s)** Issues is, like, someone actually just flagging a specific issue, um, direct votes, and then corrections. If you're generating a summary, writing an email, doing things like that, it's actually very rich data to log the corrections or any edits that your users make.

**[13:06](https://www.youtube.com/watch?v=khcMErjUB8k&t=786s)** It can be very helpful to improving things down the line. Um, okay. So that's like, um, end user feedback, but you don't have it during development. So the other thing that we see teams doing a lot is trying to build, um, a scorecard of different types of evaluators.

**[13:20](https://www.youtube.com/watch?v=khcMErjUB8k&t=800s)** And the difference between the teams that are doing well here versus the ones that do less well is the extent to which they break down the subjective criteria that they're measuring into small individual components that can be independently tested.

**[13:33](https://www.youtube.com/watch?v=khcMErjUB8k&t=813s)** So, you know, we see teams using LLM-as-judge, and that can go really badly or it can go quite well. Um, and the difference is sort of not expecting too much from the models.

**[13:42](https://www.youtube.com/watch?v=khcMErjUB8k&t=822s)** If you ask the model, "Is this a good piece of writing?" that's a very ambiguous, subjective evaluation. You're gonna get very noisy data. And if you ask the model if it prefers one of a few different options, there's lots of sort of biases that come into the ordering that you show things that you need to be aware

**[13:56](https://www.youtube.com/watch?v=khcMErjUB8k&t=836s)** of. But you can break things down into much more specific questions. Is the tone of voice in this passage appropriate for a child, you know, if I'm doing a, a school lesson level project?

**[14:06](https://www.youtube.com/watch?v=khcMErjUB8k&t=846s)** Or is this piece of text-- does it contain these five points that I always need to have in my structure, right? Those kinds of questions LLM-as-judge works well at.

**[14:15](https://www.youtube.com/watch?v=khcMErjUB8k&t=855s)** And then you always have your traditional code-based metrics, precision, recall, latency, that you would always have. Um, we've not been able to see examples where people can get fully away from human evaluation.

**[14:25](https://www.youtube.com/watch?v=khcMErjUB8k&t=865s)** Almost all of the best teams still have some amount of manual annotation that they augment with more scalable methods. Um, and then you're optimizing on this Pareto frontier, right?

**[14:34](https://www.youtube.com/watch?v=khcMErjUB8k&t=874s)** So it's never the case that, like, one system is, like, just better across the board [REDACTED:username] all of these things. It's usually a trade-off, which is why you wanna have a scoreboard of different metrics that you can look [REDACTED:username] and then say, "Okay, this one's more expensive, but it's a significant lift in, you know, helpfulness or whatever

**[14:50](https://www.youtube.com/watch?v=khcMErjUB8k&t=890s)** it is that I most care about. Like, am I happy with that trade-off?" Which is a little bit different from traditional machine learning, right? Where we would, like, try and have a single number that we're optimizing, because here we're not caring about, like, how good is the model.

**[15:02](https://www.youtube.com/watch?v=khcMErjUB8k&t=902s)** We're caring how good is the product experience for the end users, and that's much more multifaceted and has more trade-offs. Um, and, you know, some concrete examples of this.

**[15:11](https://www.youtube.com/watch?v=khcMErjUB8k&t=911s)** We did the GitHub one already. Um, I think, like, Hex is a great example of this. I was speaking to Bryan Bischof, their head of AI, a couple of weeks ago, and he was talking about how they break down each of their evaluation criteria into small pieces that are essentially binary that they can score independently of each

**[15:25](https://www.youtube.com/watch?v=khcMErjUB8k&t=925s)** other and then take those in aggregate together to try and get, um, an overall view. And he was the one who said kind of, "If you're seeking this single God metric, you're probably taking, taking the wrong path."

**[15:35](https://www.youtube.com/watch?v=khcMErjUB8k&t=935s)** Um, and Vanta's a really interesting example where they still rely, like, reasonably on a mixture of automated evaluation but plenty of human feedback as well because it's so high-stakes and they're in a, in a regulated place.

**[15:46](https://www.youtube.com/watch?v=khcMErjUB8k&t=946s)** And so they need to be really confident of that-- of those end results. I'm, I'm gonna keep running 'cause I'm very conscious of time, but people just, uh, shout out what you want questions about [REDACTED:username] the back, and I can dig into things.

**[15:57](https://www.youtube.com/watch?v=khcMErjUB8k&t=957s)** So the, the last point I wanna talk about is, like, okay, if you've got the people right, and you've got the ideas right in terms of building your evaluation criteria and getting the spec correctly, you design things that you will be able to capture end user feedback.

**[16:08](https://www.youtube.com/watch?v=khcMErjUB8k&t=968s)** You have a test set, uh, a suite of tests that you can use for regression testing. Then, like, how should you think about what tooling you either wanna build or buy or kind of use for this process?

**[16:18](https://www.youtube.com/watch?v=khcMErjUB8k&t=978s)** And I think there's three things that we've seen be really important. The first one is designing whatever system you're building to optimize for team collaboration. So that, you know, we-- you've got prompts which are natural language artifacts.

**[16:30](https://www.youtube.com/watch?v=khcMErjUB8k&t=990s)** They act like code. If you store them in your code base and just treat them as normal code, you alienate those domain experts who you want to be deeply involved in the process.

**[16:38](https://www.youtube.com/watch?v=khcMErjUB8k&t=998s)** And so try and design things in such a way that domain experts can be involved both in prompt engineering and critically in evaluation. They may not know enough about how test sets work and metrics to drive the process themselves, but they're ultimately the ones who know what good looks like.

**[16:52](https://www.youtube.com/watch?v=khcMErjUB8k&t=1012s)** Um, the second thing is make sure that you're able to include evaluation [REDACTED:username] every stage of the process. So right from the beginning during prototyping, you want lightweight evaluations.

**[17:02](https://www.youtube.com/watch?v=khcMErjUB8k&t=1022s)** You want to be able to do evaluation for monitoring, and you also want it for regression testing. Um, and then the last one is that I think you want really comprehensive logging.

**[17:10](https://www.youtube.com/watch?v=khcMErjUB8k&t=1030s)** Like ideally, you just wanna be capturing inputs and outputs [REDACTED:username] every stage, and you wanna be able to replay these things and also to be able to take data points from your logs and put them into test sets of edge cases or things that you wanna make sure that you succeed on in the future.

**[17:23](https://www.youtube.com/watch?v=khcMErjUB8k&t=1043s)** And those are like three fundamental, like, bits of tooling that almost everyone we've worked with has either bought or built themselves. And obviously, like, I'm biased because we're building tooling of this kind, but I'll try and give some examples of companies that have also built stuff themselves, and some of this is open source, um, so you can

**[17:39](https://www.youtube.com/watch?v=khcMErjUB8k&t=1059s)** go and look [REDACTED:username] it. So one very concrete example here is, um, is Rivet, which is an open source library that was built by Ironclad. And, uh, their CTO said to me that, like, they almost gave up on agents before they had this tooling.

**[17:50](https://www.youtube.com/watch?v=khcMErjUB8k&t=1070s)** So they started to build agents. They added a whole bunch of function calls. It worked well with one. It worked well with two. And then once they added their third and fourth things, the whole system started sort of failing, and they were almost ready to give up on it.

**[18:02](https://www.youtube.com/watch?v=khcMErjUB8k&t=1082s)** And one of his engineers had gone and built this logging and rerunning infrastructure kind of as a weekend project secretly, um, to try and making it run. And it was only after they had that ability to debug these traces that they realized that actually they were able to get to performance that now is in production.

**[18:17](https://www.youtube.com/watch?v=khcMErjUB8k&t=1097s)** And I think for their biggest customers, something like fifty percent of their contracts are being auto-negotiated. But that wasn't possible without the tooling. Um- Linus gave a talk yesterday about kn- how Notion does this, um, [REDACTED:username], [REDACTED:username], uh...

**[18:29](https://www.youtube.com/watch?v=khcMErjUB8k&t=1109s)** And he was speaking in a lot of detail about the logging that they have, and in particular, this ability to go and find any AI kind of run from production and re-run it and make changes to it.

**[18:39](https://www.youtube.com/watch?v=khcMErjUB8k&t=1119s)** And, and fundamentally, you know, that's the system that we've been trying to build [REDACTED:username] Humanloop as well, which is how do you take each of these components to your system, the prompts, the tool definitions, your evaluators, and the data sets, and then iterate on each of them with feedback very quickly whilst having everything logged.

**[18:55](https://www.youtube.com/watch?v=khcMErjUB8k&t=1135s)** Um, and, you know, I mentioned Filevine [REDACTED:username] the beginning having been able to sort of roughly double their ROI as, like, one really concrete example. Like, they're one of the people who've done this with us, and for them [REDACTED:username] least, we've become their system of record for all of their prompts in production, um, and also the place

**[19:12](https://www.youtube.com/watch?v=khcMErjUB8k&t=1152s)** where their domain experts, who are in this case legal professionals, are working with data scientists and PMs. So obviously we're not the only ones out there doing this, but I think it shows a really concrete example of how this can drive actual either large cost savings or real revenue.

**[19:25](https://www.youtube.com/watch?v=khcMErjUB8k&t=1165s)** It's not, it's not just a hypothetical anymore. Okay, I'm gonna end there, um, and- [laughs] ... and then open up- Wow, straight into this ... open up for questions. [laughs] Um, and if you scan this QR code, I think you can get the PowerPoint presentation and a bunch of other goodies as well.

**[19:59](https://www.youtube.com/watch?v=khcMErjUB8k&t=1199s)** Woo-hoo. [audience applauding] [upbeat music]
