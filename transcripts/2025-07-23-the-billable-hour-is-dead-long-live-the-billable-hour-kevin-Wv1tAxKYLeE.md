---
title: "The Billable Hour is Dead; Long Live the Billable Hour — Kevin Madura + Mo Bhasin, Alix Partners"
video_id: "Wv1tAxKYLeE"
url: "https://www.youtube.com/watch?v=Wv1tAxKYLeE"
upload_date: "2025-07-23"
date_precision: "exact"
duration: "17:04"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3319
---

# The Billable Hour is Dead; Long Live the Billable Hour — Kevin Madura + Mo Bhasin, Alix Partners

[Watch on YouTube](https://www.youtube.com/watch?v=Wv1tAxKYLeE) · uploaded 2025-07-23 · 17:04 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Wv1tAxKYLeE-billable-hour-is-dead-long-live-billable))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=0s)** [upbeat music] I'm Mo.

**[00:16](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=16s)** Uh, I'm Director of AI Products at AlixPartners. Prior to this, I was a co-founder of an anomaly detection, anomaly detection startup, and prior to that, I was a data scientist at Google.

**[00:26](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=26s)** Uh, together, we co-lead the development of a internal GenAI platform. We've been working for the last two years. Uh, we have twenty engineers. We've scaled it to fifty deployments, uh, and hundreds of users, and we're excited to tell you everything we've learned on that journey.

**[00:40](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=40s)** Great. And I'm Kevin Madura. I help companies, courts, and regulators understand new technologies like AI and LLMs. As Mo mentioned, both of us work at a company called AlixPartners.

**[00:50](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=50s)** It's a global management consulting firm. I realize lots of you in this room might be rolling your eyes at that, rightfully so, but I like to think our firm does a little bit more than deliver PowerPoints.

**[00:58](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=58s)** We actually roll up our sleeves and, and solve problems, whether that's coding or actually, uh, getting into the weeds of things. So we're here to talk to you today about really three different things.

**[01:07](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=67s)** One is how we see AI reshaping knowledge work as we see it today, so a lot of how it's impacting professional services, advisory services, that sort of thing. We'll bring three real-life use cases, uh, that we'll walk through in terms of how we've actually deployed it realistically, concretely within the way that we work in our business, and

**[01:24](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=84s)** then wrap up with what doesn't work and where we see things going.

**[01:28](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=88s)** So some of you here might recognize this chart from an organization called METR, which evaluates the ability for LLMs to complete a, a certain set of tasks, and it very specifically measures the length of task that LLMs can complete, at least with fifty percent, um, success rate.

**[01:45](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=105s)** And so the takeoff rate is pretty significant here. Um, now we think that's mostly because it's a verifiable domain, and as we all know, model capabilities are a little bit jagged, so they perform very, very well in software development.

**[01:58](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=118s)** Maybe not so well in, uh, non-verifiable or, or more messy domains l-like knowledge work. So we think it's a, it's a rough proxy for the coming disruption for professional services and, and knowledge work more broadly.

**[02:11](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=131s)** Do we think the takeoff will be as steep as software engineering? Probably not, just because of the messiness of, of the real world, if you will. Um, and for those of you not familiar, there, there's typically two main models for professional services.

**[02:24](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=144s)** One is the junior-led model. This is where you have very senior individuals and, uh, more junior individuals provide that leverage. So it's a lot of directing, "Okay, do this," and you throw fifty people at a problem, and they kind of figure it out and probably waste some time in doing so.

**[02:38](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=158s)** There's also the senior-led model, which is more senior folks who have fifteen, twenty years of experience. They are much more involved in the day-to-day. They're actually doing the work, delivering the work.

**[02:47](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=167s)** This is the AlixPartners model, uh, where it's a little bit less leverage, um, but we, you know, can, can deliver results, uh, a lot faster and more, more impactfully because it's the senior-led, uh, folks.

**[02:58](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=178s)** We think the future is probably somewhat of a hybrid, but we think because of model capabilities and how quickly they're advancing, it really provides that, those more experienced folks, so people who have been in a particular domain or industry for fifteen, twenty years.

**[03:13](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=193s)** Um, if you've listened to Dwarkesh Patel and his podcast, fantastic podcast, he has this concept of an AI-first firm where you can basically take the knowledge and start to replicate that out.

**[03:23](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=203s)** So you can have fifty copies of the CEO, as an example. We think the future is something like that, where you have... you're basically replicating the knowledge experience of more senior individuals, and you provide and you scale out that leverage below using AI to do so.

**[03:38](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=218s)** And so the way we think about typical engagements, um, it's really-- it roughly falls into these three different buckets, not always, but for ju-just for demonstration purposes. There's a lot of upfront work initially, um, whether it's an M&A transaction, a corporate investigation, some type of due diligence.

**[03:55](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=235s)** Oftentimes, you're left with a bunch of PDFs, databases, Excels, whatever it might be. There's just a lot of upfront work to just understand what you've got, right? Just ingest the data, normalize it, categorize things, put it into a framework that you can then use to do what you do best, which what-whatever that might be.

**[04:14](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=254s)** If you're a private equity, equity expert or investigator, whatever it is, you typically have some type of playbook, and that's phase, phase two, which is the black part, which is the analysis, the hypothesis generation.

**[04:25](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=265s)** You're basically getting all that data into a format that then you can u-- y-you can take and use, um, and derive some type of insights from. And all of that, of course, is in support of the, the last piece, which is really what, what clients actually care about, which is you solving their business problem.

**[04:41](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=281s)** That's the recommendation, the deliverable, the output, whatever that might be. That, that's the reason that they've hired you in the first place. We're seeing AI today just significantly compressing at, at minimum the, that first part.

**[04:54](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=294s)** So if, if it was fifty percent, maybe it's ten to, to twenty percent today in terms of what's required from a human perspective just to get up to speed about understanding the contents of a data room or whatever it might be.

**[05:07](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=307s)** And it's not only that. Because to the-- to date, you're largely limited by the throughput of human beings. So you think of doc review as an example. If you have five thousand different contracts, Box is a, a perfect, um, um, precursor to this talk because that's exactly what they do.

**[05:23](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=323s)** Um, if you have five thousand contracts, think of how many people it would take if it takes thirty minutes to review each and every contract. You have five thousand of them.

**[05:32](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=332s)** You want to extract some type of information from it. You're inhamely-- inherently limited by either time or cost. And so inevitably, there's some type of prioritization that occurs. You're only focusing on kind of the top twenty percent or whatever it might be, the most valuable, um, pieces of the data.

**[05:48](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=348s)** With AI, that's completely changed, right? You can now look at one hundred percent of the corpus of data, whatever that might be. And you can start to derive insights.

**[05:56](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=356s)** You can apply your same methodology, your analysis, your insights to- All of the data now, because you're able to extract that information from across one hundred percent of the data set.

**[06:05](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=365s)** So now you can look at one hundred percent of the vendor contracts, one hundred percent of the customer base. You can start to derive those insights to identify savings opportunities, free up time to do more interviews, whatever it might be.

**[06:17](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=377s)** You're freed up to do much more vi- high-value work, and the value is that because it's on across one hundred percent of the data instead of just the first twenty or so percent, the output is just that much better.

**[06:28](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=388s)** So to bring it to life a little bit, I'll turn it over to Mo to talk through some real-life examples.

**[06:33](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=393s)** Thanks, Kevin. [clears throat] So to motivate the use cases that we have, I want to start with the paradox that we face. Um, everyone's investing in AI. Eighty-nine percent of CEOs said that, uh, they're implemen- planning to implement agentic AI, according to Deloitte.

**[06:49](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=409s)** But we find ourselves in this paradox where, uh, National Bureau of Economic Research says that there's been no significant impact on earnings or recorded hours.

**[06:58](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=418s)** BCG says that three-quarters of companies struggle to achieve and scale value with their GenAI initiatives. And then finally, S&P Global said that almost half the, uh, companies were abandoning their AI initiatives this year.

**[07:12](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=432s)** So how is it that everyone's spending, but no one's seeing the value?

**[07:17](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=437s)** We think there's a difference between employee productivity and enterprise productivity, and so we want to talk about the use cases that we found that help drive enterprise productivity.

**[07:27](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=447s)** So the first example I want to start with is categorization. Maybe trying to put a square peg in a round hole. How does this show up for us? Um, think if you have IT support tickets, your laptop keeps restarting, and that needs to be triaged to the hardware department.

**[07:44](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=464s)** Um, you need to categorize those tickets appor-accordingly. Something closer to home, uh, is we analyze companies a lot, and so we want to look at accounts payables or spend data across companies, and we need to say, "What is United Airlines?"

**[07:57](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=477s)** All right, fits under travel. How was this done before?

**[08:02](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=482s)** Does anyone remember word clouds? You'd have to build a machine learning model. You'd have to stem your data, remove stop words, um, build a classifier, support vector machines, Naive Bayes.

**[08:15](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=495s)** It's a lot of work. Enter the new way, structured outputs. So with structured outputs, you can get the answer a lot easier. This is unsupervised learning. Uh, this is literally what that would look like.

**[08:27](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=507s)** Say you have a list of companies, JD Factors, and you have to categorize it into a taxonomy. Here, the taxonomy would be the North American Industry Classification System, the NAICS codes.

**[08:37](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=517s)** Each code has a description, uh, and in this case, it would be other cash management, for instance. Uh, typically, JD Factors is probably not part of the foundational model's knowledge.

**[08:48](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=528s)** So how do we ensure that the classification works well? Enter tool call. You can run a web query to append information to each of these pieces of, uh, to each of these companies and then categorize enormous volumes.

**[09:01](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=541s)** Uh, so this is what we've been doing, and we found that we've had huge wins from this. So, uh, what this has done is this democratized access to text classification for us.

**[09:13](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=553s)** I want to talk about the, the learnings that we've had from, uh, deploying this surgically at our company. Enormous wins in speed and accuracy. Those accuracy gains have not come cheaply.

**[09:25](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=565s)** Uh, this might be unsupervised learning, but it's not unchecked. We've had to have the right relationships with the business partners who've worked hand-in-hand with us to ensure that we get to the accuracy that we wanted.

**[09:35](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=575s)** What this does is convert skeptics into champions. We don't become snake oil salesmen pushing and peddling AI. It becomes a pull from the firm that's asking us, "Hey, can you use this?"

**[09:45](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=585s)** Or, "Can you apply GenAI for us in these other initiatives?" Which is really powerful. Um, it's important to have business context. That gets embedded for us in those taxonomies which are being used for classification.

**[09:57](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=597s)** Uh, everyone's talking about agents. Well, you need to get the individual steps right correctly, and what this does is it builds that individual step to hi- a high level of robustness and accuracy that we can daisy chain into the agentic workflows that we want.

**[10:10](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=610s)** And finally, you know, a call-out is that these results are stochastic and not necessarily, uh, deterministic. That comes with some risks. Kevin will talk more about those.

**[10:20](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=620s)** Punchline here, we've, we've been able to achieve ninety-five percent accuracy across ten thousand-- ve- categorizing ten thousand vendors, uh, doing in minutes what would have taken days at an order of magnitude less cost.

**[10:32](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=632s)** All right, next use case. Uh, this wouldn't be an AI conference if we didn't talk about RAG. So what do we-- How do we, how do we, uh, see RAG at our firm?

**[10:41](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=641s)** You get dumped with a bunch of data. Here's eighty gigs of internal documents. What did ACME release in twenty twenty? Uh, let's say you got a court filing that you have to submit on Monday, and it's Friday.

**[10:52](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=652s)** You know, you might get asked a question, what is ACME's escalation procedures for reporting safety violations? How do we do this in the past? You'd have an index, a literal index.

**[11:00](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=660s)** Someone would say, in an Excel file, what documents have been received, what documents haven't been received, and where are they? Uh, or, uh, hope not, but maybe you'd use Search and you have SharePoint Search or something like that, that, uh, probably wouldn't find you what you're looking for.

**[11:15](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=675s)** Well, what do we do now? We have an enterprise-scale RAG app. It has to handle hundreds of gigabytes of data, uh, PowerPoints, documents, Excels, CSVs, all sorts of formats, uh, and, and huge volumes.

**[11:28](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=688s)** What can you append to that? You can append tool calls to third-party proprietary databases. Let, let me talk about that for a second. What are the trade-offs that we've had?

**[11:36](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=696s)** Sorry, I'm going really fast. Short on time. Um, the, the wins and the losses. So it's been-- RAG is invaluable at, at consulting companies 'cause you get dumped on a project really quick and you have to get up to speed, so, uh, ends up being really valuable.

**[11:50](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=710s)** Uh, but I want to call out the teaching LLMs APIs part. Um, typically certain Data sources would be siloed behind organizations that had licenses that would have to pull information from a web UI.

**[12:03](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=723s)** That would then be emailed to a certain per- to a certain team, and then that team would analyze the Excel. Well, what we did was we took the API spec, embedded it, and taught the LLM how to call an API.

**[12:12](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=732s)** We have democratized access to information that would otherwise have taken days for people to use, really condensing the time, as Kevin said before, in some of the projects on the high-value work.

**[12:22](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=742s)** Uh, the last thing to call out about RAG is that it serves as a substrate on which you can tack on a nu- a number of GenAI features that's proven really valuable for us at our firm.

**[12:31](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=751s)** A number of call-outs, you know, people have high expectations on what they, what they want to receive from a, a prompt box. If you say reason across all documents, that's just not how RAG works.

**[12:39](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=759s)** So we have to build those solutions step by step, and it's a long journey that we have to go on, and we're excited to be on it. With that, over to Kevin and the third use case.

**[12:47](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=767s)** Yeah. Oh, shoot. Thanks. Um, so it's a good thing Box went before us because they covered a lot of the advantages of the, the ability fundamentally to take unstructured data and create structure from that.

**[12:58](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=778s)** It, it is an unbelievably powerful concept. It's, it's very simple on its face, but it is incredibly powerful in an enterprise context because you can take something like this credit agreement, it's fifty or so pages long in terms of a PDF, and you can very quickly extract information that's useful, like contract parties, maturity dates, senior lenders, whoever

**[13:17](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=797s)** that might be. Um, and so you see fo- folks like Jason Liu, Pydantic is all you need. It is still true, it is still all you need. Um, and fundamentally what this looks like, and Box went through a lot of it, but it's combining a document with a schema, with an LLM, with some validation and scaffolding around

**[13:34](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=814s)** it to make sure that you're pulling out the, the values that you, uh, that you need. And the business value really is in the schema of what you're ac- actually, what you're extracting and why you're extracting that information.

**[13:45](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=825s)** It's the flexibility, um, that is really powerful here because you can start to reapply it across different types of engagements. Investigations might be looking at something entirely different than an M&A transaction.

**[13:56](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=836s)** This fundamental capability can, can span across all those. And the power is there at the bottom where you can do this type of thing repeatedly across multiple documents of thousands, tens of thousands, hundreds of thousands documents, where doing a human review might take days or weeks.

**[14:11](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=851s)** Using an LLM, you can get it down to minutes. It, it's incredibly powerful. Um, in terms of user trust, we, um, not only are using external sources like Box and, and others as well, but we've, we've rolled our own, uh, internally as well.

**[14:25](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=865s)** And so, um, in terms of just exposing some of the model internals to users to have somewhat of an off-ramp for them to understand, um, where the model is more or less confident, we use the logprobs that's returned from the OpenAI API, and we align that with the output schema from structured outputs.

**[14:42](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=882s)** So we ignore all the JSON data, we ignore the field names themselves. We just hone in on the values themselves. So in this case, the green box above, the interest rate of LIBOR plus one percent per annum, that's the field that we want.

**[14:55](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=895s)** We, um, basically take the geometric mean of the logprobs associated with those tokens in particular and use that as a rough proxy of the model's confidence in producing that output.

**[15:06](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=906s)** So the, um, the boxes way at the beginning that you saw in terms of green and, and, uh, and yellow is a direct reflection of the confidence level. So it's a really relatively intuitive way for users to get an understanding of the model's confidence, again, for, for human review to the extent that's needed.

**[15:22](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=922s)** Uh, I won't go through all of these, but fundamentally, like I said, it is magic when it works and it works at scale. It is a total unlock, particularly for non-technical folks who are not up to speed with the capabilities of LLMs.

**[15:33](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=933s)** To be able to do this is, is a light switch, light bulb moment for them. Um, and it really is a game changer. Now, uh, that being said, there's a lot of work to be done in terms of validation.

**[15:43](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=943s)** You saw all the work that Box and others have done in terms of getting it to a level of rigor that you could, that users can trust. Um, and so that's really, uh, a key tenet for all this.

**[15:52](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=952s)** And so finally, uh, I'll turn it to Mo for the must-haves.

**[15:56](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=956s)** Ju- so just a couple quick call-outs. Uh, I know this is a tech conference, but a lot of this to get to work at the enterprise requires people skills and working closely with the organization.

**[16:05](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=965s)** There are a couple things I want to call out that have been really important for us to scale our GenAI initiatives at our firm. The first one is, uh, demos.

**[16:12](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=972s)** We, we build in Streamlit, but we, um, we, we prototype in Streamlit, but we build in React. And so we have a constant cadence once a month that we show the latest and greatest of what we're building.

**[16:21](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=981s)** This inspires the firm in what we're able to build and continue to invest in our, uh, initiatives. Uh, and the second thing is, you know, there's always the next shiny thing, agents, MCP, uh, the latest model.

**[16:34](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=994s)** Uh, NPS is our, our metric. ROI is our metric, and that is won hard-earned one bug fix at a time. Uh, I'll skip the other one. You know, partnerships are really important.

**[16:44](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=1004s)** It's a shared journey, so...

**[16:46](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=1006s)** And I think we're out of time, but, uh, I'll leave you with this. Once Excel-powered, uh, LLMs actually work, we will be at AGI. So I'm looking forward to that next talk.

**[16:56](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=1016s)** Thank you.

**[16:56](https://www.youtube.com/watch?v=Wv1tAxKYLeE&t=1016s)** Thank you. [upbeat music]
