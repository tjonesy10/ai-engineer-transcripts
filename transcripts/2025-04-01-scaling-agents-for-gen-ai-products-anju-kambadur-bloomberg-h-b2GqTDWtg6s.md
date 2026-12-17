---
title: "Scaling Agents for Gen AI Products - Anju Kambadur, Bloomberg Head of AI Engineering"
video_id: "b2GqTDWtg6s"
url: "https://www.youtube.com/watch?v=b2GqTDWtg6s"
upload_date: "2025-04-01"
date_precision: "exact"
duration: "19:38"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3493
---

# Scaling Agents for Gen AI Products - Anju Kambadur, Bloomberg Head of AI Engineering

[Watch on YouTube](https://www.youtube.com/watch?v=b2GqTDWtg6s) · uploaded 2025-04-01 · 19:38 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/b2GqTDWtg6s-challenges-scaling-agents-generative-ai-products))

## Transcript

**[00:00](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=0s)** [on-hold music] Thank you so much for inviting me.

**[00:18](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=18s)** Um, as I was trying to think what would be a good topic to present at this talk, the organizers were really nice and so a lot of things that you'll hear today were influenced by what the organizers thought was important, because there are really so many things happening that are exciting to talk about in the agentic landscape.

**[00:35](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=35s)** So let's get started. The first thing was, um, late twenty-twenty-one, I think LLMs really, uh, were starting to capture the imagination. As a company, we've been investing in AI for almost fifteen, sixteen years, so we decided we'll build our own, um, we'll build our own large language model.

**[00:52](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=52s)** Took all of twenty-twenty-two to do that, and twenty-twenty-three we wrote a paper about it. We had learnt a lot about how do you build these models, how do you organize, uh, datasets for these, how does evaluation work, how do you coax performance in certain zones, all of this.

**[01:05](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=65s)** But then ChatGPT happened. I think the open-weight and the open-source community has come up so, uh, beautifully along. So while we continue to do very similar work,

**[01:15](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=75s)** as a strategy, we've pivoted to say, let's build on top of, uh, whatever is available out there. We have many, many different use cases, so I think we, we pretty much pivoted to say we'll build on top.

**[01:26](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=86s)** Uh, if it helps you in any way on how we are doing things, so there you go. Uh, the other was, uh, I think there was a curiosity on how exactly, uh, does a company like Bloomberg organize its AI efforts.

**[01:39](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=99s)** So, um, I report into-- I report to the, uh, global head of engineering, and we are organized somewhat as a special group, if you will. We work a lot with our data counterpart.

**[01:49](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=109s)** Bloomberg has a really strong large data organization that you can appreciate now helps us out a lot. Uh, we work with the product, the CTO in, in cross-functional settings.

**[02:00](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=120s)** About four hundred people, fifty teams, London, New York, uh, Princeton, and Toronto. So that's a little bit about our, our group.

**[02:08](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=128s)** Okay. So, um, we've been, uh, building products using generative AI, um, starting with tools, more agentic for twelve to sixteen months now. I think the effort has been really, really serious.

**[02:22](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=142s)** And so there have been so many things we've had to solve in order to build something today using what's available today. Uh, and then I decided somebody must cover all of these topics, so I'm not gonna talk about these at all, right?

**[02:36](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=156s)** Uh, I think there are some wonderful speakers talking about this.

**[02:41](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=161s)** Uh, I'll try to hang around a bit after this, and I'm really, um, I'm really bullish on what the developments are in any one of those challenges that we need to solve.

**[02:52](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=172s)** I think it gets easier and easier to solve those challenges. So please don't read these as being pessimistic. It's just realistic, right? I need to build and ship things today, and that means these are the things I need to deal with today.

**[03:05](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=185s)** Uh, again, we won't be touching on any of these topics today.

**[03:09](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=189s)** Um, so internally, it was really hard to say what's an agent and what's a tool because everyone kind of had their own vocabulary, and then this really nice paper came out.

**[03:18](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=198s)** So when I'm talking today, when I say a tool, I mean on the left-hand side of that, uh, it's Cognitive Architectures for li- for Language Agents. If you haven't read it, you should, uh, try to read that paper.

**[03:29](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=209s)** And then an agent is really, like, more autonomous, has memory, can evolve. So whenever I say agentic, it's on the right-hand side of the spectrum, and the other one is the left-hand side.

**[03:38](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=218s)** Um, so that's what my vocabulary will be.

**[03:43](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=223s)** Finally, to set the stage for the talk, um, I don't know how many of you know about Bloomberg. I certainly did not know as much as I do today when I joined.

**[03:51](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=231s)** So, um, we are a fintech company, as you can imagine from my nice, uh, jacket or jumper. [laughing]

**[03:59](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=239s)** And our clients are in finance, but finance is a very diverse field. So, uh, um, listed here are ten different archetypes of people who are in finance, and they do very different activities, but they also do a lot of similar activities.

**[04:13](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=253s)** And so, um, what is, like, a short form of thinking what Bloomberg does? We have-- we both generate and accumulate a lot of data. This is unstructured and structured, so news, research, uh, documents, slides.

**[04:27](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=267s)** We, uh, also provide access to websites. There's a lot of reference data, uh, market data coming in. So if you just want to know the scale, every day we get four hundred billion ticks of structured data information, about a billion-plus, um, unstructured messages, millions of well-written documents which include news, and this is just every day, and we

**[04:49](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=289s)** have over forty years of history on it. So when we say we offer information as one of the, uh, things to our clients, this is the scale at which we are working.

**[05:02](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=302s)** Uh, the rest of this talk, I will, uh... As you can imagine, we are building a very broad set of products. So to focus the talk, I'll talk about one particular, uh, archetype, a research analyst.

**[05:16](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=316s)** If you didn't know what a research analyst done, here is a-- uh, does, here is a short course. So, uh, there's a research analyst. They are typically an expert in a particular area.

**[05:26](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=326s)** Think like, you know, I'm a research analyst in AI or semiconductors or technology or electric vehicles. And the kinds of things they need to do on a daily basis are written at the bottom.

**[05:36](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=336s)** So they are doing a lot of work with search and discovery and summarization, a lot of things with unstructured data on the left-hand side. They are doing a lot of work in, uh, in data and analytics, structured data and analytics in the middle part of the segment.

**[05:53](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=353s)** They are reaching out to their colleagues both to disperse and gather information, so there's a lot of communication. And then they're also, uh, some of them are also building models.

**[06:02](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=362s)** Uh, which means they need to normalize data, they need to actually program and generate models as well. So this is a, a research analyst in a, uh, in a nutshell.

**[06:13](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=373s)** Uh, the other bit is because we are in finance, and we've been here for, uh, we've been in finance for like since founding forty years ago, there are some aspects of our products that are non-negotiable, and, uh, those include things like precision, comprehensiveness, speed, throughput, availability, um, some principles like protecting our contributor and client data, making sure

**[06:34](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=394s)** that whatever we build, there is transparency throughout. These are non-negotiables. It doesn't matter whether you're using AI or not. So these should ground you in the kinds of challenges we face when we use what's available today to build agents.

**[06:48](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=408s)** Okay. So what is the first thing we did? Uh, again, twenty twenty-three is when I think we got serious. So the first thing we did was for the research in the, in the zone of helping the research analyst community, um, companies, public companies in particular, they have scheduled quarterly calls that discuss the health of their company.

**[07:08](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=428s)** They talk about their future. It's a conference call. A lot of analysts attend the call. Uh, there's a presentation by the company's executives, and then there's a Q&A segment.

**[07:17](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=437s)** And during earnings season, it happens that on any given day, many, many of these things are happening. So I told you that a research analyst has to stay on top of what's happening every single day.

**[07:29](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=449s)** So transcripts of these calls need to be generated. Again, AI is used. And in twenty twenty-three, we saw an opportunity to say, "Well, we know what for every company which is a-- which is operating in a particular sector, we know what are the kinds of questions are of interest, and maybe we can try to answer them for

**[07:50](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=470s)** the analyst to take a look at, and that way they can be informed on whether they wanted a deeper dive or not," right? Seems like a simple product. And again, I'm talking about work that started in twenty twenty-three.

**[07:59](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=479s)** So where the technology was, we still needed to do a lot to bring it to the market, keeping our principles and features in place. So what does it mean?

**[08:08](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=488s)** Just focus on the right-hand side, if you will. Um, performance out of the box was not great, like precision, accuracy, uh, factuality, things like that. Um, and for those of you who are interested in MLOps, I think there was a lot of work done in order to just build remediation workflows and circuit breakers.

**[08:27](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=507s)** Because remember, these summaries are not somebody just chatting with a transcript. It's actually published, and everyone gets to see the same summary, and anything that is an error has an outsized impact for us.

**[08:38](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=518s)** So we constantly monitor performance, remediate, and then the summaries get more and more accurate. So a lot of, um, I think a lot of monitoring goes in behind it.

**[08:47](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=527s)** A lot of CI/CD goes in behind it as well. Okay. So today, how are the products that we are building, how does the agentic architecture look like? Well, first of all, it's semi-agentic 'cause I don't...

**[09:01](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=541s)** This is an opinion. We don't yet fully have the trust that everything can be autonomous. So there are some pieces that are autonomous, the other pieces that are not autonomous.

**[09:10](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=550s)** Guardrails is a classic example of, for example, Bloomberg doesn't offer financial advice. So if someone starts with, "Hey, should I invest in?" Then, you know, you need to catch it.

**[09:19](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=559s)** We need to be factual. That's again a guardrail. So, like, those are not optional pieces for any agent. Those are coded in as you must, uh, you must do this check.

**[09:29](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=569s)** So just take this, keep this image in mind. It'll come back. Okay. So this is about... This is a talk about scaling. So with that long runway, let's get to scaling.

**[09:39](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=579s)** So I just wanted to cover two aspects of scaling. I'm hoping that both these aspects will be more of a confirmation and not a surprise to any of you.

**[09:48](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=588s)** Um, so let's see. So the first thing is, if you wanna build agents and you want each agent to evolve really quickly, because when you build the first time, unless you're a magician, it's gonna suck a bit, and then it needs to improve and improve and improve, right?

**[10:02](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=602s)** So how do you get there? Well, let's go back to how some really good software is built. When I was a grad student, I used matrix multiplication a lot.

**[10:11](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=611s)** And this is a snapshot of the generalized matrix-matrix product. And if you read the API documentation, it lays out every aspect of the input, every error code. How long it will take is also available in documentation.

**[10:26](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=626s)** It's just, it just works, right? And when you build software on top of such really well-documented, well-written software, your software also tends to be robust. Your products tend to be robust.

**[10:39](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=639s)** Even from twenty years ago when we started using machine learning to build products like, you know, there are tools like APIs that use models or pipelines of models behind them, you as a caller or a person downstream of such APIs, there is a bit of stochasticity, stochasticity, if I can pronounce it correct, uh, involved, right?

**[10:59](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=659s)** You don't quite know what the result will be, and you don't quite know if it'll work for you or not. And this is despite best intentions of establishing, you know, what the input distributions are and what the output distributions are.

**[11:12](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=672s)** There's always a bit of stochasticity. It was still okay to work with them, and I'll tell you why it was okay to work with these. But when you enter using LLMs and agents, which are really compositions of LLMs, the errors multiply a lot.

**[11:27](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=687s)** And that is something that causes a lot of fragile behavior.

**[11:33](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=693s)** And I... And we'll just take a look at it. And, and I, I hope my answer is mildly surprising to you on how to avoid the fragility. Um, in two thousand and nine we built,

**[11:44](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=704s)** uh, a new sentiment product. It was basically to detect if a piece of news for a given company would be beneficial for that company or not.

**[11:55](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=715s)** So the input distribution, we knew which news wires we were monitoring. We knew which language it was in. News wires also have editorial guidelines on how they write things.

**[12:04](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=724s)** So while it's-- while this- While the API that sits in front of the model is not as clean as like matrix-matrix multiply, you still have a very decent handle on, okay, what is coming into my system?

**[12:15](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=735s)** And the outputs are obviously just like, you know, it's minus one to plus one pretty much. So like the output space is also very easy. Training data, we built it from scratch, so we know the training data.

**[12:24](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=744s)** We could have really nice held out in time and space, um, test sets, and then we could establish the risk of deploying this, we could monitor it. So despite all of this guardrail being present, we still ended up having a lot of out-of-band communication on anyone who's downstream of us.

**[12:44](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=764s)** So for example, if you were consuming our stream of output on sentiment, we would give you a heads-up. We would tell you that, "Hey, the model version is changing.

**[12:52](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=772s)** If you have a downstream application using this as a signal, you wanna test it out," things like that. This was the landscape that's changed a lot when you think about building agentic architectures.

**[13:03](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=783s)** Like, you want to make improvements to your agents every single day. You don't want to have a release cycle where there is a, you know, a purely batch regression test-based release cycle because there are so many customers who are downstream of you who are also making independent improvements to your model.

**[13:20](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=800s)** So I'll give you like one small example, right? So, uh, one of the, one of the workflows that we have agents for is, um, for a research analyst is, uh, I told you that structured data is something that they look at.

**[13:31](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=811s)** The question here is US CPI for the last five quarters, Q is just a quarter. There's an agent that deeply understands the query, uh, figures out what domain it should dispatch to, and then uses a tool.

**[13:42](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=822s)** It's... There's an NLP front-end to the tool, but uses a tool to basically fetch the data, right? Um,

**[13:50](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=830s)** turns out that the data is wrong, and which is why you need the guardrails. The data is wrong because of one character that was missed. Uh, it fetched monthly data as opposed to quarterly data.

**[14:02](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=842s)** And if you're actually building a downstream workflow where you're not even exposing the table, a, a good research analyst would catch it. But if you're not even exposing the table, and you're just looking at an answer that says, "Well, it looks like the answer is forty-two," it's really hard to catch these compounding errors, which is why

**[14:19](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=859s)** it is easier to not count on the upstream systems to be accurate, but rather factor in that they will be fragile, and they'll be evolving, and just do your own safety checks.

**[14:32](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=872s)** Even in like-- I'm talking about within my own org, people are independently operating. Every version of the data and analex- analytics API tool that's coming out is better and better.

**[14:41](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=881s)** But being better means being better on average. It doesn't mean it'll be better for you as a downstream consumer. So building in

**[14:50](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=890s)** some of this, um, guardrail, I just think is good sense, and that almost makes you go faster as you factor out individual agents, and each agent can evolve without having these handshake signals of, well, every downstream caller I have, I have to make sure that they understand what's changed, and they sign off that I can actually release

**[15:14](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=914s)** my-- I can promote my, um, new agent to like beta or production. I think we just need to like change that mindset and be more resilient. So that's one.

**[15:25](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=925s)** The second thing is, as much as I used to code one, one, one fine day long, long ago, I'm a manager now, so I thought I'd talk about org structure, and I don't know how many of you will, um, resonate with it.

**[15:37](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=937s)** Bloomberg, like I said, we've been building these things for like fifteen years. And traditional machine learning, um, it has a particular factorization of software, and that software factorization is then reflected in the org structure.

**[15:50](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=950s)** If you are lucky, you have the reverse Conway, uh, law of design. But you've-- but you really need to rethink that as you start using different tech stacks and start building different kinds of products.

**[16:04](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=964s)** Um, what do I, what do I mean?

**[16:07](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=967s)** How many agents do you wanna build? And what should each agent do? And should agents have overlapping functionality or not? These are some basic questions, and typically, it's very tempting to just say, "Let's just keep our current software stack and see if we can build on top of that," or, "Let's keep our current org structure and build

**[16:25](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=985s)** on top of that." And so what I've learned is

**[16:32](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=992s)** on the columns here, you can see, you know, the first two columns are vertically aligned teams, the next two columns are horizontally aligned teams, and there are some properties in the rows.

**[16:42](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=1002s)** And what we've learned, and we've actually done some reorgs, what we've learned are, in the beginning, you don't really know much on what the product design is gonna be, and you wanna iterate fast.

**[16:52](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=1012s)** It's just easier to like collapse the org, collapse the software stack, and just say, "Here's a team. Go build what needs to be built and figure things out." And that's where you want like, you know, really fast iteration.

**[17:03](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=1023s)** You want sharing of code, data, models, things like that.

**[17:08](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=1028s)** The more you have understood this for a single product or a single agent, the more you understand what its use is and what it's good at and what it's not, and you actually build many, many of these agents, and that's when you start thinking, "Okay, I can go back to the foundations of building good software and good

**[17:26](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=1046s)** orgs, and I wanna have things like optimization on it. So I wanna increase the performance, reduce the cost, make it more testable, make it more transparent." And that's where you move into the bottom right corner of the segment, where you do have some horizontal.

**[17:40](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=1060s)** So in our case, like guardrails are horizontal. We don't want every team, e-every one of those fifty teams, like trying to figure out what does it mean for me to not accept user inputs that are thinly veiled financial advice inputs, right?

**[17:58](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=1078s)** Like it's something that you wanna do horizontally, but you don't-- also don't wanna... You want to figure out for yourself what is the right time, uh, for you and your organization to start creating horizontals to also start breaking out some of these monolithic agents which are reflected again in your org structure and start creating smaller and smaller

**[18:16](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=1096s)** pieces. So all that said and done, like, you know, just again, for the, uh, running example of a research agent, this is how it looks like today. So, you know, I think taking in the user, user world and, and session context and deeply understanding what is the question and then figuring out what kinds of information are needed

**[18:36](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=1116s)** to answer that question, uh, it's factorized as its own agent, uh, reflected in the org structure. Same-- Similarly, for answer generation, we have a lot of, uh, rigor around what constitutes a well-formed answer.

**[18:48](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=1128s)** Again, that's factored out. I call it semi-agentic, like I alluded to before, because we do have guardrails that are non-optional. There is no autonomy there. You have to call it at multiple points.

**[18:58](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=1138s)** Um, and then, yeah, like we build on top of like years of traditional, uh, and more and more modern forms of data munging. Like, you know, your sparse indices have become dense and hybrid indices now.

**[19:13](https://www.youtube.com/watch?v=b2GqTDWtg6s&t=1153s)** So yeah, that's a little bit, and I think I'm right at time. So have a nice day. Thank you. [clapping] [upbeat music]
