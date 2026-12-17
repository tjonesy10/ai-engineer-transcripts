---
title: "What's new from Anthropic and what's next: Alex Albert"
video_id: "EuC1GWhQdKE"
url: "https://www.youtube.com/watch?v=EuC1GWhQdKE"
upload_date: "2024-08-05"
date_precision: "exact"
duration: "13:38"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2230
---

# What's new from Anthropic and what's next: Alex Albert

[Watch on YouTube](https://www.youtube.com/watch?v=EuC1GWhQdKE) · uploaded 2024-08-05 · 13:38 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/EuC1GWhQdKE-whats-new-from-anthropic-whats-next))

## Transcript

**[00:00](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=0s)** [upbeat music] Morning, everyone. Good morning.

**[00:17](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=17s)** So today, I want to start with a, uh, a little story. Um, a short history lesson, if you will. So, you know, sit back, get comfortable. Uh, I'm gonna take us back to the year 1882.

**[00:31](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=31s)** It's the dawn of the electrical revolution, really. The world's first commercial power plant just opened up.

**[00:38](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=38s)** Electricity, this amazing new force, is all the rage in the manufacturing industry.

**[00:44](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=44s)** People are claiming that it's gonna change everything.

**[00:47](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=47s)** And yet, something very interesting happened around this time,

**[00:52](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=52s)** or rather, it didn't happen. You see, despite electricity's obvious superiority in comparison to the traditional techniques at the time, like steam engines, it didn't immediately improve manufacturing productivity.

**[01:06](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=66s)** Why? Well, because factory owners were simply trying to replace their old technology with this new technology into an outdated paradigm.

**[01:17](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=77s)** Let's picture a typical factory at the time. So we have a huge coal-fired steam engine on one end, and we have a network of transmission lines running across the top, all driving hundreds of machines locked in the same rhythm.

**[01:29](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=89s)** These legacy steam-powered factories were incredibly inefficient. You know, if one station needed power, all of a sudden you had to turn on that entire steam engine and it had to power all of them.

**[01:39](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=99s)** Factory layouts were dictated by the limitations of the transmission lines, not by what was best for the process or for the workers.

**[01:48](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=108s)** When electricity arrived, many factory owners simply swapped out the steam engine for an electric one. And sure, you know, they added some lights and, you know, workers didn't have to toil next to a coal-fired furnace all day, but the fundamental limitations of the factory remained.

**[02:05](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=125s)** So this real electrical revolution, well, it didn't actually come until we imagined factories from the ground up with electricity at its core.

**[02:16](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=136s)** Factories started to become flexible and adaptable. They allowed for smaller, specialized tools. Workers could bring their tools to the items instead of having to lug the items back to their workstations.

**[02:29](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=149s)** The entire manufacturing process became more efficient, more humane, and more productive.

**[02:35](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=155s)** Now let's fast-forward 140-something years to today, and you can see that we find ourselves at a similar point in regards to AI and LLMs. Enterprises, startups, developers are all building and integrating LLMs into their products, but often they're just tacking it onto their existing product surface, adding a few star icon buttons in the top left corner and

**[02:56](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=176s)** calling it a day. And this is not the first time we've seen this in Silicon Valley. [clears throat] Let's think back to when mobile first emerged, right? Companies simply tried to just shrink down their website and put it on a phone.

**[03:11](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=191s)** It wasn't until we redesigned apps from the ground up with the unique capabilities of mobile, like always-on camera and GPS, that we actually began to see true innovation in the space and adoption.

**[03:24](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=204s)** This is when the Snapchats and the Ubers of the world started to emerge.

**[03:29](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=209s)** So just as companies-- And s- just as factories went through their, you know, replace steam engines with electric one phase, and tech companies went through their just hire a couple mobile web dev people phase, we're now in our magic star icon phase with respect to AI.

**[03:46](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=226s)** And, uh, yeah, it's funny, but the thing is you can't blame any of the companies or developers that are actually trying to do this right now, right? Like, all of us are trying to do this, but in many ways we're just still so early.

**[03:58](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=238s)** LLMs are non-deterministic. They're hard to build on. They're completely different than what most developers are used to using.

**[04:05](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=245s)** Reliability is still an issue. Prompts still take rounds and rounds of optimization.

**[04:12](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=252s)** And we've also just started to scratch the surface of potential product opportunities. So far, not much has really stuck beyond just the text box.

**[04:21](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=261s)** We've been missing something, something that's a little hard to put a finger on. But just last week, I think we scratched the surface of a potential new product feature that we can build.

**[04:33](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=273s)** As some of you may have heard, last Thursday we released our new model, Claude 3.5 Sonnet.

**[04:39](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=279s)** 3.5 Sonnet is the first model that we released in the new Claude 3.5 family. It's only the middle model, and yet it is better than our last best model, Claude 3 Opus.

**[04:51](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=291s)** In my opinion, Claude 3.5 Sonnet is one of the best models in the world right now, and the benchmarks seem to back it up.

**[04:59](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=299s)** MMLU, HumanEval, GPQA, tool use, all the common characters here. It's top of its class in many regards in these academic lab-type environments, but what I am most excited for is how it actually does in the real world.

**[05:14](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=314s)** The model is particularly strong in RAG use cases, thanks to its 200K context. It also has near-perfect recall over that entire context as well. On coding tasks, 3.5 Sonnet seems to grasp debugging problems better.

**[05:28](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=328s)** It's not getting stuck in those same loops as much as previous models.

**[05:33](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=333s)** One of the best methods that we've found for actually measuring more complicated chains of reasoning is pull requests. They have a defined task, they usually take a few steps to solve, and the model's able to iteratively write and test its way to a solution.

**[05:48](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=348s)** In our own internal pull request evals, we're seeing that Claude 3.5 Sonnet scores a sixty-four percent. And to put that number in comparison, Claude 3 Opus only scored a thirty-eight percent.

**[06:00](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=360s)** 3.5 Sonnet also has state-of-the-art vision abilities. It shows considerable improvement over 3 Opus in basically every benchmark that we tested it on.

**[06:10](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=370s)** Things like table transcriptions and OCR are a breeze now. Passed this table in a s- uh, 3.5 Sonnet and basically replicated it perfectly in markdown. Um, probably can't read all those numbers, but trust me, I, I double-checked them to make sure they're all right.

**[06:25](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=385s)** Uh, vision capabilities were actually what amazed me the most when I started playing around with this model. It feels like we are really on the cutting edge of unlocking so many more use cases.

**[06:36](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=396s)** And, you know, as you're hearing me say all this, you might be thinking, "Well, that's great, Alex, but, I mean, it doesn't mean anything if I can't actually use the model."

**[06:42](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=402s)** And you're right, and we heard you, and that's why 3.5 Sonnet is available on our API, AWS Bedrock, and Vertex AI.

**[06:51](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=411s)** We understand that developers want choice when they're building, and we want Claude to be available wherever you are.

**[06:59](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=419s)** In terms of pricing, 3.5 Sonnet is five times cheaper than 3 Opus. It's only $3 per million input tokens and $15 per million output tokens.

**[07:10](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=430s)** 3.5 Sonnet's combo of speed, intelligence, and low cost makes it much more economical to use and embed in your apps than 3 Opus.

**[07:20](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=440s)** But 3.5 Sonnet is not all that we've released in the past week. We also released a new product feature that I think is actually more inspiring to developers in terms of thinking about and building those AI products from the ground up.

**[07:32](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=452s)** It's called Artifacts. Artifacts separate the content that Claude produces from the actual chat dialogue itself.

**[07:40](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=460s)** This allows you to work collaboratively with Claude on things from essays to SVGs to React websites.

**[07:47](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=467s)** Artifacts become really powerful when you combine it with 3.5 Sonnet. Those coding skills plus that reasoning ability plus that strong visual acuity enables a new product experience that's really fun to use.

**[08:00](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=480s)** It's also a developer's best friend in that it allows you to quickly take screenshots and Figma diagrams and quickly turn it into code and components that you can actually just go use.

**[08:09](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=489s)** Uh, as you can see in this, I basically cloned our entire claude.ai chat layout in React just from a single screenshot.

**[08:19](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=499s)** And this feature has practically been hiding in plain sight now, uh, just waiting really to be discovered for over a year and a half. Maybe this tweet is right, and we really are early on this S-curve of production- productionizing LLMs, which I think is actually pretty inspiring.

**[08:37](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=517s)** And Artifacts is not the only AI feature that we launched recently. On Tuesday, we released Projects.

**[08:43](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=523s)** Projects enables dev teams to work and collaborate much more efficiently by grounding Claude's outputs in your own knowledge, whether it's style guides or code bases or transcripts or even your past work.

**[08:56](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=536s)** On our Claude team plan, you can even share these projects in your chats with all your teammates.

**[09:03](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=543s)** At Anthropic, our engineers now upload code repos and documentation that they use, and I've started to see people actually just share the chats and the artifacts instead of Google Docs or site documentation.

**[09:15](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=555s)** Projects is another great example of when you think from an LLM and an AI standpoint first, you can actually start to build product experiences that complement these technologies and don't feel like a simple add-on to what you already have.

**[09:29](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=569s)** So now that hopefully the creative product juices are flowing in everyone's minds, I want to dive a little bit into API improvements that we've rolled out recently and things that allow you to actually build this cool stuff.

**[09:41](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=581s)** I also wanna give a preview of what's coming next that will enable you to build even more.

**[09:47](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=587s)** So a month ago, we released our new Tool Use API. Tool Use allows you to give Claude custom client-side functions that it can then intelligently leverage.

**[09:57](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=597s)** Tool Use also enables things like consistent structured JSON output. With 3.5 Sonnet, I've actually started to see devs give Claude hundreds of tools at a time.

**[10:08](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=608s)** On the developer console front, we're also continuing to iterate. We added a prompt generator that uses Claude to write prompts for you based on a task description. So you can see in this video, we put in a task description, and then out comes a optimized prompt.

**[10:24](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=624s)** And then once that prompt is all done, you can actually just start editing it right in the workbench itself. You can see we've also added support for variables so you can edit prompt templates as well, test things like RAG use cases.

**[10:39](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=639s)** And finally, we're also working on a new evaluate feature, which is currently in console right now with a beta tag, uh, and we will plan to share more on this and continue i- to iterate on it very soon.

**[10:52](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=652s)** So what else is next? Um, well, there's, there's two things that I can share right now. First is that you can expect more models.

**[11:00](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=660s)** 3.5 Haiku and 3.5 Opus are coming later this year. With each model generation, we're looking to increase the intelligence, decrease the latency, and decrease the cost. The number one thing that I tell developers is to not forget to build with that in mind.

**[11:17](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=677s)** Models will become smarter, cheaper, and faster in orders of months, not years. When you're planning your product roadmap, be ambitious enough to build with the belief that new models may arrive during your development period.

**[11:31](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=691s)** We are also working on other areas of research like interpretability.

**[11:35](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=695s)** In one of our latest papers called Scaling Monosemanticity, we explained how we've been able to find features within models that activate for different topics. Once you identify a feature, you're able to clamp its value and turn it up or down to actually steer the model's outputs.

**[11:51](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=711s)** A few weeks ago, we showed claude.ai users how this worked through Golden Gate Claude, which was a version of Claude that had the Golden Gate Bridge feature turned up significantly.

**[12:03](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=723s)** Whoo! [laughs] Yeah, fan favorite. We currently have a few beta testers also experimenting with a steering API. Um, this allows developers to find and clamp features for sp- specific attributes and actually turn that dial up or down, which again allows you to control Claude's outputs in a, in addition to actually just prompting it.

**[12:23](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=743s)** We hope to be able to roll this out to more developers in the very near future as well.

**[12:28](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=748s)** Now, if anything in this talk has sparked any ideas, I wanna encourage you guys to just go out there and build and make quick prototypes as fast as you can to get that validation and that feedback loop started.

**[12:39](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=759s)** And for even more of an incentive, uh, we actually just launched another Build with Claude contest yesterday. Whoo. It runs until July 10th. The top three projects will each receive 10K in Anthropic API credits.

**[12:50](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=770s)** To see more details, just visit that link below. It's just at the top of our docs page as well, so you can find it there too. I'll leave that up for a second.

**[13:02](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=782s)** And finally, if you have any questions or you wanna hear more about just what we're thinking about, uh, I'll be at that AWS booth down the hall for the next few hours.

**[13:09](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=789s)** You can also find me on X/Twitter [REDACTED:username] with two underscores. Um, I do try to read all my DMs. I spend way too much time on that site. So feel free to, uh, ask questions there as well.

**[13:22](https://www.youtube.com/watch?v=EuC1GWhQdKE&t=802s)** And with that, I wanna say thank you guys very much and enjoy the, uh, last day of the summit. [upbeat music]
