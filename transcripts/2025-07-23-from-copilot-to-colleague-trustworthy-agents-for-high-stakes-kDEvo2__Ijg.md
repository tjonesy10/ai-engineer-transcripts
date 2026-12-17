---
title: "From Copilot to Colleague: Trustworthy Agents for High-Stakes - Joel Hron, CTO Thomson Reuters"
video_id: "kDEvo2__Ijg"
url: "https://www.youtube.com/watch?v=kDEvo2__Ijg"
upload_date: "2025-07-23"
date_precision: "exact"
duration: "19:45"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3387
---

# From Copilot to Colleague: Trustworthy Agents for High-Stakes - Joel Hron, CTO Thomson Reuters

[Watch on YouTube](https://www.youtube.com/watch?v=kDEvo2__Ijg) · uploaded 2025-07-23 · 19:45 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/kDEvo2__Ijg-from-copilot-colleague-building-trustworthy))

## Transcript

**[00:00](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=0s)** [upbeat music] [audience applauding]

**[00:19](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=19s)** So, uh, nice to meet you all. Thank you for having me. Um, you know, probably two, two and a half years ago, like many other companies out there, you know, we sort of started on this journey of, of building assistants.

**[00:31](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=31s)** And sort of the North Star that we had when we were building these assistants were that they were helpful, you know? And obviously, we wanted them to be as accurate as they could, and to reference citations when they could, and these kinds of things.

**[00:45](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=45s)** But at the end of the day, we wanted it to be helpful. And I think over the last two, two and a half years, and certainly, like within the last six months, like, that North Star has shifted from helpfulness to productive.

**[00:58](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=58s)** Like, like, we're not asking assistants to just be helpful anymore. We're asking them to actually, like, produce output, um, to, to make judgments and decisions on behalf of users.

**[01:09](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=69s)** And, uh, in, in the environments that we work in, in, in the law, tax, global trade, um, uh, risk and, and fraud investigations, like, the risks of being wrong are, are not particularly acceptable to our end user.

**[01:26](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=86s)** So doing that in those kinds of environments I think is somewhat unique and, and that's hopefully what we'll talk about today. A little context on Thomson Reuters as a, as a company.

**[01:37](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=97s)** Um, may be, may be different from many of you who, like, started a company and grew to tens of thousands of users in a couple weeks. We've, we've been around for over 100 years.

**[01:47](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=107s)** Um, we, like I said, rep- represent legal, tax, compliance, audit, risk. Uh, 97% of the top 100 US law firms are customers of ours. Um, 99% of the Fortune 100, uh, corporate customers of ours, uh, and the top 100 US, uh, CPA firms.

**[02:07](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=127s)** So we've had a long standing and a, and a, a pretty significant presence in many of these industries for a lar- long time, and really what, what it underpins that is our domain expertise and content.

**[02:20](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=140s)** So we have 4,500, uh, domain experts. I think we're the, the, the highest employer of lawyers in the world, as an example. And, you know, our proprietary content really underpins most of our software products, uh, that our customers use, and it's north of one and a half terabytes of, of proprietary content across those industries that, you know,

**[02:42](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=162s)** we serve to our customers through, through our software. Uh, you know, we're heavily acquisitive as a company. We've spent over $3 billion in acquisitions over the last couple of years.

**[02:53](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=173s)** Uh, we have an applied research lab with, uh, a little more than 200 scientists and engineers, uh, that work closely with our development teams. And, uh, as a company, we spend north of $200 million a year, uh, in capital on AI product development.

**[03:09](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=189s)** So it's a little background on who we are as TR. Um, so I'll switch gears, just talk about maybe ground us in the evolution of, of where AI has been and where it's come.

**[03:19](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=199s)** So I think this quote from Y Combinator in their summer 2025 sort of request for startups is pretty good grounding. And they said, you know, paraphrase a little bit here, but this is pretty much what they said.

**[03:32](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=212s)** They said, "Don't build agentic tools for law firms. Build law firms of agents." And I think that, like, signifies, like, the profound shift of, like, moving from helpfulness to productive.

**[03:43](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=223s)** Like, we're asking AI systems to now produce output and produce judgments and decisions, uh, and not just be helpful to people who are doing those kinds of tasks. Um, and, and that's the shift that we're experiencing with agentic AI.

**[03:59](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=239s)** I think, you know, what, what does agentic AI actually mean? Uh, I think we've been talking about this a little bit. I think we, we like to define it more as a spectrum.

**[04:09](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=249s)** Uh, it is not that this system is agentic or it is not, but in fact, um, these are dials that can be used to, uh, to, to sort of tune what the experience and, and how much agency the experience has for the user, depending on the use case.

**[04:29](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=269s)** There's some use cases where it's very exploratory, and you may want to dial these agency dials far up. Uh, there are other situations where there's a high degree of precision and, and there's sort of an expectation of certainty, uh, around how a, a certain workflow might need to be executed, and you may not want to dial the

**[04:49](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=289s)** agency up in those situations. And so we view these things as levers that we are able to kind of move up and down, depending what our users are willing to tolerate in terms of the, the risk of the situation that they, they may be dealing with.

**[05:04](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=304s)** And each of these dials you can think of, um, somewhat discretely. So, like, the autonomy dial, this is the ability of an AI assistant to go do a discrete task, like summarize this document,

**[05:18](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=318s)** all the way down the spectrum to, uh, very variable, kind of self-evolving workflows, where the AI assistant is planning its own work, it's executing its own work, and it's replanning that work along the way based on what it is, it is observing or learning along the path.

**[05:36](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=336s)** Context is also a dial. Like, the, the sort of first, most simple examples were, like, using parametric knowledge of the models directly, and then RAG became a big thing, and we, we added one kn- uh, knowledge source.

**[05:48](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=348s)** We added another knowledge source. And then the models then need to sort of rationalize between, let's say, a controlled knowledge source and the web. And it needs to use both of these sources of information, and it needs to understand- Which one is better under which context, all the way to perhaps the models even permuting the data sources

**[06:07](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=367s)** themselves and updating not just the, the data, but perhaps the schemas of the data, uh, to make, to make better use of them for future types of, of questions that may get asked.

**[06:18](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=378s)** Memory is another dial. Like, you know, the, the earliest systems of RAG that we had were somewhat stateless. Uh, they retrieved the context at the point in time. Uh, and what we're seeing now is that memory needs to be shared, uh, th-throughout the workflow.

**[06:34](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=394s)** Uh, it may need to be shared across a series of execution steps in that workflow, and it may need, and likely does need, to be persistent across many sessions of users.

**[06:46](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=406s)** And so these are also dials that we can use from a, from a memory perspective. And then lastly, coordination. Um, coordination is the idea of, uh, uh, an LLM or an AI assistant just, uh, atomically executing a task, like I mentioned, summarizing documents, uh, to delegation to tools, uh, to, to full agent systems, uh, collaborating with each

**[07:08](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=428s)** other. So again, just to sum-- Like, these are levers that we view, uh, the ability to kinda pull up and down depending on the type of use case and, and what, what sort of agency we wanna give the system.

**[07:21](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=441s)** So I'll switch gears and just share kinda some lessons that we've learned along the way from the last two and a half years of, of building this. And, and some of this may be obvious, some of it maybe not.

**[07:31](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=451s)** Um, the first is gonna be on evals. Evals is maybe the hardest thing that we do, and I think for our users, um,

**[07:40](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=460s)** one of the things that is m-most challenging is that, like, to build trust in the system, they almost expect a determinism. Like, like, b-sort of by definition, trust comes through like, you know, having certainty and, and an expected outcome when you give a certain input, and that is just not the way that these systems work.

**[07:59](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=479s)** And, uh, that has been, I think, a really challenging bar, not just to climb for our users, but also for our own internal SMEs who evaluate these systems alongside of us.

**[08:11](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=491s)** Um, what we see in our own development is that even with highly trained domain experts in legal, I could give the same set of data, like question response, to the same people a week later, and we see ten plus percent swings in accuracy by the same people and the same questions.

**[08:30](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=510s)** And so their own judgments are highly variable as well, and it's, it's quite difficult to, to sort of, uh, understand whether you're climbing that hill or not. Uh, the, the other challenge is that, you know, it's quite expensive.

**[08:44](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=524s)** These are highly trained, uh, lawyers or tax professionals, whatever it may be. Uh, and if you're iterating on a system every week, like, you know, it's quite expensive to, to, to leverage this amount of, of, uh, human judgment.

**[08:58](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=538s)** Um, we see these challenges sort of amplified by agentic systems. Some of the challenges a-are that, uh, referencing to source material, which is probably one of the most important things for any of our applications, becomes more challenging as you start to build these systems with higher levels of agency.

**[09:18](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=558s)** We see these agents sort of drift and, and identifying why they have drift, drifted and where they have drifted along the trajectory becomes more challenging. And building the guardrail systems themselves require, you know, a deep level of expert knowledge.

**[09:35](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=575s)** I think, you know, as we've approached our evals, like, we have really focused on, uh, developing pretty rigorous rubrics for how we eval. But at the end of the day, I do think we need sorta north stars that guide us, and in many ways, like, we really look at preference at the end of the day to really

**[09:53](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=593s)** drive u-an understanding of are we getting better or are we getting worse? But we do have, like, deeper levels of rubric that we use to sorta hill climb on certain components of the system.

**[10:04](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=604s)** The other thing we've learned is that our legacy applications are, you know, in, in many ways, they're a handicap, to be honest with you. But in a lot of ways, I think they're really enabling, and I'll show you a couple demos of that in, in just a minute.

**[10:16](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=616s)** But we've-- have a hundred plus years of building software systems that have highly tuned domain logic, uh, and, and our users expect this sort of logic in the way that they work.

**[10:26](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=626s)** And, you know, early on in the age of building assistants, you know, we were kinda just starting over. We were leaving all that behind us and, and building something new, somewhat from scratch.

**[10:36](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=636s)** But what agents have allowed us to do is to really decompose these legacy applications and decompose the components of them as tools that agents can now use. And so we're, we're finding new ways to leverage a lot of these legacy applications and infrastructure that, um, you know, previously we, we might have thought of as baggage, but I

**[10:56](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=656s)** think are really unique assets for us, uh, to build on going forward. And then the last thing I would say as a learning is, uh, which may be somewhat non-intuitive, is, uh, you know, this whole idea of MVPs, which sorta like centers in everybody's mind when they're building a new product.

**[11:14](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=674s)** I think, I think in many times we've over-indexed on the word minimal. Like... And we've sorta like chased rabbit holes in development, trying to optimize what we thought of as like sort of the smallest, most valuable piece of, you know, code that we could build.

**[11:29](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=689s)** And it wasn't until we actually like built the whole system that we could see the whole system operate, and we could understand, you know, w-what components of that system do we g-need to go spend time on versus what is just healed by the agentic, uh, sorta nature of the system itself.

**[11:46](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=706s)** And, uh, it was really, I would say, like a mindset shift for many of our teams to not ground themselves in this MVP concept, but to try to just go build the, the whole thing first and then learn from there rather than starting at a smaller component.

**[12:01](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=721s)** So with that, I'll show you just a couple quick demos of some applications that sort of do this work. So the first one is a tax use case. This is like, uh, obviously fake data.

**[12:11](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=731s)** But, you know, you can imagine a tax professional getting a bunch of documents, going through those documents, extracting data, you know, mapping it to a tax calculation engine, et cetera, et cetera, et cetera.

**[12:22](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=742s)** So what, what this product does now is basically take source documents like a W-2 or a 1099 or whatever and, you know, end-to-end does the process of, of generating a tax return.

**[12:36](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=756s)** So we use AI to extract data from the particular documents. We use AI to take that data and understand how to map it to what fields in a tax engine, uh, what those sort of tax laws say about the rules and conditions of those numerical values and whether they should apply in this case or that case or

**[12:56](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=776s)** to this line or to that line, and generate a, a, a tax return end to end. And this is a, a good example of a couple things I just mentioned.

**[13:04](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=784s)** The first is, you know, this is really only possible because we have the tools like a tax engine to be able to give to the model to leverage to, to do these calculations.

**[13:17](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=797s)** Uh, we also have a validation engine that's built into that tax engine that the, the AI system can use to validate the work that it's doing. It can inspect the errors.

**[13:27](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=807s)** It can go look for more information from the documents when it needs it and, and resolve to finish the, the workflow. Um, so I think this is a good example of how we're able to decompose our legacy systems and kinda bring new life to them and, and, and leverage them in, in a unique way.

**[13:45](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=825s)** Um, the second will be, uh, an example of, of legal. This is like a legal research use case, like, uh, where a lawyer might go in and prepare for litigation.

**[13:57](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=837s)** And so, uh, as I mentioned, we have one and a half plus terabytes of proprietary content that we build, uh, our products on. And so this is really like a deep research implementation that is tuned for, uh, legal.

**[14:10](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=850s)** And what we're doing in this particular case, uh, is, uh, having an AI assistant that uses the tools of our litigation research product. So those things would be like searching for documents, fetching documents, uh, comparing citations across cases, validating citations within cases, and is using the components of that application as tools to go out and search

**[14:35](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=875s)** content, retrieve content. It's looking at various different sources of content, whether that be case law or statutes or regulations or legal know-how, you know, articles that we have or other blogs or other content that we've, we've licensed in some way to reason to an appropriate answer to, uh, to a legal research type question.

**[14:57](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=897s)** And what you're seeing here is not necessarily just the, the product, but these are sort of like under the product of like the trajectories that the model would be following along its path of answering this particular type of, of legal question.

**[15:12](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=912s)** And at the end of the flow, uh, the model will-- or along the flow rather, the model will write notes to itself about what it is learning, what it's finding.

**[15:20](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=920s)** And at the end of the flow, will sort of rationalize those notes together into like a, a, a final report that sort of sums up all of the information that was found, uh, throughout the research.

**[15:31](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=931s)** And I think most importantly, what you'll see is, uh, it, it links to hard citations i-in our product. So every sort of blue hyperlink links to like a true case or a str- a true statute, uh, and it flags the, the sort of risk associated with that, with, with, with these flags that you can see.

**[15:50](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=950s)** So, uh, th-these are two examples that I think kinda highlight pretty well, uh, some of those lessons learned that I say around, around decomposing applications, trying to build the whole product at once.

**[16:03](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=963s)** Uh, and these are really things, uh, like I said, that, that we've, we've learned the hard way in, in many cases. So I think just to wrap up, we've got a few minutes and, and we can take a couple questions as well.

**[16:13](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=973s)** But, uh, I, I think beginning with the whole problem in mind is, is, is the right strategy when you're thinking about agentic systems. Uh, I think the way to think about a-agency is, is not as a binary thing, but as a lever that you can dial up or down depending on, uh, the risk or the use case

**[16:32](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=992s)** or the tolerance, uh, of your users for, for certain situations. I think one way to think about agents is to, to bring life back to old systems and, and to sort of break those old systems down into components that can be leveraged uniquely, uh, by an agentic system.

**[16:50](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=1010s)** Uh, I th- I think focusing on where humans are in the loop in terms of evaluation, like I said, those, those SMEs that we have i-internally are extremely im-important for us.

**[17:01](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=1021s)** And then lastly, I think, you know, the reason we've done what we've done is because we looked at our company, we said, "What are the assets that we have that nobody else has?"

**[17:09](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=1029s)** And it's 4,500, you know, domain experts, terabytes of content. And we, we really ask ourselves like, "How can we use those to create the most amount of differentiation in, in our product?"

**[17:20](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=1040s)** And so I would, I would, you know, certainly challenge you guys to do the same for yourselves. What are the unique assets that you have, and how can you perhaps best leverage those to, to build uniqueness into whatever applications, uh, it is that you may be doing?

**[17:34](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=1054s)** So with that, I think we've got a couple minutes for a couple questions and, and some mics. I think if you guys can bring the mics up to us.

**[17:41](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=1061s)** So a great presentation-

**[17:42](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=1062s)** You wanna use, use the mic?

**[17:51](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=1071s)** A great presentation, Mr. Joel Hron. And, uh, my name is Prabh Bala. I'm a PhD student, and I work for Department of Defense, who sponsor me. Um, so my questions are, um, if I...

**[18:08](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=1088s)** You know, it's a, it's a great product. If I have to take the product to my firm, who's Department of Defense or any financial firms, how would you describe the cybersecurity postures, uh, which are mandated by CISA and government recently, such as LLM firewall

**[18:34](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=1114s)** or LLM guardrails or, uh, automated, uh, agents for scanning vulnerabilities or any SCM security posture mes- management? How would you define the, uh, cybersecurity posture for the entire architecture?

**[18:52](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=1132s)** Yeah. I mean, there, there's certainly a lot of technical documentation on this that I can point you to online. But I would just say that like, you know, w-we're heavily focused on, uh, not just compliance with the standards of like, like FedRAMP and these other things when we work with the government, but also like really trying to

**[19:10](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=1150s)** conform to the, the latest standards that are coming out, like the ISO, uh, standard that, uh, recently came out. Several of our products are now, uh, sort of compliant with, with, with that as well.

**[19:21](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=1161s)** It's a, it's a pretty quickly evolving space though, so I, I would say w-we're quite adaptable to it.

**[19:29](https://www.youtube.com/watch?v=kDEvo2__Ijg&t=1169s)** Anyway, I think I'm getting the hand, but appreciate the time. Thank you very much. And, and we have a booth as well, so, so come, come say hi. [audience applauding] Thanks. [upbeat music]
