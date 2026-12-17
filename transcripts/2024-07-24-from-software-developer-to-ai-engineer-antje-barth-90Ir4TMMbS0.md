---
title: "From Software Developer to AI Engineer: Antje Barth"
video_id: "90Ir4TMMbS0"
url: "https://www.youtube.com/watch?v=90Ir4TMMbS0"
upload_date: "2024-07-24"
date_precision: "exact"
duration: "19:48"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3083
---

# From Software Developer to AI Engineer: Antje Barth

[Watch on YouTube](https://www.youtube.com/watch?v=90Ir4TMMbS0) · uploaded 2024-07-24 · 19:48 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/90Ir4TMMbS0-from-software-developer-ai-engineer))

## Transcript

**[00:00](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=0s)** [upbeat music] Hi, everyone. I'm so excited to be part of this conference and share with you five practical steps from software developer to AI engineer.

**[00:26](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=26s)** And if anyone is wondering here, this avatar on the slide, this is what happens if you ask AI to make you look a little bit more agentic. [laughs]

**[00:36](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=36s)** All right, let's get started. So I'm pretty sure everyone is familiar with this image here and the post from swyx that defines the new role of the AI engineer.

**[00:47](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=47s)** And as you've experienced, uh, probably daily in your jobs, you don't need to be a full ML researcher anymore or data scientist. Things that took month or years before to get AI projects into production is now able to be in just a couple of API calls.

**[01:06](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=66s)** Super exciting. But still, if you're working with AI, it still makes sense to understand the basics of the technology,

**[01:18](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=78s)** and this involves a couple of things, right? So you have to understand at a basic level how foundation models work, why they're sometimes producing output that you don't expect in your application code, right?

**[01:32](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=92s)** You have to understand how you can customize the models, how you can, you know, for example, sometimes fine-tune models to adapt them to your specific use cases and data sets, how to include functions in your application code to give them access to additional systems.

**[01:50](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=110s)** The good news is, if you're just starting on this journey to becoming an AI engineer, there's plenty of resources now these days available to you to learn. And I wanted to call out one specific course here, which is called Generative AI with Large Language Models.

**[02:07](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=127s)** A few colleagues and mine, we actually collaborated with Andrew Ng and the team at DeepLearning.AI to put this course together and help you understand the fundamentals of generative AI to help you build real-world applications.

**[02:22](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=142s)** If you're curious, it's available on DeepLearning.AI and on Coursera.

**[02:29](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=149s)** Now, the second step in this journey is to start get hands-on with the AI developer tools to help you increase your productivity.

**[02:42](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=162s)** And I think we're all seeing this quote here, and we experienced it in our daily jobs, that how we do work, how we develop applications, has changed a lot.

**[02:55](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=175s)** These days, we can literally use natural language inputs to interact with applications, and really, English has become one of the most, um, popular and hottest programming languages, I think, um, we can see this happening.

**[03:12](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=192s)** For example, you can go these days from English to code by asking AI to, for example, rewrite a README file.

**[03:24](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=204s)** We can also do code to English, for example, asking AI to document functions in our code.

**[03:35](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=215s)** But this is not all. If we look at the software development life cycle, I think many of us can agree that the majority of time we usually spend not writing valuable code, but all the other things around it.

**[03:48](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=228s)** So sometimes up to seventy percent of unvaluable tasks, which is writing boilerplate code, writing documentation, trying to maintain old code bases, right? And sometimes we only have like a fraction of the time, maybe thirty percent, that we're spending on actually what, you know, creates joy and kind of the creative tasks in software development.

**[04:12](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=252s)** And this is what led us at AWS, this inspired us to create Amazon Q. Amazon Q is a generative AI-powered assistant specifically developed for software development,

**[04:27](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=267s)** and this is much more than just a coding assistant. Q Developer actually uses agents to perform much more complex tasks and help you automate those, for example, feature development and also code transformation.

**[04:44](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=284s)** Think about working with old Java-based code bases that you need to migrate maybe to a newer Java version.

**[04:53](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=293s)** And to show you how this works, I asked my colleague, Mike Chambers, to put together a quick demo. Let's have a look.

**[05:02](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=302s)** With Amazon Q installed inside of my IDE, I can go to New Tab, and I can start a conversation with Amazon Q Developer. And I can do the kinds of things that maybe you'd expect, such as, "How can I create a serverless application," and, "How do I get started?"

**[05:19](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=319s)** And the chat session brings back a list of instructions of what I should do, starting off by installing AWS SAM CLI, how to do that, where to get that from, and how to step through the creation of a project.

**[05:34](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=334s)** Now, if I've done that, then Serverless SAM, for example, might actually come back with some generated code, and here is that code. Maybe I don't quite know what this code does, so I can right-click on the code and send it to Amazon Q, asking Amazon Q to explain.

**[05:52](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=352s)** And the code then will go into a prompt along with explain and generate an answer. And this is great for code that's been generated for us. But also imagine code for legacy systems, something that was worked on years ago by somebody else, where you can get Amazon Q to help explain it.

**[06:11](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=371s)** We can also get Amazon Q to generate code. Now, this is, again, probably the kind of thing you'd expect. I can put in a comment line inside of my code.

**[06:20](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=380s)** In this case, I want to create an input checking function. I'm going to give it some more definition here that I actually want it to trim any string that's being sent into this function.

**[06:31](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=391s)** And yes, Amazon Q can generate this small function. Well, that's great, but what about if I've got more code that I need to have generated? Well, I can go to the chat and put in /dev, and I can put in a much more comprehensive description of something that I would like.

**[06:49](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=409s)** In this particular case, I'm gonna ask for it to write a function to search by category in DynamoDB with a bunch of details about the way that I want the output to be formatted.

**[07:02](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=422s)** So this is much more than just a single or a few lines of code. And in this particular case, what's gonna happen is it'll come back again with a step-by-step list of what's required.

**[07:14](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=434s)** So I need to add in template.yaml. It's recommending that I create searchByCategory.mjs and many more things. But this isn't just a big shopping list of things that I need to do.

**[07:29](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=449s)** This is actually a plan, and it's a plan that Amazon Q can actually follow for us. So it generates some code as a change set, something that we can look at the difference between our current code and what it suggests.

**[07:44](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=464s)** And if we like that, we can actually click on the Insert code button, and it will add all of that code into our project, way more than just a couple of lines.

**[07:55](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=475s)** So Amazon Q Developer is much more than just code completion.

**[08:03](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=483s)** All right. If you're curious to learn more about Amazon Q, Amazon Q Developer, we have a couple of more sessions throughout this day, so make sure you're checking, um, those expo sessions, and we also do have a session at our AWS booth here.

**[08:18](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=498s)** You can also visit our Amazon Q Developer Center for much more examples what you can do with it.

**[08:26](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=506s)** All right, let's come to step three, and this is where the fun starts. Start prototyping and building with AI.

**[08:35](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=515s)** And the fun includes a couple of steps, right? Everyone developing with AI knows this. It starts all with defining a use case, and then really you're on this road trying to choose from different models.

**[08:47](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=527s)** You're trying to, you know, customize them to your use case, decide whether it's prompt engineering, whether you do s- RAG, whether you need to do a little bit of fine-tuning there with your data.

**[08:58](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=538s)** And of course, across the whole development workflow, you have to incorporate responsible AI policies, making sure data is private and secure, and also implementing guardrails into your application. And then when you're integrated, another fun part, obviously working with the agents, what we're hearing a lot here throughout this conference, and the fun topic of, you know, how to

**[09:21](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=561s)** keep them up to date, GenAI Ops, I think there's a lot of terms for that, MFM Ops, LLM Ops. So really kind of, um, a lot of things to consider here.

**[09:31](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=571s)** I wanna dive in briefly into the topic of models to choose, and this is really an important topic. When you're evaluating models, you have to really evaluate them thoroughly because most likely there's not just gonna be one size fits all for you.

**[09:49](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=589s)** In fact, if you look at all your use cases you want to implement, there's likely no one model to rule them all.

**[10:00](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=600s)** And this is why we developed Amazon Bedrock. Bedrock is a fully managed service that gives you access to a wide range of leading foundation models that you can start experimenting with, implementing into your applications.

**[10:17](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=617s)** It also integrates the tooling you need to customize your model, whether it's fine-tuning, also to include RAG workflows, to build agents, and of course, everything in a secure environment where you are in full control of your data.

**[10:36](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=636s)** And speaking of choice, just to give you a quick overview, as of today, this is the selection of models you can choose from. We're working with leading companies such as AI21 Labs, Anthropic, Cohere, Meta, Mistral AI, Stability AI, and we also offer our own Amazon Titan models for you to choose from.

**[10:59](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=659s)** And I'm super excited just to call this out. Last week, together with Anthropic's launch, we integrated Claude 3.5 Sonnet on Amazon Bedrock as well. So you can also, since last week, use this model.

**[11:13](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=673s)** Super exciting. Now, with choice also comes responsibility, right? And we continuously innovate and trying to make it easier for you to build applications across the different model types.

**[11:29](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=689s)** And just a few weeks ago, we introduced a new unified Converse API in Amazon Bedrock. What does this do? The unified Converse API helps you with a new unified method structured invocation, meaning you can use the same parameters and bodies regardless of which mo- model you choose.

**[11:52](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=712s)** And we are, on the platform side, we're handling this translation if parameters are called different for the different models, handling the system, user, assistant prompts for you, and also giving you a consistent output format.

**[12:05](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=725s)** And as well having native function calling support in here. But let me show you how this looks in code. So here's the Python example that shows how you can use the new API This is Python, so we're starting by just integrating the Python SDK client here.

**[12:22](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=742s)** And then you can define this list of messages. And here's, for example, where you put in your user message prompts. You can put in system prompts as well. And then this message list, you can just pass in this single API call using the Converse API here.

**[12:40](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=760s)** In the model ID, you can choose which model you wanna test. Here I'm using an Anthropic model. And then pass the messages and also the inference parameters. And again, in this API, all those parameters are standardized, and we're gonna make the work behind, um, the covers to convert this to the specific format that the model is expecting.

**[13:01](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=781s)** So you have an easy way to work across different models.

**[13:06](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=786s)** Similarly here for n- function calling, we do have the support built in that with the models that support it. So how we implement this is by defining a tool list.

**[13:17](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=797s)** So tool here equivalent to, to the functions you wanna give access to. And then when you're doing the Converse API call, you can pass this list of tools.

**[13:30](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=810s)** All right. If you wanna find out more about Converse API, here's the link to our generative AI space on community.aws, which has a lot more co- tutorials, code examples, not just for Python, but across different languages as well.

**[13:45](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=825s)** So check it out. The author here, Dennis Traub, is also somewhere here in the audience here this week, so if you wanna connect with him, talk about different code examples and how to use the API, um, feel free to reach out.

**[13:58](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=838s)** All right. Now, let's integrate AI into our applications. And this can be a whole session in its own, but I wanna focus on one of the hottest topics right now that we're discussing during the conference, which is of course agents.

**[14:13](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=853s)** And I have one more demo here, and I asked my colleague Mike last time to put together an exciting demo to show you what you can do with agents.

**[14:24](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=864s)** Mike. And we need sound.

**[14:28](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=868s)** To be able to create agentic workflows right inside of the AWS console and inside of the service. It works fully serverless, and I've used it to create an agent that plays Minecraft.

**[14:40](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=880s)** Let me show you [laughs] how I did it. If we jump into the AWS console, dro- go down the menu on the left-hand side to agents, um, you can see the agents screen here, and I can open up my agent, my Minecraft agent.

**[14:52](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=892s)** Now, if I just go into agent builder, uh, and just expand the screen out a little bit, you get to see some of the parameters that I used to create this agent.

**[15:01](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=901s)** So you can see the large language model I used, in this case, Claude 3 Haiku. And you can also see this, the instructions for the agent. Now, this is not some notes for myself.

**[15:10](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=910s)** This is actually prompt engineering that we're doing to explain how we want the agent, in this case, the Minecraft bot, to play the game. And then we also have to add some tools in, right?

**[15:21](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=921s)** Some Minecraft tools. So we do that through actions and inside of action groups. So I've got a couple of different action groups. We've got Minecraft actions and Minecraft experimental.

**[15:30](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=930s)** Let's have a look at actions. And inside of here, we can see some really simple things, some actions that the bot will be able to do. And these are all linked up to code.

**[15:40](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=940s)** So we've got the action to jump. We've got the action to dig. And you can see the description here for action to dig. It's got some instructions. Again, this is prompt engineering.

**[15:50](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=950s)** And then we've got some parameters that we can select, c- collect. In fact, we require these parameters. So the bot needs to get these for us. Um, if I scroll down a little further, there's a couple of really simple actions in here.

**[16:02](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=962s)** Action to get a player location and action to move to a location. And I'm gonna show you those in action because the bot can actually problem solve and reason its way to be able to use these tools to solve simple problems.

**[16:18](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=978s)** Let's jump into the game. Um, and so it is nighttime. So let's set it to be the daytime, um, so that we can see what's going on. So set time to day.

**[16:28](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=988s)** Okay. And there in the middle of the screen, you can see Rocky. Rocky is the Bedrock agent running inside of the game. And we can talk to it, and we can have a chat session, but what about if we want it to come to us?

**[16:40](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=1000s)** Now, there is no tool to come to us. So if I just... I'm just gonna back up a little bit further, make it a little bit more of a challenge.

**[16:48](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=1008s)** And I'm gonna say, "Come to me" in chat. And what's gonna happen now is that the agent's going to reason through a whole set of actions. It's going to look to see who requested that.

**[16:58](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=1018s)** It's then gonna take that name, and that's my name, and it's going to find the location of that player. And then it's going to map a path from where it currently was to me.

**[17:08](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=1028s)** All of those things happened all in that blink of an eye, and there's agentic workflows making all of that happen. This is super exciting. I'm discovering new things that this bot can do every day.

**[17:19](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=1039s)** Um, but with that, it's back to you. [laughs]

**[17:23](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=1043s)** All right. Thank you, Mike. If you're curious to know how we did this, check out our booth session. We, we're running the demo there as well. And we have another session in the agents track later today, so make sure you're popping in there if you wanna know more.

**[17:38](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=1058s)** And of course, you can find the project code for this on GitHub. So if you wanna play, play it on your own in how you can integrate agents into a fun thing, check out this project.

**[17:50](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=1070s)** All right. We're f- almost there. So the last step I really wanna call out is stay up-to-date. There's so much happening in this space, as you all know. And a really good way to do that is to engage with the community.

**[18:04](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=1084s)** Speaking of community, I have one last announcement to make, and I'm super excited to announce that we're transforming our AWS [REDACTED:location] here in San Francisco into the AI engineering hub for the community.

**[18:20](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=1100s)** So we're super excited to host workshops, events, and meetups there.

**[18:26](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=1106s)** If you wanna suggest a couple of topics you're most interested in to make those events most valuable to you, fill out this quick survey here. Also, if you're interested in speaking or hosting a meetup yourself, you can let us know.

**[18:39](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=1119s)** And also, we do have another event tonight, which I think we're reaching capacity or just half reach capacity, but we do have a happy hour with Anthropic tonight at the [REDACTED:location].

**[18:52](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=1132s)** In case you didn't make it anymore and we're at capacity, um, don't worry. We're working on putting together much more events like this in the upcoming weeks and month.

**[19:02](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=1142s)** So keep an eye out for those. And with that, I'm coming to the end of our presentation. This wraps it up, the five practical steps to become an AI engineer.

**[19:13](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=1153s)** And let's innovate together. And I'm looking forward, and I'm excited to see what you build with AI. Thanks so much. Make sure you're checking out the rest of the sessions here, and also pop by our booth outside.

**[19:27](https://www.youtube.com/watch?v=90Ir4TMMbS0&t=1167s)** Thanks so much. [upbeat music]
