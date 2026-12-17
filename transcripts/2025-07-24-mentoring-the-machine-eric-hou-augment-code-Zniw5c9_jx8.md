---
title: "Mentoring the Machine — Eric Hou, Augment Code"
video_id: "Zniw5c9_jx8"
url: "https://www.youtube.com/watch?v=Zniw5c9_jx8"
upload_date: "2025-07-24"
date_precision: "exact"
duration: "19:06"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3170
---

# Mentoring the Machine — Eric Hou, Augment Code

[Watch on YouTube](https://www.youtube.com/watch?v=Zniw5c9_jx8) · uploaded 2025-07-24 · 19:06 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Zniw5c9_jx8-mentoring-machine))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=0s)** [on-hold music] My name is Eric, member of technical staff at Augment Code, and today's talk is about mentoring the machine.

**[00:20](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=20s)** Uh, now, the talk today is a personal story, uh, a glimpse into how we at Augment use AI to build production-grade software and how that's changed how we operate both as a team and as a business.

**[00:33](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=33s)** So at Augment, we build for real software engineering at scale in production. Before Augment, I spent six years building products and standards for the automotive industry, uh, and my peers and I have created and maintained systems that tens of thousands of engir- engineers have touched, where not one person fully understands even how five percent of the system

**[00:50](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=50s)** works. So we kind of understand the get your hands dirty kind of work we as engineers have to do sometimes. Now, that's why we have all the line items that you would expect, but are kind of shockingly rare in today's vibe coded world.

**[01:02](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=62s)** Uh, if you wanted to learn more, uh, please come visit our booth or visit us at augmentcode.com. Now, let me walk you through our journey, which is broken into four sections.

**[01:13](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=73s)** The first two go through my personal journey as an engineer at Augment and how I, as well as other engineers, learned to use agents most effectively. And the second two discuss the gaps that most organizations, and even our own, face when trying to adopt agentic AI, and how we can address those gaps to solve both our current

**[01:30](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=90s)** problems and unlock new opportunities in our businesses.

**[01:34](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=94s)** So without further ado, let's dive into my own journey to realization, which actually happened a few months ago as we were first rolling out the Augment agent. So picture this.

**[01:44](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=104s)** It's Tuesday morning. Uh, for me, it's about to be one of those days. You're all probably gonna recognize this day. In fact, most of you have probably lived it many times.

**[01:54](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=114s)** But at the moment for me, just another Tuesday. Now, it's nine AM. I'm behind on a critical design system component that was supposed to merge last Friday. The design team's waiting.

**[02:04](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=124s)** Downstream teams are waiting. I'm feeling the pressure, but I'm determined to knock it out. So clear calendar, cup of coffee in hand, and my fingers are just hitting the keyboard.

**[02:13](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=133s)** Nine thirty AM, my phone buzzes, staging emergency. Uh, the main API endpoint is completely broken. There's a request format mismatch between our client and server, uh, blocking all QA testing and blocking deployments.

**[02:27](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=147s)** So [chuckles] the primary's on vacation at this point, I'm the service secondary, and I'm responsible for the on-call process and seeing that through. So my carefully planned day just [fingers snapping] evaporated like that.

**[02:39](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=159s)** Ten fifteen, I'm starting to wrap up some service log exploration, and the new hire engineer that I'm mentoring Slacks me, "Hey, when you have a minute, can you help me understand how our extension system works?

**[02:50](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=170s)** I'm stuck." Now, if you've been an engineer before, we-- you know, you've been here. That sinking feeling when your day derails, you're pulled in three different directions, you go home feeling like you've accomplished nothing, even though you've worked for twelve hours.

**[03:04](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=184s)** And you know that when you wake up the next morning, the on-call remediation is gonna put another week or two of work on your plate.

**[03:12](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=192s)** And if that scenario felt familiar, you're not alone. This is not just your team, not just your company or bad luck. Every single interruption costs us twenty-three minutes of recovery time.

**[03:23](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=203s)** And as an industry, we're spending two-thirds of our time maintaining code instead of building new features. That translates to three hundred billion dollars annually spent on context switching and firefighting.

**[03:36](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=216s)** So we've normalized this chaos, and we've accepted that days like this are just part of being an engineer.

**[03:43](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=223s)** Of course, this is an AI, you know, conference, so what if I told you it didn't need to be that way? In fact, what if I told you it already isn't?

**[03:52](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=232s)** I'm gonna show you exactly how. So let's see if I can bring this over.

**[04:01](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=241s)** Uh, this is our product, the Augment Extension. It's got everything you like in your favorite AI coding assistants and more, but today we're-- oh, today we're focusing on the agent.

**[04:13](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=253s)** Uh, now, uh, here what we have is, uh, I want the agent to take on a personality. I want it to go ahead and talk to me about, uh, you know, the AI World Fair, the energy and excitement, uh, of San Francisco.

**[04:30](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=270s)** And I'm gonna go ahead, give it this prompt, and here are some guidelines that I'm gonna give it. Uh, if you notice what these guidelines are, they're not telling it exactly what to implement.

**[04:39](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=279s)** They're really drawing the boundaries for the agent itself. So I'm gonna go ahead, press run, and let it run in the background, and we're gonna, in the meantime, go back to the talk.

**[04:56](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=296s)** So this seemingly simple example of working with the agent has kind of fundamentally transformed how we work. Uh, and a few months ago, it transformed what should have been a terrible day for me.

**[05:10](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=310s)** So to see this in action, let's take a look at my Tuesday a little bit more in-depth. What actually happened and how this approach exemplifies the changes we've taken at Augment to integrate the growing capabilities of agents into our team.

**[05:21](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=321s)** So it's Tuesday morning, nine AM. Before I grab my coffee, I start scoping out the design system component with an agent. And instead of micromanaging, what I'm doing is I'm scaffolding and providing context.

**[05:32](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=332s)** I'm giving AI the outcomes, the context, constraints, and I'd have it perform the same tasks I'd expect of any other engineer. And so while AI goes and explores the code base and builds the RFC, I'm taking my morning coffee break.

**[05:45](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=345s)** And when I return, it has a mostly completed RFC that follows our architectural patterns. At nine thirty AM, my phone buzzes. The staging emergency is on my plate. And instead of dropping everything for six to eight hours of firefighting, I parallelize my, parallelize my work to parse through the noise.

**[06:03](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=363s)** And so I take the component, hand it off to an agent, and it's working in the background for me. Two AI agents are working with me to help me parse through logs and perform a Git bisect.

**[06:15](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=375s)** And the Augment Slack bot helps me manage communications with the teams that are, you know, annoyed that they can't deploy. So in this world, I'm not fighting fires anymore.

**[06:26](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=386s)** What I'm doing is I'm orchestrating parallel AI work streams while I get to focus on the critical path of solving the on-call issue.

**[06:34](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=394s)** At ten fifteen, the new hire interrupts my on-call flow, and here our knowledge infrastructure really starts to kick in. I direct the new hire to the Augment Slack bot, which has access to our context engine, our code base, all of our documentation, Linear, et cetera.

**[06:49](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=409s)** Now, the new hire can have personalized real-time help while I can stay focused on on-call response.

**[06:56](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=416s)** By eleven, I'm evaluating agents' work and coordinating the next steps. The design system component is complete. There's a Storybook link, and my agents have found the bad commit and already reverted it.

**[07:07](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=427s)** They've started writing up a postmortem doc and already started exploring remediation. In this world, my role, it has shifted from implementation to evaluation.

**[07:19](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=439s)** So now I get ready to manage the deployment of the fix, and the agents are setting up, off to tie up some loose ends.

**[07:28](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=448s)** Now it's twelve, lunch, food. Uh, I go eat while the agents are doing work for me.

**[07:35](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=455s)** After lunch, I complete what should have been impossible. The Augment agents have executed the entire remediation process. The problem was with the gRPC library upgrade, and it touched twelve services, twenty thousand lines of code.

**[07:47](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=467s)** It has tests, it has a writeup, and actually one of my en- uh, engineering, uh, peers told me that, uh, it was quite surprising and, and really thanked me for pushing this across the line, uh, when really it was all the agents doing the work.

**[08:02](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=482s)** So here what a normal organization might estimate as maybe three en- weeks of engineering work to upgrade the gRPC services is complete, tested, and, you know, almost ready for deployment.

**[08:14](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=494s)** But of course, it needs one final round of human polish.

**[08:19](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=499s)** So the real transformation here is not just that I've completed this work in parallel. The real transformation is that I've unlocked time that I previously did not have.

**[08:32](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=512s)** Now, that's not a dream. That's not a pitch. This scenario that I just described, all three of these challenges, was something that I personally had to face and solved in around half a day of active keyboard time.

**[08:44](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=524s)** Same problems, same complexity, same time pressure, but instead of it being one of those days, it became a normal Tuesday.

**[08:52](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=532s)** Now, what I just showed is kind of the crux of how we at Augment work with agents today, by leveraging its unique strengths while compensating for its weaknesses. And that can be summed up in one core realization.

**[09:03](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=543s)** To make the most use out of AI, we need to work with it as we would work with junior engineers, not assigning tickets, but mentoring. Now, I know we, we've all heard this.

**[09:15](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=555s)** We're all rolling our eyes a little bit. You know, AI has the intelligence of a junior engineer. Let's actually break down, uh, how this analogy applies and more importantly, where it doesn't.

**[09:27](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=567s)** Both AI and new engineers start with no context of your systems. They lack your organizational context, and most importantly, they lack years of experience working with systems, in your systems.

**[09:39](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=579s)** So they're able to implement in isolation, but they kind of need a structured environment to work in to perform best. These three pieces make up what we call the context or knowledge gap.

**[09:51](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=591s)** Now, in learning and speed is kind of where they differ really drastically. A junior engineer learns and executes fairly slowly, but they can retain and synthesize knowledge. While if given the same information, AI can process it and implement what you want in minutes or even seconds, but forgets things between conversations.

**[10:10](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=610s)** So for us, that means that AI is effectively a perpetually junior engineer, but one that can work on multiple tasks simultaneously and incredibly quickly. So to make the most use out of AI, we must become perpetual tech leads.

**[10:24](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=624s)** We need to become mentors to our AI apprentices, just as we would become mentors to our juniors.

**[10:30](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=630s)** Now, you might be thinking, "This is all great for ind- individual engineers. What does this mean for teams, my organization?" Uh, and that's the right question to ask, and where a lot of organizations struggle, including Augment.

**[10:42](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=642s)** So we've seen this pattern repeatedly. Individual engineers can achieve remarkable productivity gains with AI, but when the teams try to scale, progress stalls.

**[10:53](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=653s)** Even when we first started working on the Augment agent, actually, I remember people were saying, "Your agent is so good. How can I get what Eric has?" Now, this is kind of indicative of two bigger problems.

**[11:06](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=666s)** How do we replicate individual success with AI across teams? And how do we turn team productivity into sustainable business advantage? What's actually blocking real organizations from using AI effectively?

**[11:21](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=681s)** This answer turns out to be fairly simple. Remember the context and knowledge gap we were just talking about? This is not a new blocker. It's the same problem that makes new hires take six months to ramp up in your standard org, and why four out of every five engineers across our industry cite context deficit as the biggest

**[11:41](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=701s)** blocker. So the, the core problem here is context, and we've had this problem for decades, even without AI in the mix.

**[11:50](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=710s)** And so a paradox kind of arises in our industry. How can we hope to solve the knowledge infrastructure problem when it's still this bad for human teams? And how can we scale AI beyond an individual when we don't have the requisite knowledge infrastructure to do so?

**[12:07](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=727s)** This doesn't mean writing more docs. This doesn't mean doing knowledge reorgs. This doesn't mean, you know, completely rebuilding your organization for AI. In that world, humans are serving AI, not the other way around.

**[12:20](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=740s)** It means kind of choosing the right tools and systems that can institutionalize knowledge infrastructure for you.

**[12:28](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=748s)** So here's how to get started. Companies that use-- successfully use Augment and other AI tools tend to follow a fairly similar pattern to get started, which we've distilled into three steps.

**[12:40](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=760s)** The first step is knowledge gathering. Start by exploring your existing knowledge bases. What do you have documented? Map out your key knowledge sources: Notion, Google Docs, GitHub, et cetera.

**[12:52](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=772s)** Fill in the critical knowledge gaps, specifically around meetings and decisions, with meeting intelligence tools to capture that knowledge that would otherwise be lost.

**[13:03](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=783s)** In fact, actually, most of the, uh, meetings that I personally, uh, attend outside of engineering nowadays start and end with a Granola AI recording, and, uh, it comes with basically a list of tasks that we can directly put into our task tracker at the end of it.

**[13:17](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=797s)** Uh, and finally, begin integrating data sources using things like MCP and Augment native audit integrations to create the beginnings of your knowledge infrastructure.

**[13:27](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=807s)** Step two is starting to gain familiarity with your tools. This refers to both you gaining familiarity with the tools, but also letting the tools gain familiarity with you and your organization.

**[13:37](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=817s)** More broadly, introduce these tools across your teams, and enable them to explore the strengths and weaknesses of AI in your specific contexts. This is where you build up the muscle of working with AI and start teaching your platform of choice about things like coding patterns, architectural decisions, business logic, et cetera.

**[13:59](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=839s)** Step three is leaning in. Expand the successful patterns you've discovered. And you can, at this point, start to entrust more complex tasks as you've built up trust and as your confidence in these systems grow.

**[14:11](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=851s)** Share your successful memories and task lists across teams. This is where compound learning starts to really take off. When people were asking me about the, you know, "How can I get Eric's agent?"

**[14:21](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=861s)** We have a, a feature called Memories, and I basically just shared that file with them.

**[14:27](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=867s)** This is where, again, compound learning can take off, and knowledge, uh, and individual successes can start to multiply and spread across your organization.

**[14:36](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=876s)** So while us as engineers are working with AI systems by providing missing structure and guidance, successful organizations as a whole are enabling AI systems by institutionalizing their knowledge infrastructure.

**[14:53](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=893s)** So now, if these things are possible now, how does that actually change the way we operate at Augment? What future is actually available to us? Let me bring you back to the agent here and show you.

**[15:06](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=906s)** So I have a development environment up here. So this is, uh, uh, on the real Augment codebase. This is our-- a dev version of our build. You can see in the top, that's the, uh, extension development environment, and hopefully when I type @ I can...

**[15:23](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=923s)** Okay, Personalities, AI Engineer World Fair Augie. Awesome. You can see it even created a little icon. It's, uh, it's a little rough, but there it is. Uh, what is your favorite city?

**[15:40](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=940s)** Let's see what it says. Awesome. There we go. Uh, easy question. It's absolutely hands down San Francisco. I mean, are you kidding me? The city is the epicenter of the AI revolution.

**[15:54](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=954s)** So that's awesome. Uh, you can see that, you know, as I was giving this talk, with just a simple prompt, we were able to create a new personality. This kind of exemplifies, uh, some of the agentic personality stuff, uh, that was talked about earlier.

**[16:07](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=967s)** Um, but this, you know, really starts to change when, you know, if I can give a talk and also im-implement a feature, it really starts to change how we think about the economics of developing software.

**[16:24](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=984s)** See, once we solve the knowledge infrastructure problem, everything starts to change. When information transfer becomes instant and scalable, we unlock AI's true economic potential: parallel exploration of your business.

**[16:39](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=999s)** The traditional approach to building software starts with designing, then building, then testing, and each iteration locks us out of potential decisions at every single step. But when knowledge infrastructure exists, prototyping is cheap, and building takes fewer resources, we can do something drastically different.

**[16:55](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=1015s)** Instead of guessing at what might be the best approach, we can rapidly prototype, iterate, test, and then converge on a real decision based on real metrics and by putting our products in front of people.

**[17:07](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=1027s)** At Augment today, we constantly have prototypes floating around. We have a prototype of a VS Code fork in, in case we need it. Uh, Augment itself became, uh, uh, uh-- or sorry, Agents itself began as a prototype as well.

**[17:19](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=1039s)** And many of the features in our product that our users love, uh, began as a prototype when an engineer at Augment just decided, "Hey, I'm gonna try this and with an agent."

**[17:30](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=1050s)** And by trying multiple approaches simultaneously, again, we can quickly converge with real data on the best approaches that we should actually invest in productionizing without arguing, you know, in a room talking to each other about what might be best.

**[17:46](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=1066s)** As an engineer, we've all had to justify a design de-decision to leadership, complained about tech debt, or cursed our past selves for doing something in a particular way. And as leadership, we all wish we could go back and redo some critical decisions or enable our teams to do more strategic work instead of constantly throwing fires at them

**[18:02](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=1082s)** to put out. But with parallel exploration, we can turn these wishes from retroactive to proactive. By measuring and testing divergent approaches from the start, we can start making decisions better informed by data.

**[18:16](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=1096s)** And when we can measure hypotheses of designs, prototypes, and architectures early on and validate them, we reach a fascinating conclusion.

**[18:25](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=1105s)** If we use AI effectively to augment our organizations, we can make the creation of software more of a science, not less. And that begins with all of our engineers, organizations, teams choosing the best tools for our jobs that most effectively allow us to mentor our machines.

**[18:46](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=1126s)** Thank you all so much for your time. If what we talked about today resonates with you, please visit the Augment booth on the explo-- uh, expo floor. Go to augment.com, try us out for free, and Remote Agents is out this week.

**[18:57](https://www.youtube.com/watch?v=Zniw5c9_jx8&t=1137s)** Let it parallelize your work for you. Thank you so much. [upbeat music]
