---
title: "Make your LLM app a Domain Expert: How to Build an Expert System — Christopher Lovejoy, Anterior"
video_id: "MRM7oA3JsFs"
url: "https://www.youtube.com/watch?v=MRM7oA3JsFs"
upload_date: "2025-07-28"
date_precision: "exact"
duration: "19:18"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4041
---

# Make your LLM app a Domain Expert: How to Build an Expert System — Christopher Lovejoy, Anterior

[Watch on YouTube](https://www.youtube.com/watch?v=MRM7oA3JsFs) · uploaded 2025-07-28 · 19:18 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/MRM7oA3JsFs-make-your-llm-app-domain-expert-build))

## Transcript

**[00:00](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=0s)** [upbeat music] Hi, everybody.

**[00:15](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=15s)** So I'm Christopher Lovejoy. I'm a medical doctor turned AI engineer, and I'm gonna share a playbook for building a domain-native LLM application. Uh, so I spent about eight years, um, training and working as a medical doctor, and then I've spent the last seven years building AI systems that incorporate medical domain expertise.

**[00:34](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=34s)** Um, and I did that at a few different startups. So I worked at a, a health tech startup called Cera Care, um, doing tech-enabled home care. Uh, the startup recently hit 500 million ARR.

**[00:44](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=44s)** Um, worked at various other startups, and I currently work at Anterior. And Anterior is a New York-based clinician-led, uh, company. We provide clinical reasoning tools to automate and accelerate, uh, health insurance, um, and healthcare administration.

**[01:01](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=61s)** Uh, we serve about 50 million... We serve, uh, health insurance providers that cover about 50 million lives, uh, in the US, and we spend a lot of time thinking about what does it mean to build a domain-native LLM application, whether it's in healthcare, um, or otherwise.

**[01:16](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=76s)** And that's what I'm gonna talk about today. And in particular, our bet really is that when it comes to vertical AI applications, the system that you build for incorporating your domain insights is far more important than the sophistication of your models and your pipelines.

**[01:30](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=90s)** So the limitation these days is not, like, how powerful is your model and whether it can, uh, reason to the level that you need it to. It's more can your model understand the context, um, in that industry for that particular customer, uh, and perform, perform the reasoning that it needs to?

**[01:46](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=106s)** And the way that you enable that and the way that you, uh, kind of iterate quickly with your customers is by building the system around it, and there's various components to that, and that's what I'm gonna talk about.

**[01:57](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=117s)** So this is the kind of high-level schematic, and we're gonna go through each of these parts, um, throughout the talk. Uh, as you'll see, right in the middle there's the, the PM, um, and this is...

**[02:07](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=127s)** You know, in our experience, it makes sense for this to be a domain, um, expert, um, product manager. So in our context, it's clinical. Um, and I'm gonna go through, go through this in more detail shortly.

**[02:17](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=137s)** But first, I think it's worth taking a quick step back and asking, you know, why is it so hard to successfully apply large language models to specialized industries?

**[02:26](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=146s)** We think it's because of the last mile problem, and what I mean by the last mile problem is, is this problem that I, I kind of touched on just now around, uh, giving the model and your, your kind of AI system more generally context and understanding of the specific workflow for that customer, for that industry.

**[02:42](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=162s)** Um, and I'm gonna illustrate that with an example, um, from a clinical case that we've processed. Our AI Anterior is called Florence, and a [REDACTED:age] [REDACTED:gender] patient, uh, presented with right knee pain.

**[02:59](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=179s)** The doctor recommended a knee arthroscopy, and as part of deciding whether this treatment was appropriate, whether the doctor made a, an appropriate decision, Florence needs to answer various questions.

**[03:09](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=189s)** Uh, one of those questions is, is there documentation of unsuccessful conservative therapy for at least six weeks? Um, and, you know, on the surface of it, that might seem relatively simple.

**[03:19](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=199s)** I mean, I appreciate maybe not a lot of doctors in the room, so you might not know necessarily what conservative therapy is. But, um, actually, there's a lot of kind of, like, hidden complexity in answering a question like this.

**[03:31](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=211s)** So for example, you know, conservative therapy, um, typically what we mean by conservative therapy is when there's some kind of option for, uh, you know, a more aggressive treatment, maybe a surgical operation.

**[03:42](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=222s)** That's like the, the, you know, the surgical treatment, and then if you're deciding not to operate and you wanna try something conservative first, that's like the conservative therapy. So it might be, you know, do physiotherapy, uh, lose weight, um, do kind of, you know, non-invasive things that might, uh, help resolve the problem.

**[03:58](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=238s)** But actually, there's some amb-- there's still some ambiguity there because, uh, you know, in some cases, giving medication might be a conservative therapy. In some cases, that's actually the more aggressive treatment, and there's something else that's more conservative.

**[04:08](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=248s)** Um, so there's one layer of ambiguity there. Then when we talk about unsuccessful, um, well, what does unsuccessful mean? Let's say that somebody has, uh, some knee pain, they do some treatment, and their symptoms improve significantly, but they don't, like, fully resolve.

**[04:22](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=262s)** So is that successful? Do we need, like, a full resolution of symptoms, or is it just, like, a partial resolution is enough? If it's partial, like, at what point is that enough to be quantified as successful?

**[04:32](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=272s)** Um, so again, there's kind of complexity and nuance with, with how that's interpreted. And then finally, documentation for at least six weeks. Again, you know, documentation, are we saying that the medical record said they started physical therapy eight weeks ago, then it's never mentioned again?

**[04:48](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=288s)** We can therefore assume that they've been doing it for, for eight weeks? Uh, or do we need, like, explicit documentation that they started treatment, they did it for eight weeks, and, you know, it, it is completed?

**[04:59](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=299s)** Uh, where, where do, where do we kind of, like, draw the line there in terms of what we can infer?

**[05:06](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=306s)** Um, and yeah, just kind of coming, coming back to echo our point. So this is really our bet, that the system is more important. Uh, we believe that in every vertical industry, the, uh, you know, the team, the company that wins is the one that builds the best system for taking those domain insights and quickly translating them

**[05:22](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=322s)** into the pipeline, giving it that context, and, and iterating, um, to create those improvements.

**[05:30](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=330s)** Um, and we also, uh, you know, found... I guess, to talk to this counterpoint, the models, I mean, models obviously are important, um, and the, the progress in models makes it easier to have a good starting point, but that's only getting you up to a certain baseline.

**[05:42](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=342s)** And we found we kind of hit a saturation around, like, 95%, uh, level. So we invested a lot of time and effort in improving our pipelines. Um, obviously, 95% is still, still pretty reasonable, and this is at performing the, like, primary task that our, our AI system does, which is approving these care requests, um, in a health

**[05:59](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=359s)** insurance context. Um, so we're at 95%, and we then iterated based on this system, um, that I'm gonna walk through, and we've really got to, you know, kind of almost silly accuracy of, like, 99%.

**[06:10](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=370s)** Uh, we got this KLAS Points of, um, Light award a few weeks ago for this. Um, and really what we found here and what we observed is that the, the models reason very well.

**[06:21](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=381s)** They get to a great baseline. But if you're in an, in an industry where you really need to eke out that, like, final mile of performance, um, you need to be able to then kind of give the model, give the pipeline that, that context.

**[06:33](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=393s)** Uh, so how do we do that? Well, we call this our Adaptive Domain Intelligence Engine, and what this is performing is it's taking customer-specific domain insights, and it's converting them into performance improvements, um, and kind of building a system around that.

**[06:49](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=409s)** And there's broadly two main parts to this. The first part is the measurement side of things. So, you know, how is, how is our current pipeline doing? Um, and then the rest of this is the, uh, improvement side.

**[07:01](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=421s)** So I'm gonna talk first a bit about... more about measurement in, in more detail, and then, and then a bit about improvements. So measuring domain-specific import, uh, performance.

**[07:10](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=430s)** The first thing, um, and I think, you know, a lot of this is, is really just kind of back practice, best practice more generally. But, um, the first step is to define what is it that your users really care about as metrics.

**[07:21](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=441s)** So in a health context, obviously, I've been talking about medical necessity reviews. Um, this is our bread and butter. And there, the customers really care about false approvals. They want to minimize false approvals because a false approval where you've approved care means that, you know, a patient who didn't need the care might get given some care they

**[07:36](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=456s)** don't need. And obviously, from an insurance provider point of view, they're then paying for treatment that they don't necessarily want to pay for. Um, and often defining these metrics is like a collaboration between the domain experts in your company and the customers to kinda, like, really translate what are the metrics that you care about.

**[07:50](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=470s)** There might be, like, one or two, or, like, usually, there's a few metrics that matter most. So in a few other industries, like legal, when you're analyzing contracts, it might be that you really wanna minimize the number of, uh, missed critical terms when you're, when you're identifying these clauses in the contract.

**[08:03](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=483s)** For fraud detection, your top-line metric might be something like preventing, um, dollar loss from fraud. You know, education, it might be you wanna optimize for test score improvements. Um, I think it's, it's definitely a helpful exercise to push yourself to think of, like, really, if I'm optimizing for, like, one or two metrics, what is, like, the metric

**[08:18](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=498s)** that is most important? Um, and then what you can also do hand-in-hand with that, um, which is very helpful, uh, just going off the bottom there a little bit, but, uh, is designing a Failure-mode ontology.

**[08:32](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=512s)** And what I mean by this is taking the task that you're performing and identifying what are all the different ways in which my AI fails. And it might be at the level of, like, higher order categories.

**[08:41](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=521s)** So for example, here we've got medical record extraction, clinical reasoning, and rules interpretation. We found that for medical necessity review, these are the three broad categories, the three broad ways in which the AI can fail.

**[08:51](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=531s)** And then within those, there's various, like, different subtypes. Um, and this is an iterative process. There's, like, various techniques for doing this. Um, I think it, it's important here to bring in your domain experts.

**[09:01](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=541s)** I think one failure mode is that you have somebody kind of looking at your AI traces in isolation and coming up with these, um, who don't necessarily have the context on how things are, are working.

**[09:09](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=549s)** I think this is a, a step that's critical to have domain experts, uh, leading this process.

**[09:15](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=555s)** Um, but really, I think the, the big value add is when you do both of these at the same time, um, together. Because what this gives you, uh, and, and this is a, this is a dashboard that we've built internally.

**[09:26](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=566s)** I, I appreciate the text might be a little bit small. Um, but essentially, on the right-hand side, you have a patient's medical record. You also have the guidelines that are...

**[09:33](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=573s)** the record is being appraised against. On the left-hand side, you have the AI outputs. Um, so this is the decision that it's made, the reasoning behind its decision. And what we enable our domain experts to do here, enable our clinicians, is they can come in, they can mark whether it's correct or incorrect.

**[09:48](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=588s)** And if it's incorrect, then this box here is for, um, defining the failure mode. So from that ontology we just saw on the slide before, they can say, "This failed in this way."

**[09:57](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=597s)** And doing those at the same point and having your domain expert sit at that point doing both of these is, uh, super valuable because it then enables you to understand things like this.

**[10:08](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=608s)** So on the X-axis here, we have number of false approvals. That's the metric that we really care about in our context. And then we have the different failure modes on, on the, uh, Y-axis.

**[10:16](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=616s)** And obviously, that tells us that if we want to minimize our false approvals, and we want to, like, optimize for this, this top North, North Star metric that we care about, these are what we wanna address first, like, kind of in this order, um, which as a PM is then a useful piece of information to help you

**[10:30](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=630s)** prioritize, uh, the work that you want to do.

**[10:35](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=635s)** So that's the measure side of things. I'm now gonna go on to talk about the, um, the improvements,

**[10:41](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=641s)** um, and particularly with this domain-specific context. So

**[10:48](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=648s)** what that also gives you, this kind of failure mode labeling we talked about before, is you get these ready-made datasets that you can iterate against. And these datasets are super valuable because they're coming directly from production data, which means you know that they're representative of the kind of input data distribution that you're going to see, more so

**[11:05](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=665s)** than synthetic data would be. Uh, and you can now, you know, when you, you had those priorities on the previous slide, we saw which sort of failure modes were causing the most false approvals.

**[11:14](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=674s)** We can then pick that dataset of, you know, a hundred cases that came through prod in the last week that had this particular failure mode. You can give that to an engineer, an engineer can iterate against it, and you can keep on testing, "Okay, how is my performance against that particular failure mode right now?"

**[11:29](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=689s)** And that lets you do something like this, where on the X-axis here we have the pipeline version. On the Y-axis, we have the performance score. Um, by definition, on these floors, we're, we're starting very low for each of these, like, failure mode datasets.

**[11:40](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=700s)** But every time you increment your pipeline version, maybe you spent some time focusing on this particular failure mode, and, and you were able to get a big jump in performance.

**[11:47](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=707s)** Um, and then you can see the other ones also jumping up as well, um, on kind of subsequent releases. And you can also use this to then track that you're not regressing on any particular failure mode as well.

**[11:56](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=716s)** Um, so it's a useful, useful, uh, visualization to be able to make.

**[12:02](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=722s)** And you can then go one step further and actually bring your domain experts into the kind of improvements in the iteration itself. And what that looks like is creating this tooling that enables a domain expert, who's not necessarily technical, to come in.

**[12:16](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=736s)** They can then suggest changes to the application pipeline. They can also suggest new domain knowledge that's made available to the pipeline. And obviously, they're the best positioned to be making these kind of, um, you know, opinions of what sort of domain knowledge might be, might be relevant.

**[12:30](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=750s)** And then you have your pipeline in the middle that's ready to use those if it wants to. And on the right-hand side, you have those domain evals, which might be these failure set evals.

**[12:37](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=757s)** You might have more generic eval sets as well. And they can then tell you in a data-driven way, okay, given this domain knowledge suggestion from a domain expert, should that go live in the platform?

**[12:47](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=767s)** And now it's in production, and, and then, um, you know, it should be improving the performance for, for live customers. Um, and this whole loop can happen very quickly.

**[12:54](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=774s)** So for example, and I think actually on the next slide... Yeah, I'll just show, um, so this is the dashboard we saw before, but this is with this extra button, which is like a domain knowledge addition button.

**[13:05](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=785s)** And so again, we're keeping the same context. We have, uh, you know, a domain expert, a clinician coming in here. They're reviewing the case. They're saying, is it correct?

**[13:12](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=792s)** Is it incorrect? They're saying, what's the failure mode? And now they can say, "I think this domain knowledge would be helpful for the application's performance." And, uh, you know, it might be, I think in this case, I appreciate it might not be that easy to read, but, um, the model's kind of making some, some mistake related to

**[13:28](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=808s)** understanding suspicion of a condition because the patient, like, has the condition, and it says, oh, there's no suspicion of the condition. Um, but actually they, they have it. And like, there's, there's, like, you could give some information to the model for the medical context of how we interpret suspicious or suspicion as a word that would then influence

**[13:44](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=824s)** the answer. Um, or it could be that maybe the reasoning, uh, uses some kind of scoring system, and you realize actually the model doesn't have access to that scoring system.

**[13:51](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=831s)** You could, again, you could add that as domain knowledge, um, to continually build out what the, what the model can handle. And what that helps with... Yeah, in term- in terms of kind of the iteration speed from that, you can do that.

**[14:04](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=844s)** Maybe you wanna let your evals automatically let that go in, or maybe you want to, um, have some kind of human-in-the-loop, but it just means that you can have this very quick process.

**[14:11](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=851s)** This prod case comes through, you analyze it, you, um, by a, a, through a clinical lens, and then the same day, you've essentially fixed it because you've added the domain knowledge that should solve it.

**[14:20](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=860s)** You can prove that with the evals, and then it's live.

**[14:26](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=866s)** And what this means is that, you know, these domain expert reviews that are really kind of powering a lot of the insights you're getting here are giving you three main things.

**[14:32](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=872s)** They're giving you performance metrics, they're giving you these failure modes, and they're giving you these suggested improvements, um, all in one.

**[14:40](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=880s)** Yep.

**[14:40](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=880s)** Can you define domain expert? Like, what level are we talking about?

**[14:45](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=885s)** Yeah, good question. So the question is, um, how do you define a domain expert? Like what level of, of expertise do you need here? I think it really depends on the specific, like, workflow that you're doing, um, and what you're kind of optimizing for.

**[14:55](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=895s)** So in our context, if you're optimizing for clinical reasoning and the quality of the clinical reasoning, you therefore want somebody with, like, as much clinical experience, ideally a doctor.

**[15:04](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=904s)** Um, you know, ideally, they have relevant expertise in the specialty that you're dealing with. Uh, but it, but it kinda really depends on your use case. It might be that there's actually simpler things we also, um, can, can do, in which case, that level of expertise is not necessary, and you could have, you know, like a more

**[15:19](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=919s)** junior clinical person. But the, the idea being that it's either, like, a nurse or a doctor or, or somebody that has experience of doing this workflow in, in the real world.

**[15:27](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=927s)** Okay.

**[15:27](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=927s)** Does that make sense? Yeah, another question. Can you elaborate a little bit more on the tooling for the domain experts? Like, is this bespoke tooling or using, like, off-the-shelf?

**[15:35](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=935s)** Yeah, this is, this is bespoke tooling, and I think in general, my, my philosophy on this is that if you, if you're really placing a lot of weight on what you're kind of generating, and this feeds into your system in various other different ways in the kind of ways I'm describing, it probably makes most sense to do

**[15:51](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=951s)** this with bespoke tooling that you build yourself because it's, you wanna integrate it into the rest of your platform, and it, it's just generally gonna be, um, you know, easier to do that if you're, if you're kinda, like, doing everything yourself.

**[16:00](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=960s)** Yeah.

**[16:01](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=961s)** And then are, are these use... Like, are your domain experts users, or are you paying them to come in and eval or?

**[16:08](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=968s)** Yeah, great question. Um, I think it ca- it can be both. Um, we... Like, in our experience, typically we start with, we, we will hire some people in-house who will kind of come and do this for us to give us this initial data so that we can do that iteration.

**[16:20](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=980s)** I think there's definitely a world in which the customer themselves might also want to do validation of your AI, and they might actually do this kind of process themselves, in which case, this then becomes a customer-facing product for them to, to use as well.

**[16:32](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=992s)** Um, yeah. Uh, okay. So- I love the questions, but we're gonna reserve time for Chris to keep going. Yeah. Sounds good. And, and I'm just, um, this is the last couple slides now as well.

**[16:43](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1003s)** So putting everything together, uh, this is the overall flow. And

**[16:49](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1009s)** essentially, what this, what, what this can look like is, you know, you have your production a- application. It's generating these decisions, these AI outputs. You're having your domain experts review that, giving these performance insights.

**[16:59](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1019s)** That's things like the metrics, the failure modes. Uh, you then have your PM, your kind of domain expert PM, who sits in the middle. They then have this rich information on, okay, what should I prioritize based on the failure modes, based on the metrics?

**[17:11](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1031s)** They can then turn to an engineer and say, um, "I want you to fix this failure mode because I really care about it, and I want you to fix it up to this performance threshold."

**[17:18](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1038s)** So they can say, "Right now, you know, in production, we're getting 0% or 10% on this particular dataset. I want you to go away and work on this until you get to 50%."

**[17:26](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1046s)** And then the engineer can go and, um, you know, run different experiments, have different ideas of how they might improve this, changing prompting, changing models, doing fine-tuning, all this kind of thing.

**[17:35](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1055s)** They then have a very tight iteration loop because they have these ready-made failure mode datasets. They can run the eval. They can see the impact of those, um, evals, and then once they've kind of done that loop and they're, they're hitting the percentage that they need, they can then go and give that back to the, the PM

**[17:48](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1068s)** and say, "Hey, here are the changes I made. This is the impact." The PM can then, um, take that information and make some decision about going live. They can take the, those, uh, eval metrics.

**[17:58](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1078s)** They can look at the kind of wider context of what this change might impact elsewhere in the product, um, and then decide whether to go live, uh, with that in production.

**[18:07](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1087s)** So final takeaways just to wrap up. Um, you know, to build a domain-native LLM application, you need to solve the, the last mile problem. This isn't solved by just using more powerful models or more sophisticated pipelines.

**[18:19](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1099s)** Uh, you need what we call an adaptive domain intelligence engine. Domain experts can power this system by reviewing the AI outputs to generate metrics, to generate failure modes, and to generate suggested improvements.

**[18:29](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1109s)** And this is really powerful because it takes production data live from kind of inside your customer's context, and it uses that to give your LLM product the nuanced understanding of the customer workflows and continually iterate towards that and eke out the, the kind of final performance, um, performance level.

**[18:43](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1123s)** And the end result is you have this self-improving, data-driven process that can be managed by a domain expert PM sitting in the middle. Um, so thank you for your attention.

**[18:53](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1133s)** Um, uh, I... If you're interested in kind of vertical AI applications or, like, evals and AI product management more generally, I've written about that, um, at my website, chrislovejoy.me.

**[19:03](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1143s)** Uh, always interested to talk about this, so feel free to drop an email at [REDACTED:email_address]. And we're also hiring as well at the moment, so check out anterior.com/company for open roles.

**[19:11](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1151s)** Thank you. [upbeat music]
