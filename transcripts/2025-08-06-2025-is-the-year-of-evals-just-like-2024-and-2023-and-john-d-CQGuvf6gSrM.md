---
title: "2025 is the Year of Evals! Just like 2024, and 2023, and … — John Dickerson, CEO Mozilla AI"
video_id: "CQGuvf6gSrM"
url: "https://www.youtube.com/watch?v=CQGuvf6gSrM"
upload_date: "2025-08-06"
date_precision: "exact"
duration: "19:14"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3841
---

# 2025 is the Year of Evals! Just like 2024, and 2023, and … — John Dickerson, CEO Mozilla AI

[Watch on YouTube](https://www.youtube.com/watch?v=CQGuvf6gSrM) · uploaded 2025-08-06 · 19:14 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/CQGuvf6gSrM-2025-is-year-evals-just-like-2024))

## Transcript

**[00:00](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=0s)** [on-hold electronic music] Thanks everyone for being here.

**[00:16](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=16s)** Um, I'm gonna give this talk mostly from the, uh, point of view of being a co-founder and chief scientist at Arthur AI where, for six years prior to joining Mozilla.ai as CEO.

**[00:27](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=27s)** Um, I do wanna say Mozilla.ai operates in the open source world, where we're providing open source AI tooling, and we're supporting the open source AI stack. Our end goal is to, uh, enable the open source community to be at the same table as a Sam Altman when talking about AI moving forward.

**[00:41](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=41s)** So if you're interested in that, that's not what this talk is gonna be about, but we can talk about that offline. This talk is gonna be about 2025 finally being the year of the evals.

**[00:50](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=50s)** And as was written, uh, written, as was spoken, uh, by my introduction, I've been in this space for a very long time. Arthur AI, for example, was in, and it still is in observ-observability, evaluation, and security in both traditional ML and AI, and then into the deep learning revolution, and then into the GenAI revolution, and then into

**[01:08](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=68s)** the agentic revolution. And I think we're finally at the point where, uh, all of these companies are going to start seeing hockey stick growth, which is exciting.

**[01:16](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=76s)** So the thesis of this talk, one thing is that, uh, I, I see AI/ML monitoring and evaluation as two sides of the same sword or ruler, right? You can't do monitoring or observability without being able to measure, and measurement is, uh, the core functionality for evaluation.

**[01:32](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=92s)** This was not, uh, top of mind really with the C-suite, uh, until two things happened concurrently. One is AI became a thing that people who aren't a CIO or CTO could understand.

**[01:45](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=105s)** So the CEOs, the CFOs, the CISOs began to understand it basically when ChatGPT came out. And simultaneously, there was a perfectly timed budget freeze across enterprise, at least in the US, that happened due to a fear of an impending recession.

**[02:01](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=121s)** So this is right before ChatGPT launched. This is like October, November, when most enterprises would set a budget for the next year. At that time, there was a freeze except for money that could be opened up for a specific pet project, and that pet project, because CEOs and CFOs then knew about it, uh, was GenAI.

**[02:19](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=139s)** So that happened, and then now we have the final sort of, uh, vertex on this triangle, which is going to force evaluation to be top of mind this year, which is that we have systems that are now acting for, uh, humans, acting for teams, as opposed to just providing inputs into larger systems.

**[02:37](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=157s)** So these three things together are, as you saw with Braintrust, as we're seeing at Arthur, as you're seeing with, like, Arize AI or Galileo, other big players in this space, we're starting to see big takeoff because of this.

**[02:50](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=170s)** Cool. So right now this is what's happening. Year of the agent, we all hear about it. We're hearing about it here at this conference. Agents are starting to make decisions and take actions, complex steps that lead toward an action, either autonomously or semi-autonomously.

**[03:05](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=185s)** Uh, as a question on the last talk, um, um, uh, brought up, you know, bringing humans into the loop is still obviously a very good idea on many systems, but we're getting closer and closer to full automation.

**[03:15](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=195s)** And agentic systems are going into deployment now, okay? And that's in enterprises, that's in SMBs, that's in pet projects, and so on. And what that means is, by that last slide, this is also the year that we need eval.

**[03:29](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=209s)** Flash back, uh, to then, up to like a year ago, where every year we were asking, "Hey, is this the year of ML? Is this the year of eval- of the eval- eval- evaluations?"

**[03:39](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=219s)** And prior to sort of these agentic systems coming out, we would have machine learning models basically spitting out numbers that would then be ingested into a more complex system, and that complexity, uh, would sort of erase, uh, the top-of-mind need to think about what's coming out of the model itself.

**[03:55](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=235s)** Except for for people in this audience, we know that's very important. But when it comes to decision-makers, it would often get wrapped up into this sort of opaque box.

**[04:02](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=242s)** And that meant that the ML part didn't really bubble up beyond, like, the CIO or whatever org the system was going into. Which meant that typically, that year was not the year for eval because the need for evals was not obvious to the entire C-suite.

**[04:17](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=257s)** Cool. So let's take a quick step back in time. Before November 30th of 2022, the ChatGPT launch, uh, ML monitoring was certainly a thing, right? Like, data science teams have long used statistical methods as part of larger systems to understand what's going on, right?

**[04:30](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=270s)** This is, this is core. Um, like I mentioned though, there was a tenuous connection to sort of downstream business KPIs, and at the end of the day, that's what gets your product bought in the enterprise, is being able to make a sell about dollars saved or about dollars earned.

**[04:43](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=283s)** So being able to connect machine learning, the components specifically to a downstream business KPI.

**[04:50](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=290s)** There was a lot of lip service around AI/ML, around the ROI from the C-suite, including the CIO-- CEOs, um, but that was just lip service i-in our experience at least.

**[05:00](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=300s)** Uh, it was still basically selling into the CIO. So basically, it made it hard to sell outside of that. Now, obviously, this is a, a large space. This has been happening since, you know, about 2012, I would say, is when AI/ML monitoring really started up with, like, H2O and Algorithmia and Seldon, sort of the first generation of

**[05:16](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=316s)** these companies coming around. WhyLabs, Aporia, Arize, uh, Arthur, Galileo, Fiddler, Protect AI, and so on and so on and so on. I put the cutoff here at, uh, like mid-2022, sort of like before the GenAI revolution happened.

**[05:31](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=331s)** There have obviously been companies founded after that. You know, we just saw Braintrust talking as well. And then, you know, the big players here as well, right? Snowflake, Databricks, Datadog, SageMaker, Vertex, you know, Microsoft's products, and so on.

**[05:42](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=342s)** So people have been thinking about it, but it was never the thing. Again, rarely top of mind for the CEO, the CFO, and the CISO. It's never the issue.

**[05:52](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=352s)** So when we would talk to people, it's always, "Yes, we understand that we need this, but security's gonna be a bigger issue," or, "Latency's gonna be a bigger issue," or some of these more traditional technology sort of problems are gonna be the issue.

**[06:03](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=363s)** It wasn't the machine learning model itself. So basically, you know, I do a lot of due diligence for venture capitalists as well now as a, a, you know, um, a, a multi-time founder and so on.

**[06:13](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=373s)** And basically every pitch deck in this space from, like, the mid-2010s onward had a slide that said, "This is the year that a CEO is gonna get fired because of an ML-related screw-up."

**[06:23](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=383s)** Uh, and to my knowledge, it just still hasn't happened. There have been some forward-thinking leaders. So I have here a, um, the annual report from Jamie Dimon, uh, head of JPMC.

**[06:33](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=393s)** Uh, this came out in April of 2022, so it covered basically JPMC up through their fiscal year in 2021. Uh, and he's talking about the spend that they have going into AI.

**[06:41](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=401s)** But if you squint and you look at these numbers, they're still, like, comically small. So basically, one of these is in the consumer world, he makes the statement that from 2017 up through the end of 2021, they had put $100 million into AI/ML, right?

**[06:53](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=413s)** That's not a huge amount of money, uh, for JPMC.

**[06:58](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=418s)** So keep sitting back in time, pre-ChatGPT and so on, but let's now flip to the macroeconomic side of things.

**[07:06](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=426s)** So the economy started getting pretty dicey, um, right up until about ChatGPT, um, uh, um, [lips smack] launched, right? So that was the end of November for ChatGPT. A, a lot of enterprise budgets are set in October, November for the following year, and toward mid to the end of 2022, there were very deep fears about an impending recession that

**[07:27](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=447s)** didn't end up happening. But those fears basically made it so that most enterprises either froze or shrunk their IT budgets for 2023, okay? So what that meant is, were it not for particular tailwinds called ChatGPT, we probably wouldn't have seen a lot of new technology being developed in the IT departments at these large enterprises in 2023,

**[07:49](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=469s)** right? So this is sort of a bittersweet, uh, mix. I guess I just talked about a lot of this. Um, this was sort of a bittersweet mix in the sense that it did set us up to put the Eye of Sauron on a particular, specific, small pet project where, uh, a small amount of budget could be applied.

**[08:08](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=488s)** And that small pet project, uh, came from our friends at OpenAI launching ChatGPT right before the holiday breaks. And I'm convinced just from talking to some C-suite folks across the enterprises here in the US, that basically what happened is now CEOs and CFOs and s- you know, less technical on the computer science sense of the word, were

**[08:26](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=506s)** able to interact swiftly and easily with a single UI on the internet and get wowed by AI, right? So I was also wowed by AI. In fact, we were hosting, um, Arthur was hosting with our, um, uh, Series A leaders, Index Ventures, an event at NeurIPS, the major machine learning conference, the night that ChatGPT came out, and

**[08:44](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=524s)** it basically took over a, a bunch of nerds in a room being like, "Wow, this is very, very impressive." And that happened to everybody else, right? Flip back to November 30th, you know, you can make Eminem rap like Taylor Swift.

**[08:53](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=533s)** Oh, hey, isn't this funny? Oh, hey, uh, my mom did this sort of, like, joke about, you know, I wanna have poetry, but in the, uh, uh, uh, written in the, you know, the words of a rapper or whatever.

**[09:02](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=542s)** This started to happen over and over again, and what that meant is that that discretionary budget, uh, which exists, uh, was unlocked specifically for now the CEO's pet projects, which were called GenAI.

**[09:15](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=555s)** So 2023, uh, we still had austerity forced on us because of those frozen budgets,

**[09:21](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=561s)** um, or even reduced budgets. But the thing that was happening here is that now the only money going around that could be allocated was going to specifically GenAI, and so everybody focused on this.

**[09:31](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=571s)** A, it's a cool technology. Everybody focused on this, and the science projects started to sort of float around within the enterprise.

**[09:39](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=579s)** 2024, we started to see GenAI-based applications going into production, right? Chat applications are the obvious one, internal chat applications, internal hiring tools, things like that.

**[09:49](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=589s)** And that's because basically the only budget going into new projects in 2023 was going to GenAI. And now as things go into production, primarily internally in 2024, uh, we have the folks who tend to dress in business suits, uh, asking questions around ROI, governance, risk, compliance, brand optics, and that kind of thing.

**[10:06](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=606s)** So now we're starting to get a little bit closer to people outside of the machine learning, the data science, the computer science world, the CIO's office caring about evaluation, right?

**[10:14](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=614s)** If I need to quantita- quanti- uh, if I need to have a quantitative, uh, estimate of risk, then I need to do evaluation.

**[10:22](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=622s)** 2025, we've seen s- you know, scale-ups, right? Look, look at the revenue numbers for any frontier model provider. Look at the revenue numbers for a lot of us in this room.

**[10:30](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=630s)** Just everything is really going up right now, and that's because of usage, which is great.

**[10:34](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=634s)** That also means, uh, that's a function of the C-suite basically becoming comfortable basically talking about and putting large real budget into AI, right? So 2023's IT budgets, 2024's IT budgets, uh, set for the following year, those weren't frozen, right?

**[10:47](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=647s)** Those are earmarked specifically for AI applications and things along those lines. So we had science projects in 2023 go into production in 2024, and they're now shipping and scaling, uh, in 2025.

**[11:00](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=660s)** And also, like, frankly, the mo- the technology's g- just gotten really amazing, right? Like, all of us in this room are, are technical, but even I'm just amazed every time a new model is dropped.

**[11:09](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=669s)** The community has also really gotten behind this. You know, open source has gotten behind this. Venture capital, big tech is writing huge checks into, uh, into frontier model providers, and so on.

**[11:17](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=677s)** So everything is sort of coming together in 2025. And also, remember that third vertex. We have machine learning systems now moving toward autonomy. Okay, so 2025, we all hear it.

**[11:29](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=689s)** It's the year of the agent. I'm, you know, no longer is a question mark needed here. It's clearly the, the year of the agent.

**[11:35](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=695s)** Now, quick 30-second definition of an agent, uh, as defined, you know, in the late '50s onward. Um, agents need to perceive the environment. They need to learn. They need to abstract and generalize.

**[11:46](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=706s)** And unlike traditional machine learning, they're going to reason and act, right? We have reasoning models out there. We have systems that are acting in virtual environments or cyber physical environments.

**[11:56](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=716s)** And what that means is you have a lot of complexity introduced into the system, and you have a lot of risk introduced into the system. And that's great for those of us in, uh, eval.

**[12:08](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=728s)** So at the end of the day, the thing that really matters, like I mentioned, is connecting when you're selling any product, not just our products in this room, when you're selling any product into an enterprise or an S-SMB, is being able to attach, uh, your product into some sort of downstream business KPI, risk mitigation, revenue gains, uh,

**[12:25](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=745s)** you know, losing less money, whatever. So now evaluations, you need to be able to do this because you're quantifying things, and they're finally a first-class discussion point, which is fantastic.

**[12:36](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=756s)** So we have the CEO, like I mentioned, November thirtieth, twenty, uh, twenty-two and onward, now at least knows what the tech is. And I'm not saying they know, you know, uh, what attention means, uh, right?

**[12:47](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=767s)** But I am saying that they know some of the capabilities around these generative models. They know some of the capabilities around agentic and multi-agent systems, uh, and they're comfortable, um, you know, talking to experts about it, uh, allocating budget for it, uh, and, uh, talking to their board of directors and shareholders about it as well.

**[13:03](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=783s)** Uh, we have the CFO who, because the CEO cares about this stuff, uh, also obviously needs to care about it, but she's gonna care about the impact to the bottom line, right?

**[13:11](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=791s)** That's what a CFO does. They're doing allocation, they're doing budget planning, uh, and they're going to need to basically write some numbers into an Excel spreadsheet, and those numbers have to come from, in part, quantitative evaluation.

**[13:23](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=803s)** Uh, CISOs, uh, now see this as, you know, a huge security risk and opportunity. And for those who haven't sold into enterprises before, CISOs are typically willing to write checks, uh, smaller checks, especially for startups, uh, more quickly and with less overhead than, like, a CIO would.

**[13:38](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=818s)** CIOs tend to have a bigger org, for one, and also tend to have a lot more process. CISOs tend to be a little bit more scrappy and willing to try out tools, and so on.

**[13:45](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=825s)** And so this actually happened before the agentic, uh, revolution. This actually happened when GenAI started coming up, where CISOs were like, "Hey, hallucination detection, prompt injection," things like that.

**[13:54](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=834s)** That's firmly in the security space, which is why you've seen a lot of guardrail products, including Arthur and including the ones that come from our competitors, going into the CISO's office and, and basically being able to sign a lot of deals.

**[14:06](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=846s)** Uh, the CIO, corporate CIO, has been on board the entire time, uh, and they're just trying to keep the ship sailing, so that's great. They're still on board. Uh, they wanna keep their job.

**[14:14](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=854s)** And the CTOs now, uh, they always want standard, right? They need to make these decisions based on numbers. Those numbers are coming in part from, like, OTel standards, standards like that.

**[14:25](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=865s)** And that's great, right? So I've listed a lot of the C-suite here. I haven't talked about chief strategy officers or otherwise, but, like, the CEO, the CFO, the CTO, the CIO, the CI- CISO, they control a lot of budget, and now they are all willing to talk about, and they're all aligned about basically the need to understand

**[14:41](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=881s)** evaluation from AI. Great. So, uh, quick reminder, you know, you should hold me truthful here. All the evaluation companies, observability companies, monitoring companies, security companies, whatever you wanna call them, have shifted into agentic and multi-agent systems monitoring, right?

**[14:58](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=898s)** The point around you should monitor the whole system, you shouldn't just monitor the one model that is being used by one particular agent, that's well taken and well understood in industry and in government, and I think that's, that's great to have that at that top-line discussion point.

**[15:11](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=911s)** But, you know, keep me honest here. Uh, there was an article that came out in mid-April, uh, in The Information, uh, showing some leaked revenue numbers for a variety of startups in the evaluation space, Weights & Biases, Galileo, Braintrust, and so on, but they were lagged by about six months or eight months.

**[15:26](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=926s)** Um, and just from talking to friends in the space, uh, those numbers are no longer representative of what folks in this area are making. And so let's see what The Information leaks in early twenty twenty-six about this, and maybe we'll see something like revenue no longer lags at AI evaluation startups because this is the year for AI

**[15:43](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=943s)** evaluation. Great. So I'll leave it with some time for questions. Um, I did mention Mozilla is not firmly in the evaluation space. We do have a very nice open source, not monetized at all, uh, what we're calling a LiteLLM for multi-agent systems.

**[15:56](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=956s)** So if you're playing around with different multi-agent system frameworks, check out any-agent. We implement a lot of them for you under our unified interface. So for people in this room, that might be a fun project to play around with.

**[16:04](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=964s)** So thank you. I'll, uh, have three, three minutes for questions.

**[16:13](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=973s)** I'll go up to... Sir.

**[16:16](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=976s)** Okay. Thanks. Uh, thanks. Great presentation. I just have a question really about the enterprise value about the-- Most of the evaluations in GenAI require domain expertise. So for example, if you're building a multi-agent system to do financial investment analysis, to do something called a discounted cash flow spreadsheet, is the agent doing it correctly or not?

**[16:38](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=998s)** Uh, I'm just trying to understand is, how is that problem getting solved? Because most of them are, you know, coming from an ML background where it was structured data, but this is a lot of unstructured data, and you have to measure the quality.

**[16:48](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=1008s)** Like, is it in acting like a human, right?

**[16:51](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=1011s)** Yeah. Yeah. It's, it's great. Actually, I have a paper in Nature Machine Intelligence talking about some of the problems that can come around when you do persona-based agents where I say, "Act like a farmer in Ohio in your mid-forties," and so on.

**[17:00](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=1020s)** There's value in that, but you can't do it perfectly. And my gut reaction to this is, um, there was a leaked spreadsheet from Mercor, which is a company that, uh, can hire in experts, showing, you know, fifty dollars an hour, a hundred dollars an hour, two hundred dollars an hour for experts to be hired by, for example,

**[17:14](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=1034s)** Google, or for example, Meta, or for example, large banks to do kind of what you're saying, which is you're gonna have an expert sitting alongside the multi-agent system, uh, basically sitting next to, you know, the intern who's gonna come in and take your job in, like, a year or two, or change your job.

**[17:28](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=1048s)** Maybe take is not the right word. But they're basically doing that expensive human validation in lockstep with the multi-agent system, which, you know, if you're gonna be doing discounted cash flow analysis, right, the kind of thing where, A, you can either make or lose a lot of money, and B, lose your job if you get it wrong,

**[17:41](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=1061s)** uh, it's worth spending that large amount of money doing the human validation. It's a question for everyone, though, is like, what does that look like in five years once that data is incorporated into the systems themselves?

**[17:50](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=1070s)** And that can be a moat as well, right? When you talk to anyone in the eval space, like, it's the dataset creation and the environment creation that matters more than anything, which is the point you're getting at as well.

**[17:58](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=1078s)** So if I, if I spend a bunch of money to have a very good competitive, like, uh, DCF, uh, environment or whatever, that can help me versus my competitors.

**[18:07](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=1087s)** So there is, like, um, there is CapEx going into that. Uh, yeah.

**[18:13](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=1093s)** Thanks for the presentation. Um, do you have a rough, uh, maybe timeline on when you think, um, evals will primarily be driven by, uh, maybe GenAI or even LLMs?

**[18:23](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=1103s)** Yeah, the LLM-as-a-judge paradigm is... And I think this was talked about in, in the previous talk as well. Uh, we see it getting used in practice because there are issues with it, right?

**[18:31](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=1111s)** We have a paper in ICLR, uh, from last month talking about some of the biases that LLMs as judges have versus humans in things like conciseness or helpfulness and some of those anthropic words.

**[18:40](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=1120s)** But the long and short of it is that, like, it, it solves the dataset creation problem in some sense in that, like, you can ask-- You, you give a persona to an LLM, and it, it, it, it is like a, a poor man's version of, like, a human doing the judging.

**[18:52](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=1132s)** And so we see a lot of people using that as a crutch right now. But you need to, toward the, toward the last question that was asked, you do need to make sure you're validating this and, and making sure that you're not going off in some weird biased direction.

**[19:05](https://www.youtube.com/watch?v=CQGuvf6gSrM&t=1145s)** That's time? Oh. Uh, happy to chat offline. [upbeat music]
