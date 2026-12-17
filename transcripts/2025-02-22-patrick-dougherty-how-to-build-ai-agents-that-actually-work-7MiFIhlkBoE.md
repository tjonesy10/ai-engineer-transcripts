---
title: "Patrick Dougherty: How to Build AI Agents that Actually Work"
video_id: "7MiFIhlkBoE"
url: "https://www.youtube.com/watch?v=7MiFIhlkBoE"
upload_date: "2025-02-22"
date_precision: "exact"
duration: "17:44"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2785
---

# Patrick Dougherty: How to Build AI Agents that Actually Work

[Watch on YouTube](https://www.youtube.com/watch?v=7MiFIhlkBoE) · uploaded 2025-02-22 · 17:44 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/7MiFIhlkBoE-build-ai-agents-that-actually-work))

## Transcript

**[00:01](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=1s)** Hi, I'm Patrick. I was the co-founder and CTO of Rasgo, and two years ago, we decided to rip apart our entire product and rebuild it around AI agents. These are some of the lessons we learned.

**[00:16](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=16s)** First of all, let's start out with a definition, since a lot of people use the term agent but don't necessarily mean, mean the same thing that I do. For my definition, I came up with there's three specific criteria that it has to have to be considered an AI agent.

**[00:31](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=31s)** Number one, the agent needs to be able to take directions. These can be human or AI-provided, uh, but it should be one specific objective or overarching goal.

**[00:44](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=44s)** Two, it has to have access to call at least one tool and get a response back.

**[00:50](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=50s)** And three, it should be able to autonomously reason how and when to use its tools to accomplish that objective. What that means is it can't be a predefined sequence of this tool will run and then this next tool will run in a prompt chained type of setup.

**[01:08](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=68s)** It has to use autonomous reasoning in order to be called an AI agent.

**[01:15](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=75s)** One of the biggest lessons we learned in building agents was the necessity to focus on enabling the agent to think rather than be limited by what the underlying model knows.

**[01:28](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=88s)** So a lot of our tool calls were focused on retrieval. Rather than trying to do RAG, where we inserted contents into the system prompt, um, to, to guide the agent's actions, instead, we focused on discrete tool calls that allowed it to perform retrieval and get the relevant context into its, its context window while it was working.

**[01:52](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=112s)** The, uh, product that we built was enabling a AI agent to search and query your enterprise data in your data warehouse for you. And so one of the, a, a great way to kind of illustrate the, um, limitations of focusing on knowledge over reasoning is when it comes to writing a SQL query, uh, given some data.

**[02:16](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=136s)** So what we found frequently was that if you gave the agent a, a whole bunch of tables and all of the columns in those tables, it would fail to reason correctly about which one to use.

**[02:28](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=148s)** It would get overwhelmed by the number of tokens in the prompt and either choose the wrong one or just write a terrible query that didn't execute in the first place.

**[02:38](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=158s)** That's where we went to these more discrete, um, more simple, uh, building blocks of tool calls, such as search tables, get table detail, uh, or profile a column. The agent is then tasked with using those iteratively to find the right columns for the right query.

**[03:01](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=181s)** Similarly, we saw this play out as reasoning models, uh, have become recently introduced as well. So when you focus on reasoning, you give a reasoning model the ability to first attempt to find the data needed to answer a particular question, but then if it doesn't find it, it should be able to tell you that it didn't find

**[03:23](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=203s)** it, and you can take some action with that knowledge. What we've seen with GPT-4o, uh, prior to reasoning models coming out is that regardless of the ability or the underlying data being present for it to be able to answer a question, it is going to attempt to write that query anyway.

**[03:43](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=223s)** Let's walk through an example of this. So in this prompt, I'm providing 4o with a table schema that, uh, is pretty standard from Salesforce. So there's a table for accounts, contacts, and opportunities.

**[03:59](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=239s)** And these aren't all the columns in each of those tables. I'm just oversimplifying for representative purposes. At the bottom, I've asked GPT-4o a question, "Write a query to see how many of my customers churned in the last month."

**[04:12](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=252s)** What you'll see from GPT-4o is it is very incentivized to write a query, give me back SQL. It's not really stopping to think about, uh, is this query even possible to write in the first place.

**[04:28](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=268s)** So it makes some, uh, some assumptions, and then it just starts writing SQL. Its definition is really bad for, uh, calculating churn. Um, it's essentially just looking in the account table and assuming that, uh, there's a different type of account that's not customer that would somehow be updated when a customer churned.

**[04:52](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=292s)** Um, so I think this is very likely to lead an analyst to a totally wrong answer if they were to take this query and automatically run it. Um, but what you see is that it's not pushing back in any way.

**[05:03](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=303s)** It doesn't stop to say, "I, I should think about this and, and consider if this is even possible."

**[05:10](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=310s)** Okay, now let's flip over and see the same prompt run on, uh, o1. So this prompt is the exact same up top. We're providing the same schema and the same question.

**[05:21](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=321s)** o1 reasoned through, uh, the, the various aspects of this question, and it accurately concluded that there is no way, given the schema provided, to calculate the, uh, status of churned on an account.

**[05:41](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=341s)** And so that conclusion kind of shows the difference of giving the model the freedom to think and encouraging it to think and reason versus just, um, forcing it essentially to, to come up with a SQL query.

**[05:56](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=356s)** So that's one of the key lessons that, that we learned in kind of building and, uh, deploying agents that were useful for enterprises.

**[06:06](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=366s)** As part of this, there was a huge need to iterate on what I would call the ACI. I believe this was a, um, this was a paper that was published that kind of coined this term, uh, Agent-Computer Interface.

**[06:18](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=378s)** And it's really referring to the exact syntax and structure of tool calls, both what goes into the tool call and then the content and format of the response from the, you know, API or, or Python code maybe that would handle and execute that tool call.

**[06:36](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=396s)** So what we learned is really small tweaks to the Agent-Computer Interface can have a massive impact on the accuracy and performance of your agent. And you will feel when you're making these tweaks like they are so trivial, it makes no sense that they would have any bearing on your agent's performance.

**[06:54](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=414s)** Um, however, I'm, I'm telling you that this is actually one of the best ways you can spend your time when you're trying to get your agent working consistently. A couple of specific examples.

**[07:05](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=425s)** So number one, one of the things that we found was that the format of the response, depending on the model, was consumed better or worse, likely correlating to the underlying training data potentially of the model.

**[07:21](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=441s)** So specifically when working with GPT-4o, we transitioned from responding with these search result payloads. Initially, they were formatted as Markdown, and we were seeing examples where the agent would look at that response that it got back from the tool call and tell us that a column did not exist when you could see the column within the, uh,

**[07:44](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=464s)** context, you know, passed back in the tool result. These were long context tool results oftentimes. Some of our customers had five hundred or a thousand column tables in their data warehouse.

**[07:54](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=474s)** So it was understandable if you're getting, you know, thirty thousand tokens back that there might be some challenges there. But we felt like to consistently be completely blind to it, um, there had to be a way to improve this.

**[08:07](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=487s)** So we tested different formats. We ultimately learned that just switching the formatting of the response from Markdown to JSON, having that semi-structured, uh, payload and response immediately solved this problem for, for GPT-4o.

**[08:21](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=501s)** However, we learned later on that for Claude, it was really important to provide XML back to the model, uh, and not Mark-- uh, not JSON. So again, depending on the model you're using and the specific, uh, function arguments and then responses that you're, you're providing from those tools, it can really impact your agent's performance.

**[08:46](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=526s)** Think of the model as your brain when you're building an agent. Uh, the model is performing the, the thinking capabilities, and if the model sucks, then your users aren't gonna be happy because they're going to see some of the obvious logical fallacies that the agent will make.

**[09:03](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=543s)** Um, so I think what's, what's critical there is even if some of your tasks need to run on a cheaper model, like some of your tool calls or, or some of the, uh, sub-prompts that, that might be triggered by your agent, it's really important that the actual model making the determination of which tool call to make next

**[09:22](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=562s)** based on what has happened up to that point is, uh, a generally intelligent model. Um, I would say Claude 3.5 Sonnet's still probably my favorite for this, even beyond the reasoning models, because it does a really, a really nice balance between speed, cost, and making a good decision, uh, based on what it's learned so far.

**[09:45](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=585s)** Another thing, we talked about GPT-4o over o1 and how 4o is, is incentivized to make an effort even if the task is impossible. One thing you can learn, though, by observing the failure modes of agents running with a certain model is oftentimes the way it hallucinates tells you what the model expects in a tool call, for instance.

**[10:08](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=608s)** So if you see it consistently ignoring your JSON Schema for a tool call and providing an argument in a different format, that should be an indicator to you that the agent is telling you how it thinks, how it thinks the tool call should be defined.

**[10:25](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=625s)** And if you can change it to match that expected format, you're going to generally improve agent performance because it's going to be closer to the training data and the instinct that the model has natively versus you trying to force it into doing something else.

**[10:45](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=645s)** Another lesson we learned was that fine-tuning models was a waste of time. Uh, I think this is generally accepted now, but there's still a little bit of work happening on building agents with fine-tuned models.

**[10:58](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=658s)** If you buy the premise that we're focusing on reasoning over inherent knowledge of the model, then it's logical to say that fine-tuning does not really improve reasoning. Actually, in our, uh, experience, it actually decreased reasoning in a lot of cases because it effectively overfit or over-tuned the model to do a specific sequence of tasks each time

**[11:23](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=683s)** rather than stopping and thinking, uh, if it, you know, was, was making the right decision. So I would really spend your time, uh, focusing on that ACI iteration rather than trying to build a fine-tuned model to run your agent on.

**[11:42](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=702s)** Another question that we got frequently from customers, users, and others was, uh, "Hey, what abstraction are you using? Which framework are you building on?" And for two reasons, we did not end up using an abstraction.

**[11:57](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=717s)** Number one was simple. When we started building this two years ago, none of the abstraction libraries like a LangGraph or a CrewAI were publicly available yet. So we didn't even have a choice really.

**[12:07](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=727s)** We were just kind of basing some of our research off of Auto-GPT at the time. But the second reason is that even as those frameworks started to become more popular, we continued to evaluate, uh, transferring some of our code to them.

**[12:20](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=740s)** The problem was there's huge blockers and considerations when you want to go to production with an, with an agent running on one of these frameworks. Uh, one of the key things for us as an example was the ability for an end user security credentials to cascade down to the agent they were talking to.

**[12:41](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=761s)** So think about, uh, if, if a human is trying to use an agent to query their Snowflake account, they may have very granular permissions within that Snowflake account of, of what they specifically are allowed to see, uh, in the underlying data.

**[12:56](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=776s)** We needed our agent to be able to run with that user's permissions using an OAuth integration, and that was something that made some-- uh, an approach like LangGraph extremely difficult to build and scale because we needed to, uh, essentially manage the authentication process and the underlying, um, service keys and tokens, uh, within our code base, not within

**[13:20](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=800s)** a third-party framework. So the lesson I think to take away from that is think about what your end goal is first before you get too dependent on one of these frameworks.

**[13:30](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=810s)** There is not too much code that you have to write to build an agent or even a multi-agent system. If you're in prototype mode, then sure, use an abstraction, speed yourself up, validate something as quickly as possible.

**[13:44](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=824s)** But if your goal at the end is production, you'll likely regret being too dependent on a third-party library.

**[13:55](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=835s)** One of the other philosophical conclusions we made is ultimately your agent's not your moat, meaning the

**[14:03](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=843s)** system prompts, a lot of people were really careful not to share those, uh, early on, you know, as, as people were building agents, acting like there was a lot of IP in there.

**[14:12](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=852s)** I don't believe that's true. I think what really is, uh, the most valuable thing you can do is the-- set up the ecosystem around your agent, including the user experience of how your user interacts with your agent, and then also the connections and the security protocols that your agent has to follow in doing its work.

**[14:32](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=872s)** That is the most time-consuming part of building a production quality agent into a product, and that is ultimately going to be your moat inasmuch as we can even have moats these days with how quickly this stuff is moving.

**[14:50](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=890s)** Last but not least, one of the key lessons that we learned more recently was about designing and executing on multi-agent systems. So about a year into our process of transitioning to an agent-based product, um, as our customers were getting comfortable with single agents, we introduced a multi-agent concept.

**[15:08](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=908s)** And these are some of the key lessons we learned when doing that that really stuck with us and I think have continued to be highly resonant when you're designing agents in a product.

**[15:19](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=919s)** Number one was the need to implement a manager agent within a hierarchy. The reason for that is that we found the, the manager agent would own the final outcome but could delegate subtasks to specific worker agents that would have more context in their instructions and more specific tool calls to accomplish those tasks.

**[15:42](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=942s)** Whereas if you gave all of that information to a single manager agent, it could become overwhelmed. It might, uh, make bad decisions, go down bad, bad paths.

**[15:52](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=952s)** Uh, we also learned that the, um, number of agents working together, there's almost a two pizza rule, kind of similar to how Jeff Bezos would design teams early on at Amazon, that applies here.

**[16:04](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=964s)** So we found that if you could limit yourself to about between five and eight agents working together, then that was typically a task that could be accomplished well by a, a multi-agent team.

**[16:17](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=977s)** I've seen and, and prototyped some systems where you might have twenty-five or fifty agents working together, and really what happens is you, you strongly decrease the likelihood that the actual outcome ever gets accomplished because you're likely to trigger infinite loops or go down paths that, uh, you don't return from.

**[16:38](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=998s)** Incentivization is the number one way to set these things up. So the goal should not be to force your worker agents through a discrete set of steps, but rather to incentivize your manager agent, meaning describe and, uh, quote-unquote reward it with, uh, accomplishing the overall objective and relying on it to manage the underlying worker

**[17:03](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=1023s)** agents and make sure that they, uh, their output is valuable and that it can be used, um, within the context of achieving that broader outcome.

**[17:15](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=1035s)** I wrote more about the, um, designing effective multi-agent teams on my blog at asteraap.com. Uh, this is the, the blog post. So I go into a little more detail about these principles and some other thoughts as well.

**[17:31](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=1051s)** Thanks so much for your time and hope you enjoyed, uh, learning all of the mistakes that I've made the last couple years in designing agent systems and multi-agent systems.

**[17:41](https://www.youtube.com/watch?v=7MiFIhlkBoE&t=1061s)** I hope you can avoid them and that it saves you some time.
