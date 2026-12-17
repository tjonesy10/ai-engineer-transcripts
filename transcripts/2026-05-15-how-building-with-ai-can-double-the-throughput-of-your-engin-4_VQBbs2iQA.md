---
title: "How Building with AI Can Double the Throughput of Your Engineering Team — Brian Scanlan, Intercom"
video_id: "4_VQBbs2iQA"
url: "https://www.youtube.com/watch?v=4_VQBbs2iQA"
upload_date: "2026-05-15"
date_precision: "exact"
duration: "21:49"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4259
---

# How Building with AI Can Double the Throughput of Your Engineering Team — Brian Scanlan, Intercom

[Watch on YouTube](https://www.youtube.com/watch?v=4_VQBbs2iQA) · uploaded 2026-05-15 · 21:49 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/4_VQBbs2iQA-building-ai-double-throughput-your-engineering))

## Transcript

**[00:00](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=0s)** [upbeat music] Uh, hey, I'm Brian from Intercom.

**[00:17](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=17s)** Uh, and this has been such a great conference so far. I've learned so much alpha and inspiration from the talks and all the chats with people. Um, so Intercom is a 15-year-old privately held Irish American B2B SaaS startup that has pivoted to be an AI company the weekend that ChatGPT came out.

**[00:33](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=33s)** Uh, we've got about 1,400 people across Dublin, London, Berlin, SF, Chicago, Sydney. R&D is led from Dublin. Uh, engineering is almost entirely across Europe, forward-deployed engineers have kind of changed that up a bit.

**[00:44](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=44s)** Um, and this graph compares our revenue growth to the growth rate of publicly traded SaaS companies over the last few years. Um, and you can see publicly traded SaaS companies kind of on the down.

**[00:55](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=55s)** Intercom, this l- amazing U. Um, and like we're bucking this downward trend that SaaS companies, uh, have been suffering from recently. Uh, and now I'm gonna shut Intercom down live on stage. [laughs]

**[01:08](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=68s)** Uh, I, I once did a live deployment during a talk, and I thought that was impressive. Um, so like Intercom has become the poster child for companies redefining themselves in the age of AI.

**[01:18](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=78s)** New York Times recently did a article about SaaS companies reinventing themselves that prominently featured Intercom. Um, and being an AI company means a lot more just than s- slapping on, you know,

**[01:30](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=90s)** lightweight wrappers or, like, autocompletes in text field or whatever. Um, our agent, our AI agent for customer support, Fin, has over 8,000 con- customers, industry leading average resolution rates.

**[01:44](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=104s)** Uh, revenues like approaching 100 million. Launched the day GPT-4 came out, first product actually released on GPT-4. Uh, and we've been building AI features since about 2018 or so.

**[01:55](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=115s)** Um, and but, you know, the modern LLM models have unlocked huge capabilities for dealing with customer support questions, completely obvious. Um, and companies like Anthropic, Snowflake, Linear, Glean, LaunchDarkly use Fin for their customer support.

**[02:09](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=129s)** Um, so maybe SaaS isn't dead. Uh, and it works well for all size businesses. Um, also we recently announced that we have our own model serving 100% of Fin, uh, like English text-based conversations, um, outperforming frontier models like Sonnet.

**[02:25](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=145s)** Um, cheaper, faster, better, uh, and we're at like about two, 2 million resolutions a rate, uh, resolutions a week. Um, and we're also happy to sell direct access to our suite of models.

**[02:37](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=157s)** Uh, I'm not talking about any of this, though. Uh, so I'm a senior principal engineer at Intercom, been there for 12 years, and I'm on our platform group, and we take care of Intercom's uptime, performance, security, cost management, observability, uh, and our majestic monolith applications that we love, mostly Ruby on Rails, um, and all internal developer productivity.

**[02:56](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=176s)** Um, and another thing about Intercom is that we are obsessed with shipping. Uh, ship- sh- shipping fast and iteratively is the best way to build high-quality products that customers love to use.

**[03:05](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=185s)** Um, and so developer productivity is something we've always invested in. Shipping is the heartbeat of your company. It's great blog post that we po- did, like many, many years ago, and Honeycomb made cool stickers of it.

**[03:16](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=196s)** Um, and obviously for the last few years, I've been spending a lot of time, uh, on enabling use of AI in our software development life cycle. So I'm gonna kinda talk about that.

**[03:25](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=205s)** Um, and so unsurprisingly, we've been very excited, uh, about AI in general. You know, ch- changed the whole company to bu- to build customer support, uh, using AI agents.

**[03:35](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=215s)** Um, and we've been impatient about getting its adoption and changing how we build across Intercom. Uh, you know, we went down some kind of familiar routes. You know, we're all using GitHub Copilot, and, uh, then everyone started adopting Cursor, and, like, we looked at Augment and a few other things.

**[03:52](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=232s)** But ultimately, you know, say middle of last year, uh, we've been dissatisfied with the results. Uh, some good signs, some kind of tasks, some work, uh, made marginally better and kind of more fun.

**[04:03](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=243s)** Um, but you know, w- we- we're pretty aware of where the models are going and the harnesses, and we have a strong conviction that AI, uh, like f- for many years ago, is gonna change all knowledge work.

**[04:15](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=255s)** Uh, so last year, uh, middle of last year, we set a simple goal. Let's double the throughput of engineering in a year. Um, and you know, we measure a lot of things in Intercom.

**[04:24](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=264s)** We use like... We do a lot of developer surveys. Uh, we use tools like DX and, uh, but we picked code changes per R&D person as the primary way we're measuring productivity.

**[04:36](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=276s)** N- every measure is bad. Once you start measuring it, it's not a measure and all this. Um, but also, like, we're, like, impatient about, uh, or, like, expect the overall throughput to increase.

**[04:47](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=287s)** Like, if we're, uh, like actually adopting new ways of working, putting AI into all of the different places, uh, then we should expect a large throughput increase. Um, and so 2X, what we, we call this 2X.

**[05:01](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=301s)** It's the name of the project, and now a team and everything. Um, this is like wildly ambitious, like when we published this back last June or something like that, um, doubling productivity without doubling team size, but also kind of wildly unambitious as well if you, like, connect the dots and see where the models and coding harnesses are

**[05:17](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=317s)** going. So in this talk, I'm gonna talk about how we went about this, how we think about productivity, and a sneak peek at some of our internal data and skills and stuff.

**[05:25](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=325s)** Um, you know, this also coincided s- the work, uh, here with, like, the most noticeable shift in model capability and coding capability. Um, and so, you know, we've all seen it, and this was, like, one of our principal engineers, uh, posting just kind of like everyone else was, uh, in around the Christmas break last year, going like,

**[05:44](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=344s)** "Oh my God," like, "th- things have changed massively." And so, uh, that has contributed a lot to our success on 2X. Um, so this is the kind of engineering leadership-y part of the talk.

**[05:54](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=354s)** Uh, and so you need to be decisive and give clear executive guidance and, uh, you know-

**[06:02](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=362s)** Do organizational change. Uh, and, uh, we've done a lot of things. We updated job descriptions. If you're not adopting AI in Intercom, whether you're a designer, product manager, engineer, or whatever, you are not meeting expectations.

**[06:14](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=374s)** Binary. Um, and yeah, you have to say the same message over and over and over, 100 times, every different forum, whatever. You just gotta stay on message and constantly talk about the urgency of us doing this.

**[06:28](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=388s)** Um, you gotta reward us as well. Like, when people do good stuff, you gotta, like, all the Slack channels, um, uh, showing... Like, automating where people... Like automating, um, when people update skills or do this, that, and the other.

**[06:40](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=400s)** It's like, it gets put into these channels. We celebrate stuff. Uh, people are kind of showing each other different techniques and what's working for them and that kind of thing.

**[06:47](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=407s)** Uh, we've done hackathons, we've done AI immersion days, and, you know, all of these things are necessary to kind of bring people along. Like, um, also, we staffed this full time.

**[06:57](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=417s)** Uh, we have a team 2X, uh, that seems to be just keeps on growing and growing and growing. Um, and, you know, we're, we're not just saying, "Hey, you gotta AI everything.

**[07:07](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=427s)** Best of luck." Uh, we're, like, trying to bring everyone, like the hundreds of engineers, hundreds of people in R&D, along with us. So, you know, if you're in a medium or large organization, you absolutely need to have people, and, like, your best people, uh, on this full time.

**[07:22](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=442s)** Um, and so we chose Claude Clo- C- Claude Code as our platform. So, uh, prior to this, we were kind of omnivorous and, like, letting people choose their favorite editor and this, that, and the other.

**[07:34](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=454s)** And, uh, you know, there's, like, loads of people adopting co- Claude Code, loads of people using Cursor, loads of people using Augment. Um, but, uh, we, like, we're a believer in platforms in general.

**[07:45](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=465s)** Um, and it kind of doesn't matter what you choose. Uh, but choosing one is important. Uh, you know, to a certain extent, you need to get away from model anxiety.

**[07:53](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=473s)** It's like being multi-cloud. It's like you don't get the compounding benefits of a well-designed platform if you're sending all your different work across different cloud providers or whatever. Um, you're way better off being all in on one and optimizing it and proving that it works.

**[08:08](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=488s)** Um, and, like, unless there's, like, very specific or impactful reasons why you need to be spread across multiple agents or whatever. Um, and so our vision on this was, like, to treat Claude or to, like, work on, to get Claude to be able to act like a senior engineer on any technical task across of Intercom.

**[08:24](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=504s)** Um, and our vision here was, like, connect Claude to everything. So anything I do on my laptop, Claude should be able to do that. And that means everything. Like, uh, now of course, we're not reckless.

**[08:33](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=513s)** We're not, like, just trying to, uh, let the thing go off and delete all of our databases, but we're, like, a mature company. We've got plenty of controls and permissions and, uh, audits and everything like that.

**[08:45](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=525s)** Uh, that gives us a lot of confidence to be able to, like, unleash Claude in the same way that we unleash our engineers in our environments. Um, and you know, we gotta onboard it.

**[08:53](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=533s)** We gotta teach it all the stuff that we teach people when they join Intercom. Uh, all of our Rails conventions, like our architecture, React patterns. Like, we've built a lot of software in 15 years.

**[09:03](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=543s)** Um, but, like, stand- testing standards, security rules, all this, Claude h- absolutely has to know the Intercom-specific information to be able to do the job. Um, and, uh, and most importantly, start using the platform for all technical work, and it doesn't get things right first time, hits an issue, goes down the wrong path, update the guidance.

**[09:21](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=561s)** Like, this is a flywheel that we're all contributing to. Um, and so we've encapsulated a lot of this knowledge in context engineering, captured the skills, guidance, hooks to force these things.

**[09:29](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=569s)** We spent a lot of time cajoling Claude Code to work well. Uh, we do things like, uh, push out our internal Claude plugins, um, to everyone's laptops, like bypassing the, all the Claude Code updates, uh, mechanisms.

**[09:43](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=583s)** Um, because just, it's, you know, it's, uh, you spend a lot of time debugging, uh, Claude Code installs on like hundreds of laptops. It's like trying to install Python or manage Python installs or something.

**[09:53](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=593s)** Um, and so ultimately though, like every single part of technical work, so it's not just code production. It's not like more advanced autocomplete. It's everything. Um, so debugging, testing, planning, all this kind of stuff, uh, it should just be you driving Claude, and ideally, like, driving it less and less and moving higher up the, the, the, the

**[10:11](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=611s)** food chain. Um, and it, you know, delivers real value, delivers the code, products, whatever, to, uh, customers. So everything's in scope. And, like, we think that even if the models and harnesses do not improve at all, uh, which is not, definitely not happening, um, if anything, like, this capability curve is, uh, is accelerating.

**[10:31](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=631s)** But, like, the building, we have the building blocks today to, um, to improve... Like, basically move vast amounts of work, uh, in our software development l- lifecycle to be agent-first.

**[10:40](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=640s)** Like, they could just pause everything, and we've just, uh, got this flywheel, and we're going through everything and looking at every single piece of work. And, like, the tools are good enough today to do this.

**[10:52](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=652s)** Um, so we wrote some principles to help guide us along the way. You know, when you have hun- you're trying to get hundreds of people to change how they work or understand what we're trying to achieve, you need to write things down and help them out.

**[11:03](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=663s)** Um, and you know, different principles should apply in different places. But, like, um, you know, we believe that all of engineering is changing. Everything that you can do, the agent must be able to do.

**[11:13](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=673s)** Uh, and that, that can feel weird as well, like, when you're first connecting it into production systems or whatever. Um, and, uh, yeah, like the, our job is moving up the stack as engineers, as product builders, whatever.

**[11:25](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=685s)** And, like, if I, like, a long time ago, I used to be a, a Unix sysadmin. Um, and, uh, you know, you'd, like, going into data centers, racking servers, uh, cabling things, configuring networks and all that.

**[11:38](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=698s)** Um, and then the cloud came along, and I moved up the stack. I, you know, and pe- people transitioned from being sysadmins to SREs. The work was more automation oriented, more impactful, higher paid.

**[11:50](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=710s)** Uh, and so I think this is like we're kind of speed running this 100 times faster on a full industry scale. Uh, but I kind of feel like I've been through this before.

**[11:57](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=717s)** Um, we at Intercom are technically conservative. We like using single tools and just using them extremely well. Um, so hence we end up with these Ruby on Rails monoliths and stuff.

**[12:07](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=727s)** Uh, and so we're kind of applying this thought process as well to like, uh, you know, what is the... Where should our focus be? Where is our attention? Do we want everyone writing their own multi-agent orchestrators or opinionated workflows?

**[12:19](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=739s)** And, you know, the, we want to build durable, testable, high-quality components and people to be considering like the lifetime value of what they produce. And like, you know, it, the, the tools, the specific implementations of these things will change over time, but, uh, I'm pretty sure that writing down how to do work in Intercom will be valuable

**[12:36](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=756s)** no matter what happens. Uh, maybe it might be easier to discover in the future. That's like, uh, a, a problem at the moment. Um, and so what this, what this really means in practice is that we spend our time focusing on small, high quality, durable, testable skills that do the job extremely well, that we can, you know,

**[12:52](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=772s)** use data, use backtesting. We've got like all of the work. We've got this huge body of work and changes in code and incidents and everything, and so we're using all of this to help inform us and prove out that these skills are operating at extremely high quality.

**[13:06](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=786s)** Um, and, you know, we, uh, then we, and we also practice continuous improvement here, get these things to be self-updating, um, make sure that these things are very high quality.

**[13:15](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=795s)** Um, and, uh, yeah, we don't want to get stuck behind the curve, like getting stuck because we've implemented a lot of our own s- own, own things. We just want to use things as they become available, as Anthropic ship or whatever.

**[13:28](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=808s)** Uh, and maybe we mightn't stay on Anthropic forever, but like, uh, we're very, we, we're eager to get the advantage of somebody else building and shipping great software and capabilities rather than us having to build everything ourselves.

**[13:38](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=818s)** So, uh, yeah, another thing we guide people to, to do is like you want to give problems to agents, not tasks. You know, a lot of the time people even say in Intercom are saying like prompting agents, "Hey, run this skill to do a thing."

**[13:49](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=829s)** Uh, which is mostly fine and still kind of necessary. I still do it, um, a lot. But like, uh, we're more kind of having to like move ourselves to be kind of just describing the problem or de- de- des- describing the task, uh, and let, let the, uh, agent figure out what skills to invoke and what to

**[14:05](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=845s)** do here. Um, I've... Fun story. Recently, I was brought into a security incident. We had accidentally published some kind of

**[14:13](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=853s)** Snowflake table metadata to a public GitHub repository. Uh, and I just habitually, uh, opened Claude Code, told it to join a Slack channel, take a look. Um, and I didn't even know that a skill existed that, uh, actually perfectly encapsulated all of our like data breach policies and criteria and what to do, how to analyze this.

**[14:33](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=873s)** Claude just automatically downloaded, uh, the, the files, did full analysis, concluded it was innocuous, told me all next steps. Um, and I, like I didn't tell it to do this.

**[14:41](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=881s)** It just kind of figured it out. It was done in like two minutes. Um, and like that would've been a 20-minute task and kind of boring work. I'd have to go, "Oh, where's that policy?"

**[14:48](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=888s)** And take a look at this, that, and the other. Um, and like this just felt like a little... Like it was a small example, but it's like, again, I just like gave it the problem of like taking a look security incident, and it just figured out the intent, uh, and used a well-written internal skill that did this

**[15:03](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=903s)** job for me. Um, and yeah, it, I mentioned that it, even at Intercom, like AI adoption is unevenly distributed. I think we're ahead of the vast majority of companies.

**[15:13](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=913s)** Uh, but you still need to help people understand where they're at and grow towards being highly effective at using agents in their work. Uh, Steve Yegge recently talked about like maturity rating for engineers, and like our internal one is kind of similar here.

**[15:24](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=924s)** You're kind of like trying to get through these different kind of levels, and like ultimately you kind of end up like mastering all the skills and like knowing the tool inside out.

**[15:32](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=932s)** And ultimate- like what we want people to do is like use Claude Code for everything, automate your work, then move that to a skill, then get really good at writing skills, and then writing s- write skills and improve the skills, uh, and then optimize the environment for agents.

**[15:45](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=945s)** That could be everything from software architecture, maybe just to documentation or other approaches or other ways of doing things, uh, that allows the agents to be even more effective and optimized for what they're great at today.

**[15:55](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=955s)** So here, here's where we're at. As you can see, yeah, wild inflection points, uh, after, uh, after going all in on one tool. That, that decision was made in December.

**[16:04](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=964s)** We started rolling it out in January. Um, and we've been just, like we have reached the doubling PR throughput in faster than one year. Um, here's more like data from our internal dashboards.

**[16:17](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=977s)** There's some interesting stuff in here. This is like, yeah, number of pull requests auto Claude Code. It's like in the 90-somethings. Um, you can see also, uh, we're starting to move into...

**[16:28](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=988s)** Like our current bottleneck is, uh, code review. And, uh, but you can see we have this like 17.6%, uh, approval rate, uh, of our automatic code approvals, and it's like a lot more, uh, in-depth than just like, "Hey, Claude, can you approve this?"

**[16:44](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1004s)** Um, we've gone through a lot of detailed work to figure out, again, using backtesting and previous data, uh, and then getting humans to kind of label the outputs and figure out, like get the confidence level of the automatic approvers and kind of shape the pull requests towards very safe and simple, uh, pull requests, which probably always should

**[17:04](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1024s)** have been that way. Um, but now like they're just approved automatically. And, you know, we've also worked with our auditors to ensure that we're fully SOC 2, ISO 27001, HIPAA compliant, all that.

**[17:13](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1033s)** You do not need humans in the loop to, uh, to meet these certifications. You need, you do need to know exactly what you're doing though and make sure you've got like auditing controls and everything.

**[17:23](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1043s)** Um, and so by moving approvals to an extremely well-organized, tested, and competent suite of agents, um, including Codex for code reviews, uh, I think multi-model code reviews are okay.

**[17:31](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1051s)** I just like completely went back on my platform thing. Um, uh, like, uh, we've got a high confidence that like this stuff is not de- degrading environment or adding additional risk.

**[17:41](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1061s)** In fact, I think it's removing risk because humans aren't actually as good as, uh, agents, like when they're well-defined. Um, here's like skill invocation. I actually think the earlier numbers were a bit wonky.

**[17:51](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1071s)** So like we hook up everything into Honeycomb, all the... We've got hooks all over the place, um, for basic information about like which skills are being, uh, invoked and things like that, and that's internally available.

**[18:04](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1084s)** There's no private information, uh, in this, and everyone can kind of use it to kind of get an idea of like what's being used and where. But we also pull in all s- sessions transcripts, uh, into S3 for data mining, writing reports, guiding, like also looking to see are skills effective, that kind of stuff.

**[18:18](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1098s)** Um, so we've got like a feedback loop using the session data, uh, which is, uh, we, we can get more out of it, but it's, we're, we're, we're doing some interesting stuff with it already.

**[18:27](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1107s)** And this isn't a goal, but like, and we're not particularly proud of, like, defects always increasing, uh, up till recently. But, like, defects are getting closed faster than ever.

**[18:35](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1115s)** And, like, some teams have been inspired by the move to AI to, uh, think about things like backlog zero or crunching through hundreds or thousands of, uh, defects. Um, so, like, some of this was, like, a bit deliberate and planned, but just in its...

**[18:50](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1130s)** At the same time, there's just, like, this natural deflation 'cause, uh, getting through this work, getting through all the defects so much faster these days. Um, and, uh, yeah, it's like we're, we're just seeing this naturally.

**[19:02](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1142s)** We've also been working with, like, Stanford. There's a research group there. Uh, we've, um, we give them all our code, and our, our code quality per their metrics has been increasing over the last while.

**[19:10](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1150s)** Um, okay, uh, I'm kind of running out of time at this point. Uh, we have, like, hundreds of contributors, thousands, like, thousands of lines of co- of code, uh, in our Claude Code plugins.

**[19:24](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1164s)** Um, it's very active. Uh, and, uh, yeah, c- I mean, Claude Co- Claude itself loves it. Um, here's an example skill. This is, like, not the most... Or, sorry, we got like b- base plugins, things that, like, do all the session transcripts, session syncing, um, uh, some safety hooks and things.

**[19:40](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1180s)** Um, and here's, like, a s- a skill I built which, like, it just s- it fixes flaky specs. We have hundreds of thousands of s- of tests and, you know, they get a bit flaky, uh, over time and, uh, we don't...

**[19:53](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1193s)** We ship a lot, so we just kinda bar- barge through the kinda flakes. Um, but this, this skill was not built, like, by me kinda sitting down and figuring out just like, "Oh, what are, what are all the things you need to do to fix flaky specs?"

**[20:04](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1204s)** I've worked in a feedback loop, gave the, um, gave the agent a goal, and, uh, through, like, guiding us to the right place, uh, and working with us to fix a lot of flaky specs, uh, it's written this pretty decent thing.

**[20:18](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1218s)** What are, like, these cheat codes or, like, lookup tables, and, uh, relatively well-organized, it's using pr- progressive disclosure and all that. Um, and, uh, it is like fixing stuff that if our more senior Rails engineers were doing this, I'd be like, "Wow, they're amazing."

**[20:33](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1233s)** Um, and yeah, like, other, a lot of other stuff going on, like our CI melted, we had to fix that. Um, Claude Code is actually widely used across Intercom outside of software.

**[20:42](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1242s)** It's gone completely viral. People are banging down our doors to, like, use cons- news consoles. Um, and, uh, yeah, we're, you know, we're thinking a lot about, like, the future of engineering pro- like, should we just merge all product manager design, everything?

**[20:55](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1255s)** Um, oh, yes, the single-person team product experiments have been pretty interesting as well. And I've even been shipping, like, code, like, stuff that people can use in their agents to sign up to Intercom.

**[21:04](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1264s)** Uh, this is stuff that, like, I, like, I've just been using our skills to act as a product manager, which is pretty wild. Um, so that's it. I wish you all the best of luck.

**[21:13](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1273s)** If you're not doing pretty much all of this today, you're gonna be doing it in the very near fu- future. Um, my contact details are at brian.scanlan.ie. You can interact with Fin the messenger, configurable CLI, um, and you can check out, uh, ideas.fin.ai for a lot more information about Intercom and our agents.

**[21:28](https://www.youtube.com/watch?v=4_VQBbs2iQA&t=1288s)** Thank you. [clapping] [outro music]
