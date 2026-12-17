---
title: "Chat and citations won't save your vertical AI - Atul Ramachandran, Filed Inc"
video_id: "RGiXcVxSD3s"
url: "https://www.youtube.com/watch?v=RGiXcVxSD3s"
upload_date: "2026-07-11"
date_precision: "exact"
duration: "15:12"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2928
---

# Chat and citations won't save your vertical AI - Atul Ramachandran, Filed Inc

[Watch on YouTube](https://www.youtube.com/watch?v=RGiXcVxSD3s) · uploaded 2026-07-11 · 15:12 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/RGiXcVxSD3s-chat-citations-wont-save-your-vertical-ai))

## Transcript

**[00:01](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=1s)** Chat and citations won't save your vertical AI.

**[00:06](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=6s)** I'm sure many of us are building products in vert-- in a vertical industry, for, be it healthcare, legal or taxes. And usually doing so, we sell one promise to the customers, either we're gonna save you money or save you cost.

**[00:18](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=18s)** And usually the pitch goes, AI agents are here, uh, they will do the work for you while you sleep.

**[00:25](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=25s)** Now, primary interface that we use for this are chat and citations to interact with an AI agent, right? Chats are usually used for inputs. Uh, they allow you to be flexible.

**[00:35](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=35s)** You can talk to the agents as you please. While citations are used, usually used for outputs. They allow you to see the results, verify the results, and so on.

**[00:44](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=44s)** Now, I'm here to tell you that citations and chat alone will not keep-- allow you to keep the promise that you made to the customers. The promise of, you know, saving time and money for them.

**[00:54](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=54s)** So who am I? I'm Atul. I'm the CTO and co-founder at Filed. Uh, I've been fortunate enough to build products for more than a decade now. Um, at Filed, uh, we build products for tax professionals in the US.

**[01:07](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=67s)** We have raised more than seventeen million dollars to do so. And about two years now doing this, we have seen massive growth in the space. Uh, just to give you an idea, last, just last month, we closed more revenue than what we have done in the one year alone before that.

**[01:21](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=81s)** So the growth has been tremendous, and we are very excited for this. Doing this entire journey for the last two years, we have learnt quite a bit, you know.

**[01:29](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=89s)** Uh, and I think most of the learnings of building these AI agents for the taxes industry is essentially transferable to any other agentic product. Now, chat is great. Like it allows us to build fast.

**[01:41](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=101s)** It allows customers to interact with products in ways that was not previously possible. It's a communication platform, right? Uh, you can interact with agents to do tasks, flexible tasks that were not constrained to the UIs that you have built.

**[01:53](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=113s)** Uh, citations are also amazing. They ground the answers in truth. Other than allowing the users to verify the outputs, they also serve another purpose. They allow the agents to essentially be more accurate because now they are forced to present the references to their answers.

**[02:10](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=130s)** Agents, um, agents perform much better with citations, so they reduce hallucinations, essentially.

**[02:16](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=136s)** But this is, there's a key problem here, right? Chat is synchronous. If you think about it, um, even when you're coding, you're, let's say you're using Claude Code. As, as, as soon as you're typing the request, once the request is typed, you're waiting for the agent to respond.

**[02:31](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=151s)** This synchronous medium does not allow the customers to leave the platform and go and do their work. Similarly, citations also puts the verification burden back into the customer. So think about going and reviewing the agent's work now, um, one by one, to ensure everything is correct.

**[02:49](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=169s)** Especially in vertical industry space like healthcare, legal, and taxes, this becomes very crucial because now this adds an extra work and customers usually complain, you know,

**[02:59](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=179s)** uh, the promise of, you know, uh, agents doing the work for me while I sleep is not really kept here. Now, before we dive in, I want to take you through a brief history of how products have evolved.

**[03:09](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=189s)** Specifically, I think there are three levels of abstractions, I would call it. So, uh, let's imagine a bank to make it an eas-- make it easier. Let's imagine a bank.

**[03:19](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=199s)** The banks used to have a physical presence before. You would go to a bank branch, you would take the money out by talking to a employee of the bank, right?

**[03:26](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=206s)** And the point here was, uh, uh, the, the person who is doing the task is the employee of a particular company. So you as a user would go in, you would delegate a task to an employee, they would do the per-- task for you, and then, you know, come back with the result.

**[03:39](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=219s)** Be it withdrawing money or seeing how much balance you have and so on. Now, this essentially meant the bottleneck was the number of users, the number of employees that a company had.

**[03:50](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=230s)** That's the bottleneck for creating value, right? Now, as time progressed, digital transformation era came. Basically, banks became online. Uh, you could-- now the users can essentially open up the mobile app or the, or the online portal and can make the transaction themselves, can actually go and see the balance themselves.

**[04:06](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=246s)** This was great because now the bottleneck moved from the number of employees a company have to the number of users that the company have. The more users meant more value you can generate.

**[04:18](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=258s)** Now I think we have reached a point of another transformation layer called Agentic delegation. So no longer the users are coming in your product to use the product. I think they're coming to delegate more and more work to AI agents to do.

**[04:33](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=273s)** So the point here is, um, if a user comes to your product and starts delegating work, long-running work, what would happen here is there's the bottleneck of number of users also goes away.

**[04:45](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=285s)** So it's no longer the amount of value that you generate is the amount of the number of times the user have visited your platform. 'Cause agents can do the work while the users have gone to sleep, you know, have delegated the task and went off.

**[04:58](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=298s)** So the bottleneck has shifted, uh, meaning you can generate more value than ever before for your customers. Okay. So to make it easier, I-- you can think of the product, your agentic product as a conveyor belt, you know, and the users as the supervisors of the conveyor belt.

**[05:15](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=315s)** So think of it this way. The previously, in a conveyor belt, usually there's a number of tasks that are happening. There are workers who are doing the work for you, and there's a supervisor who is delegating the task, you know, and monitoring how the things are going.

**[05:26](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=326s)** Similarly, now AI agents are your workers in that conveyor belt, while, you know, the conveyor belt and the entire infrastructure around it is your product. So users can come in, uh, the, which, who is a supervisor, can come into the product, can start delegating tasks to the agents.

**[05:45](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=345s)** And this would mean, it give, it would give an idea of what are the tools that you need to build in your product to make this happen so that the agents can do the work and the supervisor or the user is, you know, pretty confident that the work is happening.

**[06:00](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=360s)** All right. So how do we build this conveyor belt? So think of this, this way, like when you're trying to build a product feature, think if a user wants to delegate a task, instead of doing it themselves in your platform, what does-- what would that interface look like?

**[06:14](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=374s)** Essentially design for delegation, not participation. Now, to keep it more concrete,

**[06:21](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=381s)** I think there are four key pieces when building a agentic product. And there are four key features or components that you need to have so that this conveyor belt that we're imagining can work.

**[06:33](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=393s)** So first thing is the easiest one. You need to find the task to delegate. The, the tasks that are coming in the conveyor belt are delegatable, right? And that can generate value for users.

**[06:43](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=403s)** Second is you need ability for users to teach the agents of, you know, uh, the supervisor should be able to come and teach how the work needs to be done.

**[06:53](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=413s)** And lastly, uh, there's no point of a conveyor belt [chuckles] where you cannot monitor the work yourself, right? And, and of course, intervene when something goes wrong.

**[07:04](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=424s)** Now, let's take delegation. Um, so delegation means, you know, coming and handing over the task to another person, right? So think of your users coming to a platform and delegating a task or handing off a task to an AI agent.

**[07:18](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=438s)** So when building for this particular piece, you as a developer or a product engineer

**[07:24](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=444s)** have to find tasks that your users do that take more than a couple of hours. So in case of taxes, um, there are like three different tasks that we have identified in a tax workflow which take more than an hour, an hour for our users to perform.

**[07:38](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=458s)** Similarly, in your industry, you can figure out, you know, which are those tasks.

**[07:42](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=462s)** It's important that these tasks are repeatable, uh, or sort of repeatable, but are differently applicable to each of their, you know, use cases. And these tasks are what you use to build what you call a long-running background agents.

**[07:56](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=476s)** This is where the core value is, you know, because you're taking off hours of work from your users' hands.

**[08:03](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=483s)** Awesome. Um, so next is, you know, uh, in any industry, in any professional industry, uh, like in case of coding, for example, everyone, uh, every single user have their own preferences and have, have their own way of doing a task.

**[08:17](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=497s)** An example is, you know, coding, for example. We-- Every single company or every single group of developers have their own ways of dealing with best practices and their own conventions and practices that they follow.

**[08:30](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=510s)** So if you create a background agent, for example, and it does this end-to-end task of creating a product in case of coding, for example,

**[08:37](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=517s)** it will produce output, sure, right? It produce-- It'll get you mostly like eighty to ninety percent there. But think of it this way, like that will not yet solve the problems of a, of, of the user, right?

**[08:48](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=528s)** As a user, you would want it to do it the way that you do the work. So this is where skills come into play. Skills already exist in the today's world of agentic development, so we need to ensure that your product also has skills in place to capture, so that you can teach your agents how your users

**[09:05](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=545s)** do the work. This is the last twenty percent of the, of the work that you need to take care of. This is where the real value is, the quirks of the work, you know, that you're capturing.

**[09:17](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=557s)** In our case, in taxes, we capture all the, all of these skills automatically. You do not need to have like a complete separate interface where users will go and create skills.

**[09:25](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=565s)** That won't work. So in many cases, you need to like, look at the product usage and figure out whether you can create a skill for that particular use case or not.

**[09:33](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=573s)** So we automatically do in our case, and a prime example, uh, you would have used a product called Wispr Flow. They also have like automatic skills. So you use, and it keeps on learning as you use the product.

**[09:46](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=586s)** Now, monitor. Monitor is, monitoring is a key, a key part, right? Uh, so since agents are long-running now, the whole point is, uh, there'll be like multiple tasks that are running, uh, and the users need to keep track of what is happening in this world, right? [chuckles]

**[10:01](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=601s)** So, uh, so one simple example here could be a task list that you can do to keep track of where the processing is for each of those tasks. And second example here is like building traces in your product.

**[10:12](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=612s)** You know, trace how the agent did the work that it did. They're long-running tasks, so there'll be multiple pieces that are moving, so you need to trace back. So in our case, we trace back each and every value that the AI agent produced in a particular, you know, in the format that the users can easily see.

**[10:28](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=628s)** This is where the trust is built, so it's-- and this is where the visibility is built, so it's ins- it's paramount that, you know, you build this correctly. This is where most of the complaints can be get, uh, getting addressed if you build this right.

**[10:41](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=641s)** And lastly, uh, think of it this way, right? Control. So when something requires a judgment or when something goes wrong, your platform should inspire confidence that the users can take back control.

**[10:53](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=653s)** This is critical because level three product or the conveyor belt product that we're building will allow you- the, your customers to, you know, s- schedule a lot of tasks.

**[11:04](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=664s)** But if they don't have the confidence that, you know, if something goes wrong, they can take back control, then, um, then the users will completely lose trust. So it should feel like, you know, they're take-- the users are taking the wheel, not abandoning the car and, you know, creating a new car, for example.

**[11:21](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=681s)** So ideally, it should go like you pause the belt, fix the problem, you start it back up again. In our case, uh, we could do it very simply by, you know, pausing wherever the agents was trying to make an assumption, we pause, and then the users would come in, just like in Slack or any other chat platform.

**[11:38](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=698s)** They can come and tag the agent and respond with how to deal with that particular conflict.

**[11:46](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=706s)** Okay. Some bonus points as well. Um, so just as physical bank branches didn't disappear when the mobile banking arrived or, you know, when the level two arrived, um, I don't think when the agentic layer approaches, it's an abstraction over the last two layers that, you know, uh, all other, uh, mobile apps and things like that will disappear.

**[12:07](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=727s)** Uh, the point here is a user can-- user will only come and delegate work to believe that, you know, they can always take back control. So, um, so first step is, you know, uh, having-- giving them the confidence that they can take back control, you know, when they-- when something goes wrong.

**[12:23](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=743s)** So you need to build level two features into your product as well. That's the key point here, to build trust. And second thing is, uh, some actions are usually irreversible and are dangerous actions.

**[12:35](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=755s)** And in those cases, you need to present a plan. So think of it like in case of bank transactions, for example. Before making a bank transaction, the plan should be there, you know.

**[12:44](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=764s)** If a certain amount of value is going somewhere else. Same way, uh, in our cases, when we-- before we do data entry into a tax software which can erase their existing data, we create a plan for them so that they can approve the plan before they move on.

**[12:59](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=779s)** These are the key pillars that allows customers to feel, you know, control and allows customers to feel as if, uh, you know, if something goes wrong, they can take back control at any point in time.

**[13:11](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=791s)** And lastly, since we are building products now completely differently, right? We are not building for the users to come in and use the product. We're building for users to come and delegate work.

**[13:21](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=801s)** It's important that we change the way we measure this value. So the most popular metric that customers, uh, that, uh, the products use today are weekly active users. Now, this was great in the, in the era where, you know, people used to come and do the work in the platform themselves.

**[13:38](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=818s)** But it doesn't really translate well with agentic delegation. So the point is we, we have to change the way we measure. And the-- I think the, the appropriate measure here is weekly active sessions.

**[13:50](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=830s)** It's-- I treat it as, you know, a task that is completed by a human or a agent, even when the user is not in your platform. So, uh, your actual aim should be the weekly active users go down while weekly active sessions go up, right?

**[14:03](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=843s)** Because you want your users to have enough trust in your platform that they can come and delegate your task as much as possible. And those tasks are executed without a human help as much as possible.

**[14:13](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=853s)** So the number of sessions should go up. Weekly active sessions should go up while number of weekly active users in your platform should ideally go down. It should not be zero, of course, but it should go down.

**[14:25](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=865s)** So what are the key takeaways? The key takeaways are, first of all, design for delegation, not participation. Design your products in a way that users are coming in to your product to delegate work, not do it themselves.

**[14:38](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=878s)** Secondly, to do-- to make that possible, you need to think of your product as conveyor belt. So users are now the supervisors. They're not operators. They're coming here to delegate work and monitor, you know, figure out if there are problems and then take actions.

**[14:51](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=891s)** And finally, you need to change the way you measure how the work is done, uh, not the time on the platform. Uh, so weekly active sessions instead of weekly active users.

**[15:00](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=900s)** If you keep these three in mind, you will be able to build a very successful, uh, vertical AI product, I think.

**[15:07](https://www.youtube.com/watch?v=RGiXcVxSD3s&t=907s)** Okay. Uh, thank you for your time. Um, and good luck out there.
