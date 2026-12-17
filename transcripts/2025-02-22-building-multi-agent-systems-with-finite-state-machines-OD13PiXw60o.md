---
title: "Building Multi agent Systems with Finite State Machines"
video_id: "OD13PiXw60o"
url: "https://www.youtube.com/watch?v=OD13PiXw60o"
upload_date: "2025-02-22"
date_precision: "exact"
duration: "17:11"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2343
---

# Building Multi agent Systems with Finite State Machines

[Watch on YouTube](https://www.youtube.com/watch?v=OD13PiXw60o) · uploaded 2025-02-22 · 17:11 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/OD13PiXw60o-building-multi-agent-systems-finite-state-machines))

## Transcript

**[00:04](https://www.youtube.com/watch?v=OD13PiXw60o&t=4s)** Hi, I'm Adam Terlson, and in this video, I'll walk you through how finite state machines provide a structured, reliable foundation for building applications, including AI agents. As AI becomes more autonomous, the challenge isn't just intelligence or model performance.

**[00:23](https://www.youtube.com/watch?v=OD13PiXw60o&t=23s)** It's also how to build systems with predictability, observability, and control, especially important qualities when orchestrating large language models.

**[00:35](https://www.youtube.com/watch?v=OD13PiXw60o&t=35s)** So the year is twenty twenty-five, and the top AI trends, as listed by Gartner and probably everyone else too, is agentic AI, where autonomous AI plans and acts to achieve all our hopes and dreams.

**[00:50](https://www.youtube.com/watch?v=OD13PiXw60o&t=50s)** But the number two trend called out by Gartner is just as, if not more important, and that is the development of AI governance platforms. We humans need to find a way to manage the ethical, legal, and operational performance of agentic systems.

**[01:09](https://www.youtube.com/watch?v=OD13PiXw60o&t=69s)** Now, state machines probably don't have much to offer to the ethical or perhaps legal challenges of AI governance, but I believe they may have a foundational role to play in building platforms that effectively govern agent decision-making and behavior.

**[01:27](https://www.youtube.com/watch?v=OD13PiXw60o&t=87s)** So let's dive right in. What is a finite state machine? Well, it's a computational model of a system with states and transitions that are triggered by events. The example shown here is for the game of rock, paper, scissors.

**[01:42](https://www.youtube.com/watch?v=OD13PiXw60o&t=102s)** Our game is defined by five key components. The first is, are the state definitions. This is a declarative, uh, set of system modes and configurations. In our game, it's the initial state of locking eyes, the parallel states where players are selecting their throws, all the way to the final state when the game is over.

**[02:06](https://www.youtube.com/watch?v=OD13PiXw60o&t=126s)** There is transition logic for how we move between these states when events occur, like when we start the round, uh, but these can also be targetless transitions, as is the case with rock, paper, and scissors.

**[02:20](https://www.youtube.com/watch?v=OD13PiXw60o&t=140s)** On shoot, we apply a guard which enforces valid transitions. So on the case of shoot, we check if the throws match, and if they do, then we go back to select another throw.

**[02:33](https://www.youtube.com/watch?v=OD13PiXw60o&t=153s)** Otherwise, we can continue on in the flow.

**[02:37](https://www.youtube.com/watch?v=OD13PiXw60o&t=157s)** In each transition, we can apply actions and effects, side effects that are triggered by transitions, like sending a message or updating context. And context is stored data that is used for transition logic and also, uh, final output.

**[02:55](https://www.youtube.com/watch?v=OD13PiXw60o&t=175s)** Now, the lovely nerds out there are likely yelling at their screens at this point saying, "That's not a state machine. It's a statechart." You're right. A statechart is an extension of a state machine that adds a richer vocabulary to the model, including things like hierarchical and parallel states, which I used in my game.

**[03:17](https://www.youtube.com/watch?v=OD13PiXw60o&t=197s)** In this presentation, however, I may use these terms interchangeably. It'll be okay.

**[03:24](https://www.youtube.com/watch?v=OD13PiXw60o&t=204s)** A statechart models an application's behavior, but on its own, it lacks essential capabilities needed to build a whole application. The Actor model complements statecharts by providing a framework for concurrent, distributed, and encapsulated execution.

**[03:43](https://www.youtube.com/watch?v=OD13PiXw60o&t=223s)** That's right. Not an agent, an actor. So what is an actor? Uh, an actor, uh, is an autonomous entity that interacts with other actors via message passing. Actors in software only have three capabilities.

**[04:00](https://www.youtube.com/watch?v=OD13PiXw60o&t=240s)** They can send and receive messages, they can update their internal state, and they can create new actors. And of course, finite state machines can be used to define that actor's internal behavior or logic.

**[04:15](https://www.youtube.com/watch?v=OD13PiXw60o&t=255s)** So together, state machines and actors create a scalable and maintainable application architecture.

**[04:24](https://www.youtube.com/watch?v=OD13PiXw60o&t=264s)** A mentor of mine at Best Buy said that in more-- in his more than forty years in IT, he's never met a finite state machine he did not like.

**[04:34](https://www.youtube.com/watch?v=OD13PiXw60o&t=274s)** Why would he today, working as a senior principal security architect, say that? And the answer is because of the significant advantages that state machines bring to the operator. They are predictable.

**[04:47](https://www.youtube.com/watch?v=OD13PiXw60o&t=287s)** They're traceable and auditable. They're reliable and recoverable. If you lose your current state, you can actually recalculate it by playing your-- replaying your log of events. If you only play back some of those events, stopping at a certain point in time, you can then create a new branch in history, effectively traveling through time.

**[05:11](https://www.youtube.com/watch?v=OD13PiXw60o&t=311s)** They're low latency. They're declarative, as we saw with the statechart itself. They're easily tested. You can do what's called model-based testing, where you can be programmatically certain that your tests are exercising every valid transition in your machine.

**[05:28](https://www.youtube.com/watch?v=OD13PiXw60o&t=328s)** They're modular and adaptable. They're scalable, and they allow you to handle the most complex error, error scenarios, even implementing what's called the sagas pattern for distributed transactions. In the sagas pattern, you have a transaction that takes place over multiple requests.

**[05:46](https://www.youtube.com/watch?v=OD13PiXw60o&t=346s)** If a step in the process fails, you can apply compensating transactions to undo the previous steps and get the customer back into a valid state.

**[05:58](https://www.youtube.com/watch?v=OD13PiXw60o&t=358s)** Of course, they also come with challenges. There's a limited, uh, flexibility to the system. And if you're trying to model, uh, uh, a system with thousands, perhaps infinite number of states, your state can really explode.

**[06:13](https://www.youtube.com/watch?v=OD13PiXw60o&t=373s)** You have to model your transitions explicitly, and you can sometimes have, uh, have an issue where an event lands on your machine that you haven't modeled yet. And so thankfully, your machine doesn't do anything in that case, except for log it for remediation.

**[06:31](https://www.youtube.com/watch?v=OD13PiXw60o&t=391s)** You do have to handle, uh, concurrency and parallelism because, as I mentioned before, the actor, uh, can only process one event at a time. This is where something like Azure Service Bus sessions and AWS SQS FIFO message groups would come into play.

**[06:50](https://www.youtube.com/watch?v=OD13PiXw60o&t=410s)** Versioning is a definite challenge as maybe you have a, a state in one version that goes away in the next. Now, if you were to replay your log of events through your machine, what state do you land in?

**[07:02](https://www.youtube.com/watch?v=OD13PiXw60o&t=422s)** You have to take this into account. And there's a learning curve associated with state machines. I think that curve is a joy, but you may be feeling something else right now.

**[07:14](https://www.youtube.com/watch?v=OD13PiXw60o&t=434s)** What I want to draw your attention to is that these advantages brought by state machines are everything that LLMs are not. LLMs are not predictable. They're not traceable or auditable.

**[07:29](https://www.youtube.com/watch?v=OD13PiXw60o&t=449s)** They're not reliable or recoverable. They're not declarative or low latency, et cetera. The opportunity is that by combining LLMs and state machines together, we can build a system that leverages the strengths of one to mitigate the weaknesses of the other.

**[07:50](https://www.youtube.com/watch?v=OD13PiXw60o&t=470s)** So we have our building blocks of agentic systems. Our actors enable autonomy and communication. The state machine provides structure and enforces predictable behaviors, and the LLM enables dynamic intelligence.

**[08:08](https://www.youtube.com/watch?v=OD13PiXw60o&t=488s)** So let's put these building blocks into action in the Agentic State Machines pattern showcase.

**[08:16](https://www.youtube.com/watch?v=OD13PiXw60o&t=496s)** Our showcase begins, as did the human race, with tool use. Tool use is at the bottom of the autonomy chart because it really is foundational for the other patterns that follow.

**[08:26](https://www.youtube.com/watch?v=OD13PiXw60o&t=506s)** That is, it gives the LLM the ability to act. In tool use, a description of available tools is passed to the LLM, including method names and, and expected arguments, and the LLM returns a response describing to the caller how the tool should be called.

**[08:44](https://www.youtube.com/watch?v=OD13PiXw60o&t=524s)** The LLM doesn't call that method directly. The LLM then expects the next message, uh, in the flow to be the tool response.

**[08:54](https://www.youtube.com/watch?v=OD13PiXw60o&t=534s)** This is motivated by especially needing to give additional capability and functionality to the LLM, allowing it to take action. Tools can also be used to improve response relevance via retrieval-augmented generation.

**[09:09](https://www.youtube.com/watch?v=OD13PiXw60o&t=549s)** In this example, a model with a prompt to create a recipe is given a tool to fetch the inventory first, so that the recipe returned uses only the ingredients that are actually available.

**[09:23](https://www.youtube.com/watch?v=OD13PiXw60o&t=563s)** Now, right away, we can talk about human-in-the-loop. Human-in-the-loop is something that state machines are naturally very good at. This doesn't have anything to do with agents. But we all know that LLMs are famously unreliable, so how do we put controls around its use of tools?

**[09:40](https://www.youtube.com/watch?v=OD13PiXw60o&t=580s)** Well, we can simply add an intermediate, intermediate approval step and wait for an authenticated and authorized message to direct what happens next. In this example, the admin first denies and then approves the request.

**[09:59](https://www.youtube.com/watch?v=OD13PiXw60o&t=599s)** Next, feedback. In feedback, instead of having one agent, we have two, and agents, just like humans, improve over time with feedback. We need to give LLMs time to think, and iterating with feedback, either from another agent, another human, or both, can dramatically improve response quality.

**[10:24](https://www.youtube.com/watch?v=OD13PiXw60o&t=624s)** In this example, our recipe writer from before, uh, sends its output to the critic agent, perhaps a specialist in nutrition. The critic sends its feedback back, like, "Use less sugar," and the recipe writer has the opportunity to improve its, its response.

**[10:43](https://www.youtube.com/watch?v=OD13PiXw60o&t=643s)** Here, we have two agents working directly together. But what if we want a whole team of agents? Well, that is collaboration.

**[10:56](https://www.youtube.com/watch?v=OD13PiXw60o&t=656s)** With collaboration, multiple agents, each specializing in their own small slice of a task, work together to achieve a broader outcome. This is motivated by the training limitations of LLMs and the scaling limitations of prompting them.

**[11:13](https://www.youtube.com/watch?v=OD13PiXw60o&t=673s)** We can't achieve broad, multifaceted goals with a single prompt to a model. Instead, we create specialized units and compose them together into a broader workflow. In this example of collaboration, multiple agents work together to deliver a meal to a customer.

**[11:34](https://www.youtube.com/watch?v=OD13PiXw60o&t=694s)** We have the recipe writer from before, but also an agent specialized in procuring ingredients, one that is responsible for preparing the meal, getting feedback, and finally publishing a report.

**[11:48](https://www.youtube.com/watch?v=OD13PiXw60o&t=708s)** State machines don't need to have a final state. In this example, the report, and any other context, is used by the recipe writer as feedback for how to continuously improve.

**[12:01](https://www.youtube.com/watch?v=OD13PiXw60o&t=721s)** With state machines, that flow is predictable and tightly governed.

**[12:07](https://www.youtube.com/watch?v=OD13PiXw60o&t=727s)** But what if we want to change that? What if we want to make the sequence of states itself determined by the LLM? And that is agentic orchestration.

**[12:20](https://www.youtube.com/watch?v=OD13PiXw60o&t=740s)** With orchestration, a centralized planning node can direct the next state. This is helpful when reasoning around context is required to determine the next state. For example, by understanding if the goal has been achieved and whether it can exit the flow.

**[12:39](https://www.youtube.com/watch?v=OD13PiXw60o&t=759s)** Now, the example that I'm showing here got a bit big, so I, I apologize that it's hard to see. But notice the bouncing back and forth between various states and the central planning agent.

**[12:51](https://www.youtube.com/watch?v=OD13PiXw60o&t=771s)** The tool in this case that I gave to the planning agent was in fact a set of event emitters, and then I implemented transition guards to enforce that these transitions are valid and direct to the appropriate state.

**[13:08](https://www.youtube.com/watch?v=OD13PiXw60o&t=788s)** So we're definitely having fun now. Beyond selecting the next state, how can we take this even further? Well, what if we gave the whole statechart over to the LLM and asked it to generate it?

**[13:25](https://www.youtube.com/watch?v=OD13PiXw60o&t=805s)** I call this Agentic chartering. I wasn't able to find much about this pattern online. There may be a better name for it, and if you know of one, please let me know in the comments.

**[13:38](https://www.youtube.com/watch?v=OD13PiXw60o&t=818s)** Chartering is helpful when you want to separate your planning phase from your execution phase. With chartering, the agent has the capability of inventing a wholly new and novel process to achieve its goal.

**[13:52](https://www.youtube.com/watch?v=OD13PiXw60o&t=832s)** With prompting and fine-tuning, one can imagine LLMs being able to build these processes using off-the-shelf patterns and tools like predetermined events, known context, available actors, et cetera.

**[14:07](https://www.youtube.com/watch?v=OD13PiXw60o&t=847s)** So for example, I hate postal junk mail. When I get something sent to my house, I do my best to get myself off whatever list they were using to send it to me.

**[14:20](https://www.youtube.com/watch?v=OD13PiXw60o&t=860s)** Wouldn't it be nice if I had a personal agent [chuckles] that could do this work for me? To experiment with this, I gave an article I found on privacyrights.org for how to remove myself from the Whitepages data broker, uh, and I gave this process to o1 to build a new process, uh, and it did a remarkable good

**[14:41](https://www.youtube.com/watch?v=OD13PiXw60o&t=881s)** job, especially considering this was done essentially zero-shot with no examples, uh, given.

**[14:50](https://www.youtube.com/watch?v=OD13PiXw60o&t=890s)** LLMs are also good at interpreting statecharts visually. Just think, we have seventy years of statecharts to train on. We could add a visualization agent as feedback to the chartering agent to get, uh, feedback on how to improve its plan.

**[15:09](https://www.youtube.com/watch?v=OD13PiXw60o&t=909s)** That's the fun thing about agents. Whatever the problem is, the solution is always to just add another agent.

**[15:18](https://www.youtube.com/watch?v=OD13PiXw60o&t=918s)** So where is this graph leading? I think the answer is towards emergence, and now that's one pattern I haven't been able to express with a statechart yet. But if we are going to achieve something that performs and feels like emergence, I do not be-- I do not believe it will be because we've created a

**[15:43](https://www.youtube.com/watch?v=OD13PiXw60o&t=943s)** system modeled more closely to the human brain. It'll be because we found a way to make building agentic systems feel like building with Legos. All the best technology, in my opinion, has this quality in common.

**[16:00](https://www.youtube.com/watch?v=OD13PiXw60o&t=960s)** Whether you're building an app with React Native, deploying it with GitHub Actions, or provisioning services on AWS with infrastructure as code, each of these technologies have a model of composing specialized units together into a broader system that is greater than the sum of its parts.

**[16:19](https://www.youtube.com/watch?v=OD13PiXw60o&t=979s)** So perhaps in achieving that, the humble state machine may have a foundational role to play for the next seventy years as well.

**[16:30](https://www.youtube.com/watch?v=OD13PiXw60o&t=990s)** A special thank you to XState, the library I used for all the statecharts and visualizations in this presentation. If you haven't tried XState already, it's a really powerful tool for tackling system complexity, and it's a joy to use, especially with the changes they made in v5.

**[16:49](https://www.youtube.com/watch?v=OD13PiXw60o&t=1009s)** If you wanna see these patterns in action, check out my demo, Red vs. Blue, where I explore more about the operational side of state machines with a surprise emergence at the end.

**[17:03](https://www.youtube.com/watch?v=OD13PiXw60o&t=1023s)** Please reach out to me on LinkedIn if you have any questions, feedback, or just wanna connect. Thank you so much.
