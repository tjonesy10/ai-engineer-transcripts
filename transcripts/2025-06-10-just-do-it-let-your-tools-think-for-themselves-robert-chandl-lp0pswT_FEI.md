---
title: "Just do it. (let your tools think for themselves) - Robert Chandler"
video_id: "lp0pswT_FEI"
url: "https://www.youtube.com/watch?v=lp0pswT_FEI"
upload_date: "2025-06-10"
date_precision: "exact"
duration: "6:50"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1363
---

# Just do it. (let your tools think for themselves) - Robert Chandler

[Watch on YouTube](https://www.youtube.com/watch?v=lp0pswT_FEI) · uploaded 2025-06-10 · 6:50 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/lp0pswT_FEI-just-do-it-let-your-tools-think))

## Transcript

**[00:00](https://www.youtube.com/watch?v=lp0pswT_FEI&t=0s)** Hi, I'm Robert. I'm the co-founder and CTO at Wordware, and at Wordware, I've personally helped hundreds of teams build reliable AI agents. I'm here to share a few of the insights that we got, especially when it comes to tools.

**[00:12](https://www.youtube.com/watch?v=lp0pswT_FEI&t=12s)** Um, really agentic MCPs, giving your tools time to think. Before I worked on, uh, LLMs and agents, I used to work on self-driving cars and really, you know, building highly reliable systems is in my blood.

**[00:26](https://www.youtube.com/watch?v=lp0pswT_FEI&t=26s)** So, uh, yeah, here we go. The promise of agents are automated systems that can take action in the real world on your behalf. They have all the context they need about you and your team, and they have the ability to actually interact with the tools you use and output kind of data where you need it.

**[00:42](https://www.youtube.com/watch?v=lp0pswT_FEI&t=42s)** Unfortunately, most of the time, they don't really work. They're often slow, expensive, and unreliable. Um, I remember an example when MCP first came out, and we hooked up Slack, and it spent a bunch of time...

**[00:56](https://www.youtube.com/watch?v=lp0pswT_FEI&t=56s)** You know, I just wanted to send a Slack message to Philip being like, "Hey, I'm using MCP. It's super cool." Um, unfortunately, it then, like, listed all the users in the Slack channel, got confused, tried listing all the channels, tried sending a message, actually finally found Philip.

**[01:09](https://www.youtube.com/watch?v=lp0pswT_FEI&t=69s)** Uh, it ended up resorting to sending a message in the general channel being like, "Hey, could someone tell Philip MCP is awesome?" Um, which I thought was kind of amusing, but also really not what I wanted as a user.

**[01:20](https://www.youtube.com/watch?v=lp0pswT_FEI&t=80s)** It also took about five minutes to do that. Um, and the real problem is that these MCPs are often low-level wrappers around these APIs that were not designed for language models.

**[01:29](https://www.youtube.com/watch?v=lp0pswT_FEI&t=89s)** You know, you get these messy responses that have huge blobs of JSON, which are great for, like, deterministic state machines, but kind of suck in a kind of context pollution for agents.

**[01:41](https://www.youtube.com/watch?v=lp0pswT_FEI&t=101s)** You get tools that are these tiny scope. You know, most of the MCP tools are just a wrapper around a function, and functions were designed for the programmatic world where you want to compose a lot of these, uh, tasks together into, like, s-sequences of function calls.

**[01:55](https://www.youtube.com/watch?v=lp0pswT_FEI&t=115s)** That's really hard for an LLM to continue reasoning over multiple calls and, like, polluting their context with all different outputs. It's also a problem when you've got multi-call pagination, you know, when the API responds, and you need to kind of loop over the results until you get the data you're looking for.

**[02:10](https://www.youtube.com/watch?v=lp0pswT_FEI&t=130s)** This really pollutes the context window, but it also means that the LLM has to reason over more and more, uh, longer chains of, of requests. Authentication's a pain. You know, it's got a little bit easier with these hosted MCPs, but still, a lot of the time, you need to have your own API keys.

**[02:26](https://www.youtube.com/watch?v=lp0pswT_FEI&t=146s)** You need to be, like, m-modifying... like, creating bots and things. Um, I'm sure that will go away over the next few months, but right now, it's a bit of a pain.

**[02:33](https://www.youtube.com/watch?v=lp0pswT_FEI&t=153s)** And, uh, yeah, just in general, the agents struggle when there's many tools or kind of sequences of tools to perform. Um, it's really hard. You know, every tool you add adds more noise to the context window, a lot of instructions.

**[02:45](https://www.youtube.com/watch?v=lp0pswT_FEI&t=165s)** Even just adding a Slack MCP adds eight different tools. If you add Notion, you add another, like, 20 different tools. Um, and those two together are sort of... you can do a lot, but it's not, like, the be-all, end-all of automation.

**[02:57](https://www.youtube.com/watch?v=lp0pswT_FEI&t=177s)** So how do we solve this? Well, in my opinion, we add more agency to the tools. Rather than making these tools very small, um, think a bit like, you know, a T-Rex holding a little tiny spanner, um, uh, or like Inspector Gadget with, like, 1,000 different tools.

**[03:13](https://www.youtube.com/watch?v=lp0pswT_FEI&t=193s)** Think of it a bit more like a team of Avengers where, you know, you've got specialized people for different tasks. You know, you've got the Hulk to smash. You've got, uh, the Hawkeye to fire the arrow off and, uh, really do high-precision tasks.

**[03:29](https://www.youtube.com/watch?v=lp0pswT_FEI&t=209s)** Um, and you know, obviously, we all love Iron Man. He's the best, and he's just pretty good at a lot of things. Um, maybe that's the main agent. Who knows?

**[03:36](https://www.youtube.com/watch?v=lp0pswT_FEI&t=216s)** I'm not sure where this analogy is going, but I'm sure it's an entertaining one. Uh, [chuckles] but really, what we wanna do is blur the line between what's a tool and what's an agent.

**[03:44](https://www.youtube.com/watch?v=lp0pswT_FEI&t=224s)** Um, when is an agent just a tool for another agent? And, you know, give tidy, simple natural language APIs to these agents such that they get reliable, reusable, high-quality outputs.

**[03:57](https://www.youtube.com/watch?v=lp0pswT_FEI&t=237s)** What I'm gonna do is I'm gonna demonstrate Wordware's new MCP Toolbox, and this allows you to build, uh, agentic MCPs. You can turn your Wordware workflows into tools for your agents.

**[04:09](https://www.youtube.com/watch?v=lp0pswT_FEI&t=249s)** Um, and so I'm just gonna grab one from the landing page as an example. Um, and I'm picking this kind of, uh, competitor analysis because, um, that's a, a flow that requires quite a lot of taste, quite a lot of reasoning, and also integration into both Twitter and Notion.

**[04:25](https://www.youtube.com/watch?v=lp0pswT_FEI&t=265s)** Um, rather than, you know, finding a Twitter MCP, um, I just use the kind of Twitter scrape tool built into Wordware, and then I've described what I really want from my competitor analysis.

**[04:35](https://www.youtube.com/watch?v=lp0pswT_FEI&t=275s)** It's not just a generic whatever the LLM thinks. Um, it's kind of gone into detail about what I care about, and I could add even more details about my company and try and work out, you know, where do we, where do we differ.

**[04:46](https://www.youtube.com/watch?v=lp0pswT_FEI&t=286s)** It then creates this analysis, writes the output to Notion, and then returns the URL in the output. And so, uh, I can easily do this. I can go to this mcp.beta.wordware.ai.

**[04:56](https://www.youtube.com/watch?v=lp0pswT_FEI&t=296s)** So, um, still in the early days, but, um, yeah, we are rolling this out beyond beta fairly soon. And, uh, here's a toolbox I created earlier. I just added the competitor analysis after publishing this app earlier.

**[05:09](https://www.youtube.com/watch?v=lp0pswT_FEI&t=309s)** I connect that to Claude, and now I can, uh, use this tool inside my Claude. And what's nice about Wordware is you can add multiple tools into this toolbox.

**[05:19](https://www.youtube.com/watch?v=lp0pswT_FEI&t=319s)** So you can have a bunch of different tools that are grouped together that are all related or entirely disparate. But you can switch on and off different toolboxes for different tasks.

**[05:27](https://www.youtube.com/watch?v=lp0pswT_FEI&t=327s)** But maybe let's do something like create a competitor analysis for Anthropic AI. I hit this, and now you can see it's going to use the Wordware tool. I can allow it once or can allow it always.

**[05:39](https://www.youtube.com/watch?v=lp0pswT_FEI&t=339s)** You know, there's nothing too bad that can go wrong here, so I'm just gonna let it go. And now it's gonna perform this competitor analysis.

**[05:49](https://www.youtube.com/watch?v=lp0pswT_FEI&t=349s)** Here's one I made earlier. Cool. So now that's done. I can grab the link to the Notion page on the competitor analysis, open that up, and we'll see a nicely formatted summary based on all the tweets from Anthropic.

**[06:04](https://www.youtube.com/watch?v=lp0pswT_FEI&t=364s)** And we can see they care a lot about how they're tweeting, and so we can learn from their style. Um, and it's all in my Notion page, nicely formatted, um, and exactly where I'd want to find it again, so it's not just lost in the chats.

**[06:16](https://www.youtube.com/watch?v=lp0pswT_FEI&t=376s)** So pretty exciting. We managed to build a highly reliable, highly repeatable, and highly aligned tool that allows our generic agent to be very specific and very, uh, powerful for doing that task that we wanted it to do.

**[06:28](https://www.youtube.com/watch?v=lp0pswT_FEI&t=388s)** And so we've really blurred the line between what's an agent and what's a tool and allowed our agent to offload tasks to something that's more powerful. Exactly how, you know, we do this already in teams, and you have specialized people, you know, whether it's the Avengers or your team in a company.

**[06:42](https://www.youtube.com/watch?v=lp0pswT_FEI&t=402s)** You can use Wordware Toolbox to build these flows. You can use anything to build agentic MCPs. We hope you follow this pattern and give your tools time to think.
