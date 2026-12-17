---
title: "How agents will unlock the $500B promise of AI - Donald Hruska, Retool"
video_id: "Lqq_LcBaJCc"
url: "https://www.youtube.com/watch?v=Lqq_LcBaJCc"
upload_date: "2025-07-23"
date_precision: "exact"
duration: "16:22"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2720
---

# How agents will unlock the $500B promise of AI - Donald Hruska, Retool

[Watch on YouTube](https://www.youtube.com/watch?v=Lqq_LcBaJCc) · uploaded 2025-07-23 · 16:22 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Lqq_LcBaJCc-agents-will-unlock-500b-promise-ai))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=0s)** [upbeat music] Yes, my name's Donald.

**[00:16](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=16s)** I lead the new product teams at Retool. Uh, Retool made its name in the earlier days working on internal tools, making it really easy for any business out there to build internal applications, and we've been making it easy to connect with AI providers for a couple years now.

**[00:33](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=33s)** But we're now breaking into agentic AI with the release of Retool Agents, which we announced last week and made available to our customers. So, half a trillion dollars has been spent on AI infrastructure, and yet most large companies are really just still stuck with toy chatbots and messing around with code generation.

**[00:55](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=55s)** So, let's talk about why that changes this year with enterprises finally being able to build agents with guardrails that plug into real production systems.

**[01:06](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=66s)** Reuters shared last week that Anthropic hit, at the end of May, so a couple days ago, $3 billion in annualized revenue. That's up from $2 billion at the end of March and $1 billion in December.

**[01:19](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=79s)** So, that's 3X-ing their annualized revenue growth in five months, which is some staggering growth. That's not to mention OpenAI is slated to end 2025 at $12 billion in revenue, over 3X where they were at at the end of last year.

**[01:34](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=94s)** These growth rates are massive, and this largely is fueled by enterprise AI spend.

**[01:39](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=99s)** And coding is growing. Teams love using Cursor and Windsurf, including my own. I think every engineer on my team is using one of these tools, and engineers are now becoming experts in prompting and in code review and letting LLMs do the heavy lifting of a lot of day-to-day coding.

**[01:58](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=118s)** Their workflows really are just completely transformed right now, and their productivity is through the roof.

**[02:04](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=124s)** If you look at OpenRouter, which gives access to a unified API that exposes hundreds of AI models, their top apps list is really dominated by code generation use cases, as you can see here.

**[02:20](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=140s)** And the LLM providers are taking note. SWE-bench Verified is a benchmark that measures an AI model's ability to perform real-world coding tasks. If you look at GPT-4.1, it's up 21 percentage points from GPT-4o, really showing the investment that OpenAI is, is putting behind making their models work really well for coding use cases.

**[02:44](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=164s)** And Gemini 2.5 Pro is up another nine percentage points from GPT-4.1. Devs are raving about Gemini 2.5 Pro. I think nearly every developer I know using Cursor is talking about how well it works.

**[02:57](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=177s)** And finally, the term vibe coding has firmly planted itself in the zeitgeist. Last week on the Andreessen Horowitz podcast, Rick Rubin, the legendary music producer, said, "Vibe coding is the punk rock of software," talking about in the same way that punk rock, with its simplicity, made it really easy for anyone who had something to say to go

**[03:18](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=198s)** make a song, vibe coding is doing that now for anyone with an idea.

**[03:25](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=205s)** And vibe coding is so powerful because you just tell Cursor or Windsurf kind of the gist of what you want, and it goes and it thinks and it thinks and it acts and it writes that code for you.

**[03:35](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=215s)** And this is a lot different than basic text completions or copying code from ChatGPT into your code editor. This is agentic AI.

**[03:46](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=226s)** So, vibe coding needs agents to work, but why should we stop with this idea at just code? Code is testable. It has semantics. It's easy to validate and understand if the LLM is generating it correctly, but could we apply the same idea to any problem in our business?

**[04:05](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=245s)** And to do that, we would need general purpose agents.

**[04:10](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=250s)** And building the agent, believe it or not, I would say is actually the easy part. You could build a really basic agent in about 100 lines of JavaScript or Python.

**[04:18](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=258s)** The start of one right here. And what I'm talking about here is using the ReAct framework, which is basically a, a, a framework for building agents that instructs the agent to reason, act, reason, act, until it determines that it's come up with a final answer.

**[04:34](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=274s)** And the agent has access to tools, which are basically a set of functions. These could be external services it's calling, code in your code base that it's running. So effectively, an agent is just an LLM wrapped in an execution loop that can read, decide, call tools, and self-verify.

**[04:54](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=294s)** So here you see, like I said, I have the start of a basic agent. I'm defining a set of tools for that agent. In this case, it has one.

**[05:00](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=300s)** It's a calculator, as well as a function to actually calculate something.

**[05:05](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=305s)** I initialize a system prompt here for the agent using the ReAct framework.

**[05:13](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=313s)** And I know there's a lot here, but basically what this is, is I'm defining that agent loop. It's a for loop, like I'm sure many of us learned in CS101, and a number of maximum iterations so our agent can't get stuck in a loop thinking forever, burning up our, our OpenAI costs.

**[05:28](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=328s)** The LLM tells our logic when it decides that a tool needs to be invoked. We call that tool, we pass the result back to the LLM, and it decides when a final answer has been reached.

**[05:40](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=340s)** We detect that, and we spit it back out to the user.

**[05:44](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=344s)** So, building agents is easy, right? We can all just go build agents at our company and problem solved, right? Not so fast. Just like vibe coding, agents are tough to get into production in the same way that, say, a web app that you build in Cursor really qu- really quickly is tough to get into production.

**[06:01](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=361s)** You have a lot of things at a real enterprise company that you're probably concerned with here, things like single sign-on, role-based access control, integrating with external services in a secure way.

**[06:13](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=373s)** Maybe you care about audit logs, maybe you care about compliance like SOC 2, maybe you use AWS Secrets Manager, maybe you are a multinational corporation, it needs to be internationalized.

**[06:22](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=382s)** The list goes on, and you can't always safely vibe code these things. The Information released an article last week on the high risks of using vibe-coded logic in production, and a couple real-world use cases of vulnerabilities that were, uh, put into production by developers not carefully vetting AI-generated code.

**[06:47](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=407s)** We've also learned firsthand at Retool that there's a lot that you really have to get right when you build agents. Models can hallucinate or give you unpredictable results or inaccurate results, made-up results.

**[06:59](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=419s)** You have to m-- you have to be mindful of security. You have to be conscious of the things that you're giving your agent access to.

**[07:08](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=428s)** You have to be cognizant of cost overruns. It can be really, uh, easy to accidentally burn up a bunch of tokens.

**[07:15](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=435s)** And overall, evals are really an important safeguard here in making your non-deterministic agent as deterministic as you can.

**[07:26](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=446s)** So how do you solve that problem? I would kind of group the options into approximately four buckets. The first is to build your agent from scratch. You write every line of code by hand.

**[07:37](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=457s)** Maybe you're fine-tuning LLMs, maybe you have AI, ML engineers on your team. You have full control, but it's a high lift. You're building all those ancillary pieces, but what you get is something purpose-built that's not outsourced.

**[07:51](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=471s)** You have maximal control. Then there's more of a middle ground using a, a framework like, say, LangGraph. You still have a high level of control, for example, different memory modes.

**[08:00](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=480s)** It's a medium lift, but a pretty flexible framework that you're tied to.

**[08:04](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=484s)** There's agent platforms like Retool Agents, where you would get opinionated defaults, low lift to production. Of course, you're tied to the platform, but it's useful for that long tail of business agents.

**[08:15](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=495s)** The hosting is abstracted for you, connectors to external services come out of the box, observability for your fleet.

**[08:22](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=502s)** Or the fourth bucket is the verticalized agent bucket. These are offerings where the agent is really dialed in for one use case. It can do one thing really well, but you really have minimal flexibility to kind of go beyond that one core use case.

**[08:39](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=519s)** So how do you decide? Everyone wants agents, but you have to be really thoughtful about where you spend those precious engineering cycles. You know, when should you hand roll an agent versus when would you wanna consider a managed agent platform?

**[08:50](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=530s)** Ultimately, I would say the decision boils down to an engineering decision of trade-offs. If you're working on something that's part of your core product or gives your business its competitive edge, then you probably wanna build it yourself.

**[09:04](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=544s)** If you are working with, say, regulated or sensitive data, maybe you have hard SLAs of some sort, you might wanna consider both options. But if you're building some kind of commodity workflow, and you need it in days and not quarters, then I would probably buy it.

**[09:20](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=560s)** I would also, as a part of this, do a risk assessment of either option. You know, do you want your engineers debugging business logic, or do you want them up at two AM trying to figure out why OAuth isn't working right?

**[09:32](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=572s)** As a part of this decision, if you go the managed platform route, I would evaluate the breadth of connectors that the, uh, offering connects to. You know, are you pulling data from Salesforce and Databricks and Snowflake?

**[09:44](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=584s)** Is that gonna come out of the box, or do you have to build that?

**[09:48](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=588s)** Is permissioning built in? Is it compliant? Does it come with audit trails? Is observability built in? Are evals built in, or is that another vendor that you're going to have to go now pay for?

**[10:00](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=600s)** And I think overall, on the build versus buy decision, I would think about the token costs, the infrastructure costs, and the engineering costs that come into play for building or buying.

**[10:13](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=613s)** On observability, this is how we think about it at Retool for agents. It's important overall, I would say, with whatever platform you go with to understand token usage, estimated costs, and runtime information for your agent.

**[10:26](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=626s)** And with whatever platform you choose, you should also be able to dial into any specific agent and agent run to make sure that your fleet of agents is doing what you would expect it to.

**[10:41](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=641s)** So looking ahead, there's an analogy here, I would say, to how businesses today think about building versus buying software. Stripe, for example, is always going to have its core billing logic and its critical user-facing apps built by hand.

**[10:57](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=657s)** But Stripe uses external platforms for that long tail of software. And I would expect the same for agents. I would expect businesses, as time goes on, to have a few hand-built agents, purpose-built for certain use cases, and then a long tail for business use cases hosted on some kind of platform.

**[11:16](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=676s)** To look again at Stripe, they use React for much of their critical customer-facing software, and they use Retool for much of their internal tooling.

**[11:25](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=685s)** Or you could say, look at Cursor. Cursor would never use a managed platform for their core product. You know, this is their core product that we're talking about. It would be slow to use a different provider.

**[11:35](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=695s)** They wouldn't own it. They really need as much control as possible, and they have a lot of really smart engineers kind of poring over every edge of that thing.

**[11:42](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=702s)** But you could imagine that as Cursor, the company grows, which they are, they may eventually be dealing with a high volume of, say, fighting chargebacks against their billing provider, uh, many customer support requests.

**[11:55](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=715s)** I could imagine Cursor, their company, moving towards using an agent platform as they get quite large.

**[12:03](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=723s)** I've been working with closely with customers like AWS on initiatives to automate mundane business processes with AI, and I've, I've really seen the impact here. Another Retool customer, ClickUp, built their AI tooling on Retool.

**[12:15](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=735s)** They saved over $200,000 in vendor costs and hundreds of thousands of dollars on additional headcount.

**[12:21](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=741s)** Descript estimated that they're saving hundreds of hours of work weekly with the 50 apps they built. And in fact, we recently announced at Retool on the topic of work automation that our customers have automated over 100 million hours of work to date.

**[12:36](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=756s)** By doing this, we're freeing human potential for more creative and strategic endeavors. You know, people thought the printing press was gonna lead to the decline of traditional knowledge, and in fact, it democratized the access of information.

**[12:48](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=768s)** And I really do think that AI and agents are going to enable businesses to enhance the capabilities of their people and of their teams, and this is just gonna unlock limitless potential, and I would say overall, just increase the GDP of the world.

**[13:05](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=785s)** Last week, Mary Meeker's AI Trends Report came out, and it was reported that inference cost is dropping dramatically. From 2022 to 2024, cost per token dropped 99.7%. And spend is huge, as we saw with Anthropic's, uh, three X-ing their annualized revenue in five months and OpenAI's $12 billion by the end of this year, while the marginal cost,

**[13:30](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=810s)** as we can see here, is completely bottoming out.

**[13:33](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=813s)** For example, at Retool, for our cheapest agent, we charge $3 an hour. You can imagine that cost is going to keep dropping.

**[13:40](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=820s)** The Meeker report also showed that Google searches for AI agents 11X'd in the last 16 months, so you can expect to keep hearing about agents. So in closing, I would say the question isn't, what is the single golden ticket way to put everything in my business on autopilot?

**[13:56](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=836s)** It's, where can I help my engineers create the most leverage, and what's the right tool for the job? Thank you. [audience applauding]

**[14:08](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=848s)** I think we have two, three minutes for questions.

**[14:16](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=856s)** Yeah.

**[14:18](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=858s)** Uh, first of all, thank you for the talk.

**[14:20](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=860s)** Yeah.

**[14:20](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=860s)** Uh, it was really good. Um, I was curious, like this essentially paradigm of, uh, for core, like, for core business logic, uh, build your own tools, uh, whereas, you know, for more ancillary stuff, look to things like Retool Agents.

**[14:34](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=874s)** Was this like a philosophy that you guys had, uh, basically figured out, like, while working on this stuff internally to Retool? And if so, like, what's an example of, like, Retool's core internal logic that they wanna build themselves, and what's something that they might look to use their own product for, their own agent for?

**[14:52](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=892s)** Mm. That's a really good question. I think, like, this is, like, generally a, a philosophy at Retool we have just, you know, uh, we, we build a lot of our own internal software on, on Retool.

**[15:01](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=901s)** Of course, we're, like, dogfooding as much as we can. Um,

**[15:05](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=905s)** in terms of your second question, I would say it's a great question. Agents released last week, like I said, so we're building as much as we can on it.

**[15:12](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=912s)** I w- I think it remains to be seen what we'll do on the platform and what we'll build by hand. I think just our philosophy is to do as much as we possibly can using our own platform, and if we can't do something, then we should go figure out why and go build it.

**[15:24](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=924s)** And so I think for us specifically, I would say we're just gonna use the platform itself for everything we possibly can.

**[15:31](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=931s)** Thanks for the question.

**[15:34](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=934s)** Hey, Donald. Lance from IOX-A.

**[15:36](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=936s)** Hey.

**[15:36](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=936s)** So we build, uh, applications for government and NGO and stuff, and I'm curious about your AI agents. Do you allow your on-prem, uh, offering to include the AI agents as well?

**[15:47](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=947s)** We do. We do. We, uh... So we launch cloud only, but on-prem support is coming in the next, like, week or two, maybe three. Um, so yes, it is definitely gonna be supported on-prem, and also eventually for our air ga- air, excuse me, air-gapped customers as well.

**[16:01](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=961s)** Awesome. Thanks.

**[16:01](https://www.youtube.com/watch?v=Lqq_LcBaJCc&t=961s)** Thank you. Any other questions? Cool. Well, thank you everyone. [audience applauding] [upbeat music]
