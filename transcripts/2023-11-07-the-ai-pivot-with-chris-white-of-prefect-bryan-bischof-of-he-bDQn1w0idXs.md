---
title: "The AI Pivot: With Chris White of Prefect & Bryan Bischof of Hex"
video_id: "bDQn1w0idXs"
url: "https://www.youtube.com/watch?v=bDQn1w0idXs"
upload_date: "2023-11-07"
date_precision: "exact"
duration: "35:16"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 6829
---

# The AI Pivot: With Chris White of Prefect & Bryan Bischof of Hex

[Watch on YouTube](https://www.youtube.com/watch?v=bDQn1w0idXs) · uploaded 2023-11-07 · 35:16 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/bDQn1w0idXs-ai-pivot-chris-white-prefect-bryan-bischof))

## Transcript

**[00:00](https://www.youtube.com/watch?v=bDQn1w0idXs&t=0s)** [upbeat music] Really excited to be moderating this panel between two of my favorite people working in AI.

**[00:21](https://www.youtube.com/watch?v=bDQn1w0idXs&t=21s)** Um, I'm Brittany. I'm a principal at CRV, which is an early-stage venture capital firm investing primarily in Seed and Series A startups. Chris, why don't you give us a little bit about yourself?

**[00:31](https://www.youtube.com/watch?v=bDQn1w0idXs&t=31s)** My name's Chris. I'm currently the CTO at Prefect. We're a workflow orchestration company. We build a workflow orchestration dev tool and sell an orchestration-- remote orchestration as a service.

**[00:42](https://www.youtube.com/watch?v=bDQn1w0idXs&t=42s)** Uh, little background. So I started kind of my journey into startup land and eventually AI and data. Um, got a PhD in math focused on non-convex optimization, which I'm sure a lot of people here are into.

**[00:55](https://www.youtube.com/watch?v=bDQn1w0idXs&t=55s)** Um, and then eventually, you know, data science and then into the kind of dev tool space, which is where I'm at now.

**[01:02](https://www.youtube.com/watch?v=bDQn1w0idXs&t=62s)** Awesome. And Bryan, fill us in on your side.

**[01:04](https://www.youtube.com/watch?v=bDQn1w0idXs&t=64s)** I'm Bryan. Uh, I lead AI at Hex. Hex is a data science notebook platform. Um, sort of like the best place to do data science workflows. Um, I was gonna say I started my journey by getting a math PhD, but he kinda already took that one.

**[01:18](https://www.youtube.com/watch?v=bDQn1w0idXs&t=78s)** Um, that's kinda awkward. Um, yeah. I've been doing data science and machine learning for about a decade. And, uh, yeah, currently find myself doing AI, as they call it these days.

**[01:28](https://www.youtube.com/watch?v=bDQn1w0idXs&t=88s)** Awesome. So both of you are at relatively early-stage startups. And as we all know, early-stage startups have a number of competing priorities, everything from hiring to fundraising to building products.

**[01:41](https://www.youtube.com/watch?v=bDQn1w0idXs&t=101s)** And one might say it would be a lot to kind of take a moment and just say, "What is this AI thing? What the fuck do we do with this?" [chuckles]

**[01:50](https://www.youtube.com/watch?v=bDQn1w0idXs&t=110s)** And so I'm wondering, how did you decide that AI was something that you really needed to invest in when you already had, you know, a established business, growing well, lots of users, lots of customers, presumably placing a lot of demands on your time?

**[02:03](https://www.youtube.com/watch?v=bDQn1w0idXs&t=123s)** So Chris, I would love to hear from you on how you guys thought about that choice.

**[02:07](https://www.youtube.com/watch?v=bDQn1w0idXs&t=127s)** Yeah. So there are a couple of different dimensions to it for us. So we are, you know, a workflow orchestration company, and our, our main user persona are data engineers and data scientists, but there's nothing inherent about our tool that requires you to have that type of use case.

**[02:21](https://www.youtube.com/watch?v=bDQn1w0idXs&t=141s)** And so, uh, one thing, one dimension for us is, right, we assumed that a big component of AI use cases were gonna be data-driven, right? Like semantic search or, uh, like retrieval, summarization, these sorts of things.

**[02:34](https://www.youtube.com/watch?v=bDQn1w0idXs&t=154s)** So just we wanted to make sure that, you know, we had a seat at the table to understand how people were productionizing these things, and like were there any new ETL considerations when you're, you know, moving data between maybe vector databases or something.

**[02:46](https://www.youtube.com/watch?v=bDQn1w0idXs&t=166s)** So that was one thing. Uh, another one that, uh, I think is interesting is when, when I look at AI going into production, I see basically a remote API that is expensive, brittle, and non-deterministic, and that's just the data API to me.

**[03:01](https://www.youtube.com/watch?v=bDQn1w0idXs&t=181s)** And so, right, if we can orchestrate these workflows that are building applications for data engineers, presumably a lot of that's gonna translate over. And so-- And I mean, last, like, you know, I'm sure the reason most people are here now is it's, you know, it's fun, and so we just wanted to learn in the open.

**[03:16](https://www.youtube.com/watch?v=bDQn1w0idXs&t=196s)** So we did end up just kind of creating a new repo f- uh, called Marvin, that I think Jason mentioned in his last talk, um, just to kinda keep up, you know, be incentivized to keep up.

**[03:28](https://www.youtube.com/watch?v=bDQn1w0idXs&t=208s)** And Bryan, you were literally brought on board to Hex to focus on this stuff. Would love to hear more about how that decision was made and how you've spent your time on it.

**[03:37](https://www.youtube.com/watch?v=bDQn1w0idXs&t=217s)** Yeah. I think a couple things. One is that data science is this unique interface between sort of like, like business acumen, creativity, and like pretty, like, difficult sometimes programming.

**[03:50](https://www.youtube.com/watch?v=bDQn1w0idXs&t=230s)** And it turns out that, like, the opportunity to unlock more creativity and more business acumen as part of that workflow is a really unique opportunity. I think a lot of data people, um, the favorite part of their job is not remembering matplotlib syntax.

**[04:05](https://www.youtube.com/watch?v=bDQn1w0idXs&t=245s)** And so the opportunity to sort of like take away that tedium is a really exciting place to be. Also, realistically, um, any data platform that isn't integrating AI is almost certainly going to be dooming themselves to the now and sort of it'll be table stakes pretty soon.

**[04:21](https://www.youtube.com/watch?v=bDQn1w0idXs&t=261s)** And so I think missing that opportunity would be pretty criminal.

**[04:25](https://www.youtube.com/watch?v=bDQn1w0idXs&t=265s)** Yeah. I totally agree with that. So you decided that you were gonna go ahead and do this. You were gonna go all in on AI. What criteria did you evaluate when you were determining how you were gonna build out these features or products?

**[04:39](https://www.youtube.com/watch?v=bDQn1w0idXs&t=279s)** Did you optimize for how quickly you could get to market, how hard it would be to build, ability to work within your existing resources? What criteria did you consider when you were saying, "Okay, this is how we're actually gonna take hold of this thing"?

**[04:53](https://www.youtube.com/watch?v=bDQn1w0idXs&t=293s)** So for us, I guess there's two different angles. There's the kind of just pure open source Marvin project. Not-- You know, it is a product, but not one that we sell, just one that we maintain.

**[05:02](https://www.youtube.com/watch?v=bDQn1w0idXs&t=302s)** Um, and then we do have some AI features built into our actual core product. And I think, uh, they have slightly different success criteria. So for Marvin, it's mainly just, um,

**[05:13](https://www.youtube.com/watch?v=bDQn1w0idXs&t=313s)** getting, uh, to see how people are experimenting with LLMs and just talking to users directly, right? It just kind of gives us that avenue and that audience, and so that's just been really useful and insightful for us.

**[05:24](https://www.youtube.com/watch?v=bDQn1w0idXs&t=324s)** So we just get on the phone. I mean, our head of AI gets-- you know, talks to users at least, you know, a couple times a day. Um, and then for our core product...

**[05:33](https://www.youtube.com/watch?v=bDQn1w0idXs&t=333s)** So one way that I, I love to think about dev tools and think about what we build is, uh, failure modes. So like I like to think of choosing tools for what happens when they fail.

**[05:43](https://www.youtube.com/watch?v=bDQn1w0idXs&t=343s)** Can I quickly recover from that failure and understand it? And so a lot of our features are geared towards that sort of kind of discoverability. And so for AI, it's kind of the same thing.

**[05:54](https://www.youtube.com/watch?v=bDQn1w0idXs&t=354s)** It's like quick error summaries, uh, shown on the dashboard for quick triage, and then measuring success there is, like, relatively straightforward, right? It's like how quickly are users kind of getting to the pages they want, and how quickly are they, uh, debugging their workflows, so.

**[06:09](https://www.youtube.com/watch?v=bDQn1w0idXs&t=369s)** Like very quantifiable.

**[06:11](https://www.youtube.com/watch?v=bDQn1w0idXs&t=371s)** Yeah. Would love to hear from you too.

**[06:13](https://www.youtube.com/watch?v=bDQn1w0idXs&t=373s)** Yeah. My team's charter is relatively simple. It's make Hex-- make using Hex feel magical. And so ultimately, we're constantly thinking about sort of what the user is trying to do in Hex during their data science workflow and making that as low friction as absolutely possible and giving them more enhancement opportunities.

**[06:31](https://www.youtube.com/watch?v=bDQn1w0idXs&t=391s)** So a simple example is I don't know how many times y'all have had a very long SQL query that's made up of a bunch of CTEs, and it's a giant pain in the ass to work with.

**[06:40](https://www.youtube.com/watch?v=bDQn1w0idXs&t=400s)** So we build an explode feature. It takes a single SQL query, breaks it into a bunch of different cells, and they're chained together in our platform. This is like such a trivial thing to build, but it's something that I've wanted for eight years. [laughs]

**[06:52](https://www.youtube.com/watch?v=bDQn1w0idXs&t=412s)** Like I've, I've done this so many times, so annoying. And so thinking like that makes it really easy to make trade-offs in terms of what is important and what we should focus on.

**[07:01](https://www.youtube.com/watch?v=bDQn1w0idXs&t=421s)** And so in terms of like how we think about, um, yeah, like where our positioning is, it's really just how do we make things feel magical and feel smooth and comfortable.

**[07:11](https://www.youtube.com/watch?v=bDQn1w0idXs&t=431s)** And how did you reallocate resources beyond, you know, they obviously hired you. That was a, a great step in the right direction. But what else did you do to actually get up and running in terms of operationalizing some of this stuff?

**[07:23](https://www.youtube.com/watch?v=bDQn1w0idXs&t=443s)** Yeah. I think we, we kept things pretty slim, and we continue to keep things pretty slim. Um, we started with one hacker. Um, he built out a very simple prototype that seemed like it showed promise, and then we started building out the team.

**[07:34](https://www.youtube.com/watch?v=bDQn1w0idXs&t=454s)** We scaled the team to a couple people, and we've always remained as slim as possible while building out new features. Um, these days, I have a roadmap long enough for twenty engineers, and we continue to stay around five, and that's not an accident.

**[07:47](https://www.youtube.com/watch?v=bDQn1w0idXs&t=467s)** Basically, like ruthless prioritization is definitely an advantage.

**[07:52](https://www.youtube.com/watch?v=bDQn1w0idXs&t=472s)** And Chris, you guys wound up hiring a guy as well, right?

**[07:54](https://www.youtube.com/watch?v=bDQn1w0idXs&t=474s)** Yeah. We hired a great guy. His name's Adam. Um, so he definitely owns most of our AI, but also right like anyone at the company that wants to participate.

**[08:03](https://www.youtube.com/watch?v=bDQn1w0idXs&t=483s)** And so there was one engineer that got really into it and is a-- for, you know, all intents and purposes, has like effectively switched to Adam's team and is now doing AI full-time.

**[08:13](https://www.youtube.com/watch?v=bDQn1w0idXs&t=493s)** Yeah. So you guys are, are really dedicating a lot to solving this problem, including the hiring of, of two people, [laughs] one on your side and one on Bryan's. Um, so presumably you're gonna be looking for a return on that investment.

**[08:25](https://www.youtube.com/watch?v=bDQn1w0idXs&t=505s)** So how do you think about what a successful implementation of an AI-based feature or product looks like?

**[08:33](https://www.youtube.com/watch?v=bDQn1w0idXs&t=513s)** For us, I would say that already we've hit that success criterion. So now the question is like further investment or just kinda keep going with the way that we're doing it.

**[08:41](https://www.youtube.com/watch?v=bDQn1w0idXs&t=521s)** But, uh, so big thing was time to value in the core product. That we can just easily see has definitely happened with just the few sprinkles of AI that we put in.

**[08:51](https://www.youtube.com/watch?v=bDQn1w0idXs&t=531s)** So we'll just kind of keep pushing on that. Um, and then kind of like I said in the beginning, just getting involved in those conversation-- those really early conversations about companies looking to put AI in production, and we've been having those on the regular now.

**[09:06](https://www.youtube.com/watch?v=bDQn1w0idXs&t=546s)** So I would say like already feels like it was well worth the investment.

**[09:11](https://www.youtube.com/watch?v=bDQn1w0idXs&t=551s)** What about you guys? You obviously just had a, a big launch the other day too. Curious how you thought about success for that.

**[09:16](https://www.youtube.com/watch?v=bDQn1w0idXs&t=556s)** Yeah. Once again, it's sort of like how, how frequently do our users reach for this tool? Um, ultimately, Magic is a tool that we've given to our users to try to make them more efficient and have a better experience using Hex.

**[09:28](https://www.youtube.com/watch?v=bDQn1w0idXs&t=568s)** And so if they're constantly interacting with Magic, if they're using it in every cell and every project, then that's a good sign that we're succeeding. And so to make that possible, we really have to make sure that Magic has something to help with all parts of our platform.

**[09:42](https://www.youtube.com/watch?v=bDQn1w0idXs&t=582s)** We have a pretty complicated pro-- platform that can do a lot, and so finding applications of AI in every single aspect of that platform has been one of our sort of like, you know, north stars, and very intentionally so, to make sure that we're, you know, making our platform feel smooth at all times.

**[10:01](https://www.youtube.com/watch?v=bDQn1w0idXs&t=601s)** Awesome. Well, let's, let's move on to the next section, which we're gonna talk about what-- how you guys actually built some of these features and products. Since we're all here at the AI Engineer Summit, I assume we all have an interest in actually getting stuff done and putting it into prod.

**[10:16](https://www.youtube.com/watch?v=bDQn1w0idXs&t=616s)** So when you were making some of these initial determinations, Bryan, how did you guys determine what to build versus buy?

**[10:22](https://www.youtube.com/watch?v=bDQn1w0idXs&t=622s)** Yeah. So from day one, I think the quest-- one of the first questions I asked when I joined is what they were doing for evaluation. And you might say like, "Okay, yeah, we've heard a lot about evaluation today," but I would like to remind everyone here that that was February.

**[10:35](https://www.youtube.com/watch?v=bDQn1w0idXs&t=635s)** Um, and the reason that I was asking that question already in February is 'cause I've been working in machine learning for a long time, where evaluation sort of like gives you the opportunity to do a good job.

**[10:46](https://www.youtube.com/watch?v=bDQn1w0idXs&t=646s)** And if you've done a poor job of objective framing and done a poor job of evaluation, you don't have much hope. And so I think the first thing that we really looked into is evals.

**[10:55](https://www.youtube.com/watch?v=bDQn1w0idXs&t=655s)** And back then, there was not twenty-five companies starting evals. Um, there are now more than twenty-five. But ultimately, we made the call to build, um, and I'm very confident that that was the right call for a few reasons.

**[11:08](https://www.youtube.com/watch?v=bDQn1w0idXs&t=668s)** One, eval should be as closest to production as possible, is literally like using prod when possible. And so to do that, you have to have very deep hooks into your platform when you're moving at the speed that we try to move.

**[11:21](https://www.youtube.com/watch?v=bDQn1w0idXs&t=681s)** That's hard for a SaaS company to do. On the flip side, we chose to not build our own vector database. I've been, you know, doing semantic search with vectors for six, seven years now, and I've used [laughs] o-open source tools like FAISS and Pinecone back when it was more primitive.

**[11:40](https://www.youtube.com/watch?v=bDQn1w0idXs&t=700s)** Unfortunately, a lot of those tools are very complicated. And so having set up vector databases before, I didn't wanna go down that journey. So we ended up working with LanceDB and sort of built a very custom, uh, implementation of vector retrieval that really fits our use case.

**[11:57](https://www.youtube.com/watch?v=bDQn1w0idXs&t=717s)** That was highly nuanced and highly complicated, but it's what we needed to make our RAG pipeline really effective. So we spent a lot of effort on that. Um, so ultimately just sort of where is the complexity worth the, the squeeze?

**[12:13](https://www.youtube.com/watch?v=bDQn1w0idXs&t=733s)** And Chris, what about you guys? How did you do that?

**[12:16](https://www.youtube.com/watch?v=bDQn1w0idXs&t=736s)** So I have a couple of different kind of things that we decided on here, and some of which are still in, in the works. Um, vector databases, million percent agree with that.

**[12:26](https://www.youtube.com/watch?v=bDQn1w0idXs&t=746s)** Like, we would never build our own. Um, we haven't had as much need of one, I think, as Hex, but we've done a lot with both Chroma and with Lance, but neither in production yet.

**[12:37](https://www.youtube.com/watch?v=bDQn1w0idXs&t=757s)** Um, so none of those use cases are, are in prod. And so the way that I've... Y- the exposure that I've seen about people actually integrating AI into, you know, their workflows and things is there's a lot of experimentation that happens, and then you kind of wanna get out of that experimental framework maybe by just looking at

**[12:56](https://www.youtube.com/watch?v=bDQn1w0idXs&t=776s)** all of the prompts that you were using, and then just using those directly yourself with no framework in the middle. Um, and then once you're kind of in that mode, like I was saying before, like you're just...

**[13:06](https://www.youtube.com/watch?v=bDQn1w0idXs&t=786s)** At the end of the day, you're interacting with, with an API, and there's lots of tooling for that. And so I kind of see a lot of... The decisions at least that we had to confront on build versus buy is like, it's another just kind of tool in our stack.

**[13:20](https://www.youtube.com/watch?v=bDQn1w0idXs&t=800s)** Do we already have the sufficient dev tooling to support it, make sure it's observable, monitorable, and all this? And, and we did, so we didn't do any buying. It was all, all build.

**[13:30](https://www.youtube.com/watch?v=bDQn1w0idXs&t=810s)** Yeah. And as, and as you mentioned, I think, you know, you talked about many, many eval startups. I think we're all familiar with the, the broad landscape of vector databases as well.

**[13:40](https://www.youtube.com/watch?v=bDQn1w0idXs&t=820s)** Um, are there any pieces of your infrastructure stack that you wish people were building or you wish people were kind of tackling in a different way than, than what you've seen out there so far?

**[13:51](https://www.youtube.com/watch?v=bDQn1w0idXs&t=831s)** Either one of you.

**[13:54](https://www.youtube.com/watch?v=bDQn1w0idXs&t=834s)** Yeah. I mean, [chuckles] I think it would've been a hard sell to, to sell me on an eval platform. I think there was some opportunity to sell me on, like, an observability platform for LLMs.

**[14:07](https://www.youtube.com/watch?v=bDQn1w0idXs&t=847s)** Um, I've looked at a f- quite a few, and I will admit to being an alumni of Weights & Biases, so I have some bias. Um, but that being said, I think there is still a golden opportunity for a really fantastic, like, experimentation plus observability platform.

**[14:25](https://www.youtube.com/watch?v=bDQn1w0idXs&t=865s)** One thing that I'm watching quite carefully is Rivet by Ironclad. It's an open source library, and I think the way that they have approached the experimentation and iteration is really fantastic, and I'm really excited about that.

**[14:39](https://www.youtube.com/watch?v=bDQn1w0idXs&t=879s)** If I see something like that get laced really well into observability, that's something that I'd be excited about.

**[14:45](https://www.youtube.com/watch?v=bDQn1w0idXs&t=885s)** Anything to add on your side?

**[14:47](https://www.youtube.com/watch?v=bDQn1w0idXs&t=887s)** I think, like, small addition to what Bryan said, which is just more focus on kind of the machine to machine layer of the tooling. And so I think a lot, you know, right at the end of the day, the input is always kind of this natural language string, and that makes a lot of sense.

**[15:05](https://www.youtube.com/watch?v=bDQn1w0idXs&t=905s)** But the output, making it more of a guaranteed typed output, like with function calling and, and other things, I think is one step in the journey of making, of integrating AI actually into backend processes and machine to machine processes.

**[15:22](https://www.youtube.com/watch?v=bDQn1w0idXs&t=922s)** And so any focus in that area is where, you know, my interest gets piqued for sure.

**[15:28](https://www.youtube.com/watch?v=bDQn1w0idXs&t=928s)** Yeah. Totally. Okay. So you have, you have all your people, and you have all your tools, and then you're obviously completely good to go and fully in production. JK, we all know it doesn't work that way.

**[15:39](https://www.youtube.com/watch?v=bDQn1w0idXs&t=939s)** What challenges-

**[15:40](https://www.youtube.com/watch?v=bDQn1w0idXs&t=940s)** It's never working, right. [laughs]

**[15:42](https://www.youtube.com/watch?v=bDQn1w0idXs&t=942s)** What challenges did you run into along the way? Maybe ones that you, that you didn't expect or that were larger obstacles than you would've thought.

**[15:47](https://www.youtube.com/watch?v=bDQn1w0idXs&t=947s)** So I don't... Integrating AI into our core product, I would say from a tooling and developer perspective and, you know, productionizing perspective, none. Culturally, though, I would say we definitely hit, you know, some challenges, which is that when we first were like, "All right, let's start to incorporate some AI and, and do some ideation here," right?

**[16:10](https://www.youtube.com/watch?v=bDQn1w0idXs&t=970s)** A lot of engineers just started to throw everything at it. Like, "We should... It should do everything. It can monitor itself for, like, all of this stuff." And it was like, "All right, all right.

**[16:21](https://www.youtube.com/watch?v=bDQn1w0idXs&t=981s)** Everyone needs to kinda, like, backtrack." And so just that internal conversation of, like, you know, getting buy-in on, like, very specific focus areas, which, you know, at the end of the day, where, where we are focused is that just removal of user friction, whether it's through design or just through, like, quicker surfacing of information that AI just,

**[16:40](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1000s)** like, lets you do in a more guaranteed way. But yeah, uh, restraining the enthusiasm was the biggest challenge-

**[16:47](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1007s)** Yeah

**[16:47](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1007s)** ... for sure, and it still exists to this day. [laughs]

**[16:50](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1010s)** Everyone wants to be-

**[16:51](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1011s)** It's a good challenge

**[16:51](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1011s)** ... an AI engineer, right?

**[16:52](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1012s)** Yeah, exactly.

**[16:53](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1013s)** Yeah. What about you guys? Did you have similar or different issues?

**[16:56](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1016s)** That's interesting. It's a, like, similar flavor. Um, it's a little different instantiation, which is to say that, like, you know, I've never met an engineer that's good at estimating how long things take.

**[17:06](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1026s)** Um, and I would say that, like, that is somehow exacerbated with AI features because then you, your first few experiments show such great promise so quickly, but then the long tail feels even longer than most engineering corner case triage.

**[17:23](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1043s)** Just such a long journey between, "We got this to work for a few cases, and we think we can make it work," to, "It's bulletproof," is even more of a, a challenging journey.

**[17:34](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1054s)** And I-- Yeah, this, this, like, over-enthusiasm, I think, y- yeah, slightly different, uh, instantiation, but similar flavor.

**[17:41](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1061s)** Whenever you're on that journey, how, um, how are you testing and tracking along the way, if at all, which is totally, yeah-

**[17:48](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1068s)** Yeah, I mean-

**[17:49](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1069s)** ... maybe just making that feel

**[17:50](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1070s)** ... I, to be a broken record, a lot of, like, robust evals. [laughs] Like, trying really hard to codify things into evaluations, trying really hard to codify, like, if someone comes to us and says, "Wouldn't it be great if Magic could do X?"

**[18:04](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1084s)** We, we sort of pursue that conversation a little bit further and say, like, "Okay, what would you expect Magic to do with, with this prompt? What would you expect Magic to do in this case?"

**[18:13](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1093s)** And kind of get them to kind of, like, vet that out, and then sort of, um, using this, like, barometer of could a new data scientist at your company with very little context do that?

**[18:25](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1105s)** And sort of that, like, you know, cutting edge around what's feasible and what's possible.

**[18:31](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1111s)** Yeah, that's r- that makes a lot of sense. And, you know, one of the reasons I was excited to have the two of you up here together is because, you know, while Prefect has some elements of AI in the core product, as you mentioned, probably you're best known for the Marvin, uh, project that you guys have put

**[18:45](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1125s)** out there, which is kind of a, a standalone, uh, project. Which is a really interesting phenomenon that I'll say that I've kind of observed in this current wave of AI, which is, you know, companies that maybe weren't doing AI previously launching entirely separate brands, um, essentially alongside the core product.

**[19:02](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1142s)** So would love to understand more of what were your user experience considerations when you were building out, you know, Marvin as a separate product versus Prefect? What freedom did that allow you?

**[19:13](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1153s)** What restrictions did you still have?

**[19:15](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1155s)** Yeah, that's a good question. So a few different angles there. I think one kind of philosophical angle, um, is, you know, we try to do things that maximize our ability to learn without having to go full commitment.

**[19:32](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1172s)** And so I think starting a new open source repo, like, right, we definitely have some, uh, ties to it now. We have to maintain it. But past that, it's not all that high of a cost.

**[19:41](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1181s)** But, like, if it... You know, it's all upside, basically. If no one notices it, no big deal. We learned a little bit more about how to, you know, write APIs that, you know, interface with all of the different LLMs, for example, or something like that.

**[19:54](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1194s)** Um, or if it does take off, which, you know, it basically did for us, um, we got to meet all these new people who are working on interesting things like AI and data adjacent.

**[20:05](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1205s)** Um, but for, uh, the core product, this was maybe more, I guess, kind of interesting and, and Bryan, I'd be curious to hear about how much you had to, like, really focus some of your prompts to the use case that you cared about.

**[20:20](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1220s)** So Prefect is a general purpose orchestrator. And so the reason I, I say that again is our use case scope is, like, technically infinite. And so helping people write code to do completely arbitrary things is definitely not a value add we're gonna have over the engineers at OpenAI or at GitHub or something else.

**[20:40](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1240s)** So we knew that we couldn't invest in, like, that way of integrating AI. Um, and so then the next question was, like, okay, so then what are just the marginal adds?

**[20:51](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1251s)** And that's kind of where we landed, you know, where we are today. Um, but there was-- We did put energy initially, like, can we put this directly in, like, the SDK or something like that?

**[21:01](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1261s)** And just very quickly realized that it was just too large of scope, and at that point you might as well just have the user do it themselves. And, like, there's-

**[21:08](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1268s)** Yeah

**[21:09](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1269s)** ... we're not adding anything to that workflow.

**[21:10](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1270s)** Yeah. Yeah, and on, and on the flip side, you know, Magic has been kind of a part of Hex, uh, basically it seems like since inception from the outside.

**[21:19](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1279s)** Obviously, we've all seen, again, a number of text to SQL players out there. We can make arguments about [chuckles] whether or not those should exist as standalone companies. But I'm curious, you know, how you guys had to think about UX considerations when you were building out Magic in the context of the existing Hex product.

**[21:35](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1295s)** Ultimately, I've been really fortunate to kind of, like, work with a great design team who sort of... They're just excellent. But the question about, like, how does Magic feel?

**[21:46](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1306s)** Magic is not its own product. I think that's one thing that's been important from early on. Magic is not a product. Magic is an augmentation of our product. So it is a collection of features that makes the product easier and more comfortable to use.

**[22:01](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1321s)** That is an easy sort of thing to keep in mind when deciding how to design, because it allows us to say, "Okay, like, we don't want this to distract from the core product experience."

**[22:12](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1332s)** I can tell a story. We had one sprint where we de- we designed something called Crystal Ball, and Crystal Ball was a really sick product. Um, it did exactly what we wanted to do, and it felt wonderful.

**[22:25](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1345s)** However, ultimately, it drew the user away from the core Hex experience. And very quickly, our CEO rightly was like, "I feel like this is kind of splitting Magic out into its own little ecosystem."

**[22:39](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1359s)** And that made it kind of clear that that might be the wrong direction to go. So even though Crystal Ball did feel really good and had a really incredible capability behind it, and frankly, the design on Crystal Ball was beautiful, the problem with that was it pulled us away from what we were really trying to do, which

**[22:56](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1376s)** was make Hex better for all of our users. Every Hex, like, consumer should be able to benefit from Magic features, and that was starting to split that. And so we literally killed Crystal Ball, uh, despite it being a really cool experience, uh, for that reason.

**[23:12](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1392s)** So genuinely, we've really stuck to the, like, it's one platform and Magic augments it.

**[23:18](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1398s)** Yeah. That makes a lot of sense. And obviously, you know, Hex already had a relatively sizable user base at the time you guys launched this. So I'm curious, how did you think about the rollout, like, just in terms of what users you gave it to and what timeline, what marketing to do?

**[23:33](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1413s)** All of those types of considerations.

**[23:35](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1415s)** Yeah. Generally, we start with a private beta, and then we, as quickly as possible, expand that to a sort of, like, public beta. Our goal is to find people that are, like, engaged with the product, and they are prepared for some of the limitations of AI tools.

**[23:50](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1430s)** Uh, stochasticity has come up many times, and ultimately, we're expecting the user to work with a stochastic thing. Al- als- also, they're working with something very complex, which is data science workflows.

**[24:02](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1442s)** So we're looking for people that are pretty technical in the early days. Then we wanna keep scaling and scaling to include the rest of the distribution in terms of technical capab- capabilities so that we can make sure that it's really serving all of our users.

**[24:16](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1456s)** And on the flip side, again, you had a little bit maybe more flexibility with the rollout just given, uh, it was a new repo. I'm curious if that was different, similar to what Bryan's talked about.

**[24:26](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1466s)** Well, so yeah. Well, the repo, no. It was... We hacked on it, you know, we had fun with it. We got it to a place where we felt proud of it, and then we clicked Make Public and then tweeted about it, and that was, like, the end of that.

**[24:38](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1478s)** Um, so that was just pure fun. Um, but for integrating AI into our core product, I mean, th- this isn't particularly deep, but it, you know, it's one of those things that I'm sure everyone here is thinking about and will continue to talk about, um, which is for us- A large part of our customer base are, like,

**[24:54](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1494s)** large enterprises in financial services and also healthcare. Um, and so, like, very, very security conscious. And so we definitely had to make sure that this was, like, a very opt-in type of feature.

**[25:06](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1506s)** But like, you know, we still wanna have little, uh, like tooltips, like, "Hey, if you click this... But also if you click this, we will send a couple of bits of data, you know, to a third-party provider."

**[25:16](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1516s)** So.

**[25:16](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1516s)** Yeah.

**[25:17](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1517s)** Yeah.

**[25:17](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1517s)** And post-rollout, just to go to kind of the, the last logical, um, part of the conversation here, how have you guys thought about continuing to kind of measure the outputs?

**[25:27](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1527s)** I mean, Bryan, you're the big evals guy up here, so I'm sure that'll be [laughs] the answer. But, uh, would love to hear more about how you think about that measurement and in terms of both the model itself, but also in terms of, you know, the model in the context of the product, which I think is also something

**[25:42](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1542s)** that people, you know, need to think about.

**[25:44](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1544s)** Yeah. Um, so I recently learned that there's a, a more friendly term than dogfooding, which is drinking your own champagne. And so I'll say I drink a lot of champagne.

**[25:55](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1555s)** Um, I use Magic every day, all through the day. Um, one of the fun things about trying to analyze product performance is that you normally do that via data science.

**[26:08](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1568s)** And so I have this fun thing where I'm using Magic to analyze Magic, and I put a lot of effort into trying to understand where it's succeeding and where it's failing, both through traditional product analytics guided by using the product itself.

**[26:21](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1581s)** And so there's a very Ouroboros feeling, but ultimately good old-fashioned data science.

**[26:27](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1587s)** Love to hear it, and appropriate with where you've come from. [laughs]

**[26:30](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1590s)** Yeah.

**[26:31](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1591s)** What about you guys?

**[26:32](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1592s)** Uh, for us it's, you know, I definitely don't have as much, uh, experience as Bryan on, on that side of it. But for a while, the one thing we were doing when it was pure just, like, prompt input, string output with no typing interface whatsoever, is then using that and then writing tests that again used an LLM

**[26:50](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1610s)** to do comparisons and semantic comparisons and like, right? There's obviously problems with that, but, like, it also kind of works. Um, but so then when we moved in kind of the typing world where, um, like Marvin is for, like type-- guaranteed typed outputs, essentially, it definitely becomes a lot easier to test in that world, which is, you

**[27:08](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1628s)** know, one reason that that's kind of the, the soapbox that I get on when I talk about LLM tooling, like bringing it into the back end is just, like having these typed handshakes because, you know, you can write prompts where you know what the output should be and it should have a certain type, and that's act- that's

**[27:22](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1642s)** a very easy thing to test most of the time.

**[27:24](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1644s)** Yeah. Yeah. Totally. And one of the things I think has been, you know, most fascinating about this wave of software, and Bryan, you alluded to this a little bit earlier with your comments around, you know, being stochastic essentially, is that it's not deterministic, right?

**[27:37](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1657s)** And also, I think that AI-based software doesn't have to be static either. It can be, you know, dynamic in a way that maybe traditional software isn't quite as much, and there's, you know, improvements that come along maybe on the UX side of things.

**[27:50](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1670s)** But also the model, we've heard a lot of people talk about techniques like fine-tuning, techniques like RLHF, RLAIF, all sorts of, you know, approaches to kind of continuing to improve the model itself, uh, in the context of the product over time.

**[28:04](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1684s)** So I'm curious about how you think about measuring that improvement, uh, as you continue to hopefully, you know, collect data and refine your understanding of the end user.

**[28:13](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1693s)** Totally. There was a paper that came out in like June-ish or something that was like kind of splashy. It was from the-- It was from, uh, Matei from Spark, and it was like, oh, like the models are degrading over time even when they say they're not.

**[28:26](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1706s)** And like what I thought was interesting was for like the people that are doing this stuff in prod, we already knew that. Like my evals failed the first day they switched to the new endpoint.

**[28:36](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1716s)** I didn't even switch the endpoint over, and suddenly my evals were failing. So I think there is a certain amount of like when you're building this stuff, these things in a production environment, you're keeping a very close eye on the performance over time, and you're building evals in this very robust way.

**[28:51](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1731s)** And I've said evals enough time for this whole conversation already, but I think the thing that I keep coming back to is

**[28:59](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1739s)** what do you care about in terms of your performance? Boil your cases down to traditional methods of evaluation. We don't need latent distance distributions and KL divergence between those distributions.

**[29:13](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1753s)** We don't need that. Turns out like BLEU scores of similarity aren't very good for LLM outputs. This has been known for three, four years now. So take your task, understand what it means in a very clear, you know, human way, boil it down to binary yes or no's, and run your evals.

**[29:32](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1772s)** And to the people that say like, "My task is too complicated. I can't tell if it's right or wrong. I have to use something more latent," I would challenge you to try harder.

**[29:41](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1781s)** Um, the tasks that I'm evaluating are quite nuanced and quite complicated, and it hasn't always been easy for me to come up with binary evaluations, but you keep hunting and you evi- eventually find things.

**[29:53](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1793s)** You talked about type checking, and you talk about like type handshakes, and that's something that like a lot of people in ML have been preaching the gospel of composability for five years now. [laughs]

**[30:03](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1803s)** You know, these are not new ideas. They're just maybe new to some of the people that are thinking about evals today.

**[30:09](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1809s)** Yeah. Well, so moral of the story is try harder, essentially. That's what I take away- [laughs]

**[30:14](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1814s)** Yeah. Yeah. [laughs]

**[30:14](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1814s)** ... from that. Uh, Chris, did you have anything to add there?

**[30:17](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1817s)** I think the only thing I'd add is I don't, I don't have much take on actually how someone should do it or what they could consider, but I think, you know, you just described a highly non-deterministic, very dynamic w- experimentation workflow and like, those are the sorts of things that just like our core product is meant for.

**[30:35](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1835s)** And so, um, like experimenting with those, like just knowing the structure of them is maybe the best way to say it, is what fascinates me more than the actual like details of what metrics you might be using.

**[30:46](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1846s)** Yeah. Well, you know, I think the other reason I was really excited to do this panel is because we have kind of maybe two sides of the same coin as it relates to being an AI engineer here, right?

**[30:56](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1856s)** One person coming from more of a traditional ML background, one person com- from more of a traditional engineering background, and both of you building these AI-based products. So I wanted to give you a second if you have any last questions to ask of each other.

**[31:09](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1869s)** Yeah. Um, so you work in this, like, data workflow space. And like, I've thought a lot about composability and, like, data workflows, and I've long been a fan of sort of like workflow centric ML.

**[31:19](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1879s)** And so what I, what I'd love to hear is sort of like when you think about building these agent pipelines, which are starting to get more into the, like, DAGs and the sort of like structured chains of response and, uh, request, what is the, like, one thing that, like, every AI engineer building agents should know from your

**[31:41](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1901s)** sphere that, that, that'll make it easier for them to build agents?

**[31:46](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1906s)** So... Oh, that's a really good question. I don't...

**[31:50](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1910s)** I think the main thing is something that I kind of alluded to earlier, which is think about failure modes. I think that is the biggest thing. So like runaway processes, um, capturing potential oddities in outputs or inputs as early as possible with some observability layer.

**[32:06](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1926s)** Um, and so the earlier you can get that wiring in, I think the better. Um, and then caching is like- [laughs] This is the only time I will ever say this.

**[32:17](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1937s)** It's definitely your friend in some of these situations-

**[32:20](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1940s)** Okay

**[32:20](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1940s)** ... uh, but is also the root of all evil. So you gotta kinda, you know, balance that. Um, but yeah, I think just thinking about the observability and debuggability layer, especially with some of the kind of black boxy and, like, people who are pushing it and actually having like immediate eval of the returned code or something like,

**[32:37](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1957s)** um, having that monitoring layer I think is just key.

**[32:41](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1961s)** Yeah. Chris, I know you've asked Bryan a bunch during this panel, but anything else you wanna...

**[32:44](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1964s)** Yeah. I mean, I'm just really curious, you know... I'm sure everybody asked you this, but the hallucination problem. Like, how... You know, o- obviously, us- your users can just confront it directly if it, it looks weird.

**[32:54](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1974s)** They can see that it looks weird or it errors out, but just how do you think about it as the person building that interface for your users?

**[33:00](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1980s)** Yeah. Um, someone recently asked me for like references on hallucination, and I was like, "What are some good references on hallucination?" And I Googled around, and I found that generally the advice that people are giving is to re- is to fix hallucination, r- basically RAG harder, just, like, make a better retrieval augmented pipeline.

**[33:18](https://www.youtube.com/watch?v=bDQn1w0idXs&t=1998s)** And when I said that and I looked at myself, I was like, "Honestly, that's like kinda how we solved it." Like, our reduction in hallucination for Magic, which is not an easy problem, was that we had to think a little bit more carefully about retrieval augmented generation.

**[33:33](https://www.youtube.com/watch?v=bDQn1w0idXs&t=2013s)** And in particular, the retrieval is not something that you'll find in any book, um, even the book that I just published. [laughs] Like, even in there, I don't talk about this particular retrieval mechanism, but it's, it took us some additional thinking, but we got there.

**[33:47](https://www.youtube.com/watch?v=bDQn1w0idXs&t=2027s)** Yeah. So again, moral of the story, try harder always.

**[33:50](https://www.youtube.com/watch?v=bDQn1w0idXs&t=2030s)** Yeah. Just think, and just think carefully. [laughs] [laughs]

**[33:51](https://www.youtube.com/watch?v=bDQn1w0idXs&t=2031s)** Yeah. All right, last thing just to wrap up. What is your hot take of the day for the closing out the AI engineer, uh, summit today?

**[33:59](https://www.youtube.com/watch?v=bDQn1w0idXs&t=2039s)** I'd definitely stop building chat interfaces. Um, I think chat is a product. AI is a tool. And so finding ways to, once again, I know that I've said this before, but, like, improve on the machine-to-machine interfaces so that developers can actually benefit and use AI more directly as opposed to building chat everywhere.

**[34:19](https://www.youtube.com/watch?v=bDQn1w0idXs&t=2059s)** Love that. Um, mine is a little bit mean-spirited, and so I apologize in advance. Um, I think, uh,

**[34:27](https://www.youtube.com/watch?v=bDQn1w0idXs&t=2067s)** a lot of the work that's in front of you as you're building out AI capabilities is going to be incredibly boring, and I think you should be prepared for that.

**[34:36](https://www.youtube.com/watch?v=bDQn1w0idXs&t=2076s)** The capability is really exciting. Well, the possibilities are amazing, and it's always been like this in ML. The journey feels very tedious. It's worth it in the end. It's so fun, but there's a lot of data engineering work in front of you, and I think people haven't yet appreciated how important that is.

**[34:54](https://www.youtube.com/watch?v=bDQn1w0idXs&t=2094s)** Yeah. No, I think it's, it's very real and very fair take as all of us try to start hopefully moving into production with a bunch of this stuff. That's where the rubber meets the road, right?

**[35:03](https://www.youtube.com/watch?v=bDQn1w0idXs&t=2103s)** Well, that's all for us, I think. Thank you so much, uh, the two of you, for coming up here with me. [upbeat music]
