---
title: "What We Learned Deploying AI within Bloomberg’s Engineering Organization – Lei Zhang, Bloomberg"
video_id: "Q81AzlA-VE8"
url: "https://www.youtube.com/watch?v=Q81AzlA-VE8"
upload_date: "2025-12-16"
date_precision: "exact"
duration: "18:21"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2938
---

# What We Learned Deploying AI within Bloomberg’s Engineering Organization – Lei Zhang, Bloomberg

[Watch on YouTube](https://www.youtube.com/watch?v=Q81AzlA-VE8) · uploaded 2025-12-16 · 18:21 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Q81AzlA-VE8-what-we-learned-deploying-ai-within-bloombergs))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=0s)** [upbeat electronic music] I don't have a joke about the dog.

**[00:22](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=22s)** I only have a joke about the, uh, hot dog data, so I would just jump to the topic right away. Um, so my name is Lei. Um, I lead the, uh, Department of Technology Infrastructure in Bloomberg.

**[00:33](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=33s)** So we're basically a group of technologists focused on global infrastructure. Think data centers, connectivities, um, developer productivities, uh, think SRE tooling, and also our reliability solutions.

**[00:48](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=48s)** Think telemetry and incident responses, right? So, um, depends on the audience. Sometimes, uh, you know, you're familiar with what Bloomberg is, sometimes you don't. So I thought it might be a good idea to talk a little bit about, about our company.

**[01:03](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=63s)** Um, so there's no better way to talk about our company by sharing some numbers. I wanna highlight a few numbers. We have more than nine thousand engineers, and most of them are software engineers.

**[01:14](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=74s)** Uh, we handle a lot of market ticks, uh, which in the billions and six hundred billions, I believe. And, um, we also have tons of fo-folks, uh, focused on AI research and engineering.

**[01:27](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=87s)** So we have, uh, more than, uh, really today's five hundred plus em-employees focused on AI products, uh, for, um, sort of our customers. So takeaway here is we are, I guess, you know, building a lot of software and use a lot of data to empower our flagship product, which is called the Bloomberg Terminal, and to really support

**[01:50](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=110s)** our users to make the most important fi- decisions for them to do their job, uh, the best.

**[01:59](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=119s)** Um, in the technical lens, um, a lot of time kind of need to explain that we actually have one of the largest private network, uh, in the whole world.

**[02:09](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=129s)** We also have one of the largest JavaScript code base, um, in the world. Um, we-- Because the domain we're in, uh, so the Bloomberg Terminal is really, you can think of a, um, software that supports thousands of different applications.

**[02:26](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=146s)** Uh, we call them functions, right? Um, email is a function. Uh, news is a group of functions. Um, let's say fixed income, price to yield calculation to spread calculation is another function.

**[02:41](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=161s)** Um, trading workflows is another group of functions. So there's many, many, many different type of functions. As you can imagine, we kind of have to utilize different technologies to really support those, uh, functionalities.

**[02:54](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=174s)** Uh, we also been s- increasingly more than use, but also contribute to open source communities. Um, for this audience, I guess I wanna call out, you know, we've kind of helped creation of the KServe, En-Envoy AI Gateway, and among many, many other things that, that we deploy in-house and support the communities.

**[03:14](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=194s)** Again, in summary, there's a lot of software, there's a lot of data. Uh, we kind of have to, um, figure out how to make the best of AI tooling to support us to do our engineering work.

**[03:26](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=206s)** All right, so get to what is AI for coding. Um, we start about two years ago, maybe a little bit more than that, um, and as I guess the rest of the world, we look at the toolings provided and, you know, I apologize if your, if your logos are not here.

**[03:46](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=226s)** Um, but I-- as you can imagine, it's kind of, like, overwhelming, right? There's so many things, and every day there's news about this is great, this is great. Um, so at the time, we actually didn't know what

**[03:58](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=238s)** all the AI solutions can help us to, uh, boost our productivities as well as stability. But one thing we knew at the time is, um, unless we deploy and try, we wouldn't know what's the best way to benefit from all the awesome work and, and, you know, a lot of folks are contributing to.

**[04:21](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=261s)** So at the time, uh, we quickly formed a team, people start

**[04:26](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=266s)** kind of like release, um, kind... a, a set of capabilities so that people start iterating on, um, utilizing the toolings. And then, of course, you know, we are a data company, so kind of wanna get a sense of how we measure the impact and, um, what we can do from the capability we provide, right?

**[04:46](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=286s)** So we look at the typical developer productivity measurements. We ran a few survey. Uh, it was very obvious that people felt like there's much quicker, uh, proof of concept.

**[04:59](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=299s)** People roll out tests. Um, there's a lot of one-time use scripts being generated. And then the measurements dropped actually pretty quickly when you

**[05:09](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=309s)** go beyond all the greenfield type of thing, right? And then, then we start thinking like, okay, so what are the things that we should really be doing using all these wonderful things so that we can really make a dent, um, in the, in, in the space?

**[05:27](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=327s)** And then at the same time, we also kind of like also be thoughtful of, um, unleash a very powerful tooling, right? Uh, the, the benefits is, it's very fast.

**[05:40](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=340s)** The challenge is also it's very fast, right? Um, for any of you who actually dealt with hundreds of millions of lines code, you probably understand the system complexity is a at least, um, exponential or at least polynomial, I guess, function of your line of code or software assets, right?

**[06:04](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=364s)** So at some point, you kind of want to be very careful, uh, what you do with your software assets.

**[06:10](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=370s)** And what we thought, so maybe we should look at some of the basics. One idea we had is, um, all right, so AI for coding, there's a narrow definition of what coding is, but there's also a broader definition of what software engineering, right?

**[06:24](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=384s)** And then maybe we can also look into some of the work our developers don't really prefer to do. For instance, um, some maintenance work, some of the migration work, some of the, I don't know, maintenance work and stuff like that.

**[06:41](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=401s)** So I want to give some examples of the things that we've been trying and we think there's pretty good return on investment.

**[06:48](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=408s)** So the question we ask ourselves is how do we evolve our code base, right? Uh, the first one is, all right, wouldn't it be cool, uh, the day you get a ticket saying, "Hey, you know what?

**[06:58](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=418s)** This piece of software needs to be patched," and at the same time you have a pull request with the fix, with a patch, and also with the thinking of why the patch happened that way, right?

**[07:09](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=429s)** So it's kind of like we're trying to, uh, broadly deploy something called uplift agents. Um, broadly scan through our code base and figure out what patch would be applicable and be able to apply this patch.

**[07:23](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=443s)** Step back a little bit, we did have a regex-based refactoring tool. Um, it works to some extent, but it's limited. Right now with, um, our LLMs and the other tooling, so we are able to, uh, see very much better results from the, um, uplift agents.

**[07:39](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=459s)** So there are a few challenges in case you also plan to deploy such capabilities. The first one is,

**[07:46](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=466s)** I guess, any AI or ML, it would be really nice if there's some deterministic verification capability. Uh, oftentimes it's not so easy, especially if you don't have test cases, you don't have good linter.

**[07:56](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=476s)** If you don't have good verification, the, the, the patch can sometimes be, uh, uh, difficult to, to, to be applied.

**[08:05](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=485s)** And, uh, one thing we also realized when we deploy AI tooling is the average open pull requests increased and time to merge also increased, uh, because you're spinning a lot of new code and then still we have to review the code and merge the code, right?

**[08:21](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=501s)** So time to merge become a challenge sometimes. And the last one is, um, I think it applies to any gen AI thing is the shift becomes what do we want to achieve rather than how we want to achieve, right?

**[08:33](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=513s)** So, the second example that I, I wanna share is, uh, the other area that people kind of like sometimes im- really impact our productivity in a negative way or impact our stability in a negative way is how we handle incidents.

**[08:49](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=529s)** So we're trying to develop and then deploy, um, incident response agents. Um, now

**[08:58](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=538s)** the importance of this is if you really think about gen AI tools, it's really, really fast and it's also unbiased, right? In my instance, it can go through your code base really quickly.

**[09:11](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=551s)** It can go through your telemetry system very quickly. It can go through your feature flags very quickly. It can go through your, um, I don't know, call traces very quickly and in an unbiased lens.

**[09:22](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=562s)** When we do troubleshooting, sometimes we have this biased view. It's like, "Okay, it must be this." It turns out to be not the case. So there's many, many interesting benefits, um, by, uh, deploying agents from this perspective.

**[09:37](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=577s)** And then the second question is, become interesting is imagine you have organization of ten thousand pe- um, let's say nine thousand people as I described. A lot of people are trying to fix those problems, right?

**[09:49](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=589s)** And you have ten teams who wants to build a pull request review bots. You have twenty teams who wants to build a incident response agents, right? They become very quickly chaotic and sometimes can have duplications.

**[10:05](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=605s)** So before I talk about the paved paths, I'm gonna give the example of the, uh, incident response agent. So basically this is what, you know, a incident response agent will look like.

**[10:17](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=617s)** Um, the key part is we're gonna need to build a lot of MCP servers to connect to the, um, the metrics and logs dashboards you have, connect to the topology you have, whether it's network topology or it's the, um, your service dependency topology, uh, your alarms, your triggers, right, your SLOs.

**[10:37](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=637s)** And then we kind of don't want people just start building MCP servers, uh, without a paved path. So we created a paved path in partnership with our AI organization, and I will talk a little bit what that means.

**[10:52](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=652s)** Before that, um, I do want to explain a little bit some of the platform principles.

**[10:59](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=659s)** Some company allow teams to be, have a lot of freedom as at, at the same time responsibility. In a sense, a business unit can build whatever infrastructure, whatever platform.

**[11:10](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=670s)** Um, some organization have a very, very strong, tight abstraction of the service infrastructure and typically kind of have to use their platforms, right? So Bloomberg is kind of in the middle.

**[11:22](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=682s)** If you look at the golden ones, we kind of believe in provide a golden path, um, with enablement teams. So, so my team is really a enbal- enabling team.

**[11:35](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=695s)** And one of the guiding principle for us is we want to make easy things extremely easy to do. Uh, sorry, the right things extremely easy to do, and we wanna make sure the wrong thing is ridiculous hard to do.

**[11:47](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=707s)** So that's the guiding principle here. Now, move on. So what is the paved path here? So the paved path is, uh, we have a gateway so that teams can easily figure out which model works the best.

**[12:00](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=720s)** They can do quick experiments. They can, um, we can have visibility of what kind of models are being used, and we can also guide through teams which model should, is a better fit for the s- for the problem they want to solve.

**[12:12](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=732s)** Uh, we have a tool discovery, uh, basically MCP directory via hub so that y- let's say team A wants to do something, they will go to the hub, they will, okay, someone's building an MCP server already, maybe I should partner with them to build it together, right?

**[12:26](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=746s)** Uh, tool creation and deployment is via a PaaS. Uh, it's basically a, um, you know, a, a standard platform as a service where you can do your SDLC and, and we provide runtime environment for you as well, taking care of all auth and cyber things as well.

**[12:41](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=761s)** So it really reduce the friction of, for, for teams to, to deploy, um, their MCP, MCP servers.

**[12:48](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=768s)** And then the, this is kind of in- interesting is we want to make demo very easy so that, or actually we say proof of concept very easy so that people can try have idea generation, uh, because we believe in creativity come from some freedom of try different new things.

**[13:05](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=785s)** But we also want to make sure the production requires some quality of the control, um,

**[13:12](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=792s)** because at the end of the day, stability and system reliability is, is at the core of our business. This is sort of the paved path that we deployed, um, and enabled the rest of engineering, really the nine thousand software engineers, to do their job.

**[13:27](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=807s)** Okay. And, um, with all this, and then we start maybe, okay, yes, we've got pa- uh, paved path, we have some good ideas of how to evolve our code base.

**[13:39](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=819s)** How about our people? Right. Um, now this is where I find that

**[13:47](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=827s)** any new things, any adoption of new things provide opportunity to leverage the strengths you have and also identify the, some of the weakness that you may have. So, um, in Bloomberg, we have a well-established training program.

**[14:01](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=841s)** Uh, it's more than twenty years. So there's onboarding training, depends on entry level, it depends on senior level. Um, so we have this whole training program to prepare folks to, uh, before they join a team.

**[14:12](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=852s)** And what we did is we just incorporate AI coding in onboarding training program and also show them how to best utilize them with our principles and our technologies, right?

**[14:23](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=863s)** There's a huge benefits here because, um, if any of you run into the challenge of adoption somehow run into a chasm, right, the rest of org is not, uh, adopt as quick as possible.

**[14:34](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=874s)** Whenever we have folks join a company, they learn how to do things in new way that when they go back to their team, they were like, "Hey, why don't we do that?"

**[14:41](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=881s)** Right? They're gonna challenge the, some of the senior folks as well to say, "Hey, there's a new way to do this type of things, so why don't we do that?"

**[14:47](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=887s)** So we actually find this program extremely effective, uh, to be a change agent for anything we want to push out.

**[14:55](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=895s)** And then bunch of results. There's a lot more famili- familiarity and comfort with the tooling. Um, and also the, the important part is there's a lot more nuanced insights of where it's add value, right?

**[15:08](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=908s)** The second one is, um, oftentimes we run organization to push, uh, new initiatives. So within Bloomberg, we have something called, um, a champ program and a guild program. That's basically across organizational tech communities where people have similar interests and similar passion.

**[15:27](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=927s)** They get together and get stuff done. So, um, we had this for more than ten years now. Uh, we sort of bootstrapped engineer AI productivity community two years back, leveraged the, the community we have already, and then have some few results.

**[15:44](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=944s)** Um, because we have this, pretty much everyone passionate about this and will be in that community, so

**[15:50](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=950s)** organically it deduplicates efforts and there's shared learning, uh, shared learning happening.

**[15:57](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=957s)** And it also helps to boost InnerSource contributions and the visiting engineer idea, right? Oftentimes team A wants to do something, team B, let's say a platform team, have different prioritization, and the way we solve this is via InnerSource or via visiting engineer, which is move someone over the team, work for six months, a year, get

**[16:15](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=975s)** it done, and then we can move on. Um, the last one is interesting. So our data shows individual contributors have a much better, stronger adoption than our leadership team.

**[16:28](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=988s)** Now, if you think about this, a lot of software TLs and managers,

**[16:34](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=994s)** in the age of AI, they kind of don't really have, um, enough experience to truly guide their teams to build software, right? So oftentimes the stuff that they learned before might not be exactly applicable.

**[16:49](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=1009s)** It's still very valuable, but there's some missing piece there to make sure they can continue to guide the team to do the right thing. So we're rolling out leadership workshops to make sure our leaders are equipped with whatever knowledge they need to have to drive the technol- um, innovation.

**[17:05](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=1025s)** So, um, I'm going to close my part and to share with you what, uh, the, the part I'm, I feel most excited about. The part I feel most exci- uh, most excited about is that with a lot of, um, creativity and innovation in the gen AI space, it actually changes the cost function of software engineering,

**[17:29](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=1049s)** meaning the trade-off decision of whether we do something versus we don't do something actually changes because some of the work become a lot cheaper to do and some work become a lot more ex- expensive to do.

**[17:41](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=1061s)** I tend to think it is a great opportunity for engineers and engineering leaders to get back to some of the, uh, basic principles and sort of ask a soul-searching question, "What is a high-quality software engineering and how can we use a tool for that purpose?"

**[18:00](https://www.youtube.com/watch?v=Q81AzlA-VE8&t=1080s)** So that's it. Thank you very much. [audience applauding] [upbeat music]
