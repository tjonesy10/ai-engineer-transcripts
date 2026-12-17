---
title: "Don't Ship Skills Without Evals — Philipp Schmid, Google DeepMind"
video_id: "0vphxNt4wyk"
url: "https://www.youtube.com/watch?v=0vphxNt4wyk"
upload_date: "2026-07-14"
date_precision: "exact"
duration: "21:46"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3998
---

# Don't Ship Skills Without Evals — Philipp Schmid, Google DeepMind

[Watch on YouTube](https://www.youtube.com/watch?v=0vphxNt4wyk) · uploaded 2026-07-14 · 21:46 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/0vphxNt4wyk-dont-ship-skills-without-evals))

## Transcript

**[00:00](https://www.youtube.com/watch?v=0vphxNt4wyk&t=0s)** [upbeat music] Yeah. So hi, everyone. My name is Philipp. I'm based out of Germany.

**[00:16](https://www.youtube.com/watch?v=0vphxNt4wyk&t=16s)** I am part of the Google DeepMind team, mostly working on Gemini API and agents, and we are going to talk about why you should not ship skills without evals.

**[00:25](https://www.youtube.com/watch?v=0vphxNt4wyk&t=25s)** And maybe before we start, I need a little bit of your help. So if you could raise your hands if you use coding agents to write code. So yeah, hopefully every, every hand goes up, right?

**[00:35](https://www.youtube.com/watch?v=0vphxNt4wyk&t=35s)** And do you use skills with it? Okay. Do you have evals for those skills? Okay, yeah. That's, um, not a lot of hands. Everyone uses skills. No one has evals.

**[00:46](https://www.youtube.com/watch?v=0vphxNt4wyk&t=46s)** Hopefully, we can fix that today. And, like, very important is, like, why skills fail in production. And, um, Skills Bench is a very popular and nice, like, eval or benchmark which, um, indexed, like, over, like, fifty thousand skills from, like, GitHub and, like, tried to look into them, and almost none of those skills had evals.

**[01:04](https://www.youtube.com/watch?v=0vphxNt4wyk&t=64s)** Most of them were AI written, um, not really tested, and it's very hard to know if your skill is good or bad because, like, agents are really non-deterministic. So you might not know if your, uh, task fails because your skill is bad or if your task fails because it's way too challenging for the model.

**[01:21](https://www.youtube.com/watch?v=0vphxNt4wyk&t=81s)** So, um, very important, um, before we go into it is I want to, like, really make sure that we know the difference between the agents we use and the agents we build.

**[01:31](https://www.youtube.com/watch?v=0vphxNt4wyk&t=91s)** Uh, most of us use agents for writing code, doing productivity work. That's the agents we use. It's like Antigravity, Cursor, Claude Code, and there you are the engineer, and you have context about skills, right?

**[01:43](https://www.youtube.com/watch?v=0vphxNt4wyk&t=103s)** If you write some prompt to, I don't know, like, "Help me build a new Gemini API feature," and if your agent does not invoke the skill on the first time, you will notice it very quickly.

**[01:54](https://www.youtube.com/watch?v=0vphxNt4wyk&t=114s)** You stop your, your task and re-prompt it or, like, use slash commands for, for triggering those skills. When you build an agent inside your application for consumer or cus-customers, they have no idea about what a skill is.

**[02:07](https://www.youtube.com/watch?v=0vphxNt4wyk&t=127s)** They don't start their prompt with, "Use customer support skill to, like, help me refund," or, "Use refund skill to help me solve my problem." So there's a big difference between the agents we use and how we use skills and the agents we build and how our customers might want to use skills in, like, the context there.

**[02:27](https://www.youtube.com/watch?v=0vphxNt4wyk&t=147s)** And what is a skill? I mean, every one of us knows hopefully by now what a skill is. It's, like, basically really a, a folder with a SKILL.md file in it and then some additional assets, um, to make that skill really work.

**[02:38](https://www.youtube.com/watch?v=0vphxNt4wyk&t=158s)** And the big difference with skills is that they work on progressive disclosure. So most of the skills start very small. So you have the title and the description. The sc-description is normally part of, um, the model's context, so the model knows when to use the skill.

**[02:54](https://www.youtube.com/watch?v=0vphxNt4wyk&t=174s)** Second layer is we have a skills body with more instructions, more details, and hopefully more references to external files. And then you can really go deep in those reference files where there's all of the context the model needs to discover to, to solve the task.

**[03:08](https://www.youtube.com/watch?v=0vphxNt4wyk&t=188s)** And I like to differentiate between two kinds of skills. So there are capability skills and preference skills. Capability skills teach models something they cannot do consistently at the moment.

**[03:19](https://www.youtube.com/watch?v=0vphxNt4wyk&t=199s)** Maybe it's like, I don't know, like tracing some logs, creating a new React app. And those capability skills are temporary. So the better our model gets, the more likely it is that we can remove those skills.

**[03:32](https://www.youtube.com/watch?v=0vphxNt4wyk&t=212s)** And evals will tell us when we can retire a skill and when not. And then we have preference skills. Those are more durable, mostly encode some preferences. So if you have a specific workflow in your team or a specific style language or other preferences which are very, um, specific to your company, um, you will have or create

**[03:53](https://www.youtube.com/watch?v=0vphxNt4wyk&t=233s)** preference skills. And those, uh, preference skills are then protected with evals. Well, because most of, like, the foundation models might not, uh, integrate the knowledge which is very specific to your use case or your domain.

**[04:06](https://www.youtube.com/watch?v=0vphxNt4wyk&t=246s)** And preference skills are very valuable, so we really want to make sure that those are working and we don't, like, update our agents to, uh, degrade performance. So do skills work?

**[04:17](https://www.youtube.com/watch?v=0vphxNt4wyk&t=257s)** Yes, they do work. And I-- going back to Skills Bench, which has an update of one point one, which has evaluated all kinds of open and closed models in different harnesses, showing that skills on average improve the performance by roughly fifteen percent.

**[04:32](https://www.youtube.com/watch?v=0vphxNt4wyk&t=272s)** Skills Bench covers around one hundred different tasks, uh, based on, like, coding and also productivity across different languages. It's, uh, openly available. They have a very nice website, a very nice leaderboard, are also very open for, uh, community contributions.

**[04:47](https://www.youtube.com/watch?v=0vphxNt4wyk&t=287s)** And then they did a second analysis on self-generated or AI-generated skills, right? It's very easy if you are in a coding agent and you work on something, tell the model, "Create a skill," and then it writes a SKILL.md file.

**[05:00](https://www.youtube.com/watch?v=0vphxNt4wyk&t=300s)** We maybe don't look at it very closely. It roughly covers what we want to do, and then we just accept it and start using it. And what I found out is that, um, human-written skills are the best we can provide.

**[05:15](https://www.youtube.com/watch?v=0vphxNt4wyk&t=315s)** Uh, AI-generated skills can, uh, impact performance negatively and that skills or SKILL.md files should be below five hundred lines of words. So if you have your lo-laptop open [chuckles] and have a skill available, if you open that and if it's above five hundred lines, you should definitely look at the skill, uh, after our session.

**[05:34](https://www.youtube.com/watch?v=0vphxNt4wyk&t=334s)** And, um, the last topic about what is a skill and how a skill works, uh, we have different ways of triggering our skill, right? We can have a model-triggered skill, meaning, uh, based on the context and the description the model decides to use or read a skill to, uh, get more context to solve a task.

**[05:52](https://www.youtube.com/watch?v=0vphxNt4wyk&t=352s)** And then there are user-invoked skills. And I think people underestimate how powerful user-invoked skills are. Um, and they most of the time just accept, um, the

**[06:04](https://www.youtube.com/watch?v=0vphxNt4wyk&t=364s)** Overhead by pro-- like adding it into the context. I have like many user-invoked skills for more workflow type of tasks, like creating a pull request, uh, staging documentation, and all like of the very, uh, normal dev work which could be run in a script should most likely be a user-invoked, uh, skill.

**[06:25](https://www.youtube.com/watch?v=0vphxNt4wyk&t=385s)** And when you build agents for customer, you don't have those user-invoked skills. We are only working in the model-invoked skills, and that's where we are like focusing on for the small eval section we are going to look in a second.

**[06:36](https://www.youtube.com/watch?v=0vphxNt4wyk&t=396s)** So writing skills, um, is an important topic. Uh, we're going to look at eight, um, examples on how or tips on how you can write good skills. And most importantly, if you work with model-invoked skills, is the description.

**[06:52](https://www.youtube.com/watch?v=0vphxNt4wyk&t=412s)** Because the description are most of the time two sentences we provide to the system instruction to help the model know when it should use a skill or not. And it's bad if your s-description is too weak because then it might trigger too often, or it m-it might not be triggered if you need it.

**[07:09](https://www.youtube.com/watch?v=0vphxNt4wyk&t=429s)** So very important is the, the why and the how for the model, so why it should use that skill and then how it should use that skill. Um, very common is like use that skill if you are working on a React application, for example.

**[07:21](https://www.youtube.com/watch?v=0vphxNt4wyk&t=441s)** And then of course, the when. And we should write directives instead of essays. So we should not say something like, "Hey, the Interactions A-API is recommended for multi-turn chat, um, multi-turn chat because it handles like session state," and it's like where you should be way more directive.

**[07:38](https://www.youtube.com/watch?v=0vphxNt4wyk&t=458s)** Like use the Interactions API if you are working on like a chat application. So you need to give the model like clear instructions and directives on when it should use the skill and how it should use the skill.

**[07:50](https://www.youtube.com/watch?v=0vphxNt4wyk&t=470s)** And similar to what we have seen in the skills be-uh, bench, uh, results, we should keep the skill lean and layer information. So the description is the cost you always pay on every model invocation.

**[08:02](https://www.youtube.com/watch?v=0vphxNt4wyk&t=482s)** So on every model call, the description is part of the model context, so you always pay that one hundred, two hundred tokens cost, and you don't want to have a super long description because then you always have to pay that.

**[08:13](https://www.youtube.com/watch?v=0vphxNt4wyk&t=493s)** When you have a very long skill in the file, it will be always read into context when the model decides to read the, the, the skill or to use the skill, uh, which can be expensive as well.

**[08:22](https://www.youtube.com/watch?v=0vphxNt4wyk&t=502s)** That's why we want to keep it as concise as possible, but still include all of the reference and details for the model to solve that task. And then of course, the layer three is like we can have those reference files where the model needs to like, um, go really deep into a very specific task.

**[08:37](https://www.youtube.com/watch?v=0vphxNt4wyk&t=517s)** And a good example for this is like if you are working in like maybe a multi-cloud environment and you have a skill to deploy your application, you might need instruction to deploying to AWS and deploying to Google Cloud.

**[08:48](https://www.youtube.com/watch?v=0vphxNt4wyk&t=528s)** Those should not be part of your skill in the file. Those should be references, that you have a reference for AWS, reference for Google Cloud, maybe a reference for Azure, so that the model can basically explore based on the context where it should go to get all of that information.

**[09:03](https://www.youtube.com/watch?v=0vphxNt4wyk&t=543s)** Then we should set the right level of freedom. Um, I see many people very clearly describing the exact workflow in a skill. Step one, go there. Step two, do this.

**[09:13](https://www.youtube.com/watch?v=0vphxNt4wyk&t=553s)** Step three, do this. If you have those type of use cases, you should not use skills. You-- Maybe you should write a script because if the, the process or the workflow is always the same, you don't need to waste models and tokens for that exercise.

**[09:27](https://www.youtube.com/watch?v=0vphxNt4wyk&t=567s)** You can create a script. You can tell the model, "Use that script to run a specific workflow." So rather define goals and constraints. So if you need to like deploy to your or update or stage your documentation, describe how the model can do that.

**[09:42](https://www.youtube.com/watch?v=0vphxNt4wyk&t=582s)** Or like for your database, uh, updating a config, you should not say like, "Read the config, update the port," and then like pl- deploy again. The model knows what to do.

**[09:50](https://www.youtube.com/watch?v=0vphxNt4wyk&t=590s)** Just like, "Hey, if we need to change the config, here's the file, make the change." Then, uh, don't skip negative cases. So we always look at the when we want to use the skill, but most of the time we don't look at when we don't want to use the skill.

**[10:04](https://www.youtube.com/watch?v=0vphxNt4wyk&t=604s)** So if we have a description for our skill which says, "Use it for, uh, web development tasks," uh, it might over-trigger. Uh, maybe you work with Ran-React, maybe you also work with Angular, and the model always loads the skill if you're working in like a web development environment.

**[10:20](https://www.youtube.com/watch?v=0vphxNt4wyk&t=620s)** But if you are very specific for like, "Hey, only use that skill for React components or for Tailwind CSS," then the model knows, "Hey, that's very specific for one, uh, to use."

**[10:31](https://www.youtube.com/watch?v=0vphxNt4wyk&t=631s)** And with evals, we can also, uh, identify those. Um, and then test early. So that's what we are going to look at. We should really try to test when you create a new skill, always try to create ten to twenty prompts.

**[10:43](https://www.youtube.com/watch?v=0vphxNt4wyk&t=643s)** I like to create five for like the happy path. So when do I want to use that skill? Five when I don't want to use that skill, just to make sure the model is not over-triggering the skill and confusing itself.

**[10:55](https://www.youtube.com/watch?v=0vphxNt4wyk&t=655s)** And then if you have already some, uh, customer or production traces, try to include those as well because nothing is better than, than real world data. And then, uh, tip seven, which is quite new and I have to give all credits to Matt.

**[11:07](https://www.youtube.com/watch?v=0vphxNt4wyk&t=667s)** So if you don't know Matt, he's a great AI educator and you should definitely follow him. He, uh, published a tweet and also a skill on like killing all of the no-ops.

**[11:15](https://www.youtube.com/watch?v=0vphxNt4wyk&t=675s)** And what he found is that AI-generated skills tend to include a lot of no-ops. And no-ops basically is an instruction which does nothing to change the agent's behavior. It's like be thorough or make an implementation easy to read.

**[11:29](https://www.youtube.com/watch?v=0vphxNt4wyk&t=689s)** Like the model knows how or when it should make something easy to read or write clear high quality code. I mean like that's what we expect from the model to do without telling it really.

**[11:39](https://www.youtube.com/watch?v=0vphxNt4wyk&t=699s)** So, um, definitely look at those no-ops. He have pu- has published a very good skill in, in his like skills repository. Uh, and then last but not least, uh, know when you should retire a skill.

**[11:51](https://www.youtube.com/watch?v=0vphxNt4wyk&t=711s)** Um, skills are not there to live forever. Models get better, behaviors change, expectation change, um, the environment changes. So, um, always try to run evals with and without the skill enabled.

**[12:05](https://www.youtube.com/watch?v=0vphxNt4wyk&t=725s)** And if the model achieves the performance without even like triggering the skill, you know you can retire that skill, save the cost, uh, for your tokens. And then also, um-

**[12:16](https://www.youtube.com/watch?v=0vphxNt4wyk&t=736s)** Don't keep, like, it redundant, so save cost at the end and maintenance also as well. And to look at a little bit of a practical example and also how you can create your own small eval or eval harness for skills, um, earlier this year we wanted to create a new skill for the Gemini Interactions API.

**[12:35](https://www.youtube.com/watch?v=0vphxNt4wyk&t=755s)** So the Gemini Interactions API is our new interface for working with Gemini models and with agents, and the Interactions API was released after the last training of Gemini. So the model or Gemini 3 and, like, 3.1 or even 3.5 has no context about what is the React...

**[12:52](https://www.youtube.com/watch?v=0vphxNt4wyk&t=772s)** uh, the Gemini Interactions API. So we decided, okay, let's look, uh, at creating a skill to help the model create good code for the Interactions API to use the latest models.

**[13:03](https://www.youtube.com/watch?v=0vphxNt4wyk&t=783s)** And to do that, we created 117 test cases. Those are, uh, based on, like, uh, data we see, uh, from real users trying to generate, uh, Gemini code from, um, synthetic generated, uh, test cases and also from, like, feedback we see people like, "Hey, the model is, like, using Gemini 2.0 even if we are already on 3.0."

**[13:24](https://www.youtube.com/watch?v=0vphxNt4wyk&t=804s)** And the, the end result was that we improved the, the performance up to, like, almost 90% for, um, generating valid Interactions API code with the latest Gemini models. And to do this, we basically only needed, like, two very simple, uh, assets.

**[13:43](https://www.youtube.com/watch?v=0vphxNt4wyk&t=823s)** So one of that was a, a JSON file with all of our test cases. And it's very, like, no clear structure. It's like, hey, we have a prompt. That's basically what we expect the user to provide.

**[13:55](https://www.youtube.com/watch?v=0vphxNt4wyk&t=835s)** We have a language because we wanted to test the skill against TypeScript and Python. Uh, we have a should trigger. That's basically there to tell us if the agent should read the skill or not read the skill.

**[14:07](https://www.youtube.com/watch?v=0vphxNt4wyk&t=847s)** And then we have different expected checks. Uh, we look at them in a little bit. Those are basically, uh, very simple asserts, uh, for that prompt if it should trigger or not.

**[14:17](https://www.youtube.com/watch?v=0vphxNt4wyk&t=857s)** And then we have a very basic Python script which runs a coding agent, in this case it was the Gemini CLI, which, uh, parses the output and returns it so we can, like, take a look at the, the outcome, whether we have valid code for the Interactions API or not.

**[14:32](https://www.youtube.com/watch?v=0vphxNt4wyk&t=872s)** And, uh, most of the tests or evals for skills can be regex. It's, like, very amazing how good of re-regex you can write using coding agents. And it's really, for us it was all about, okay, do we use the correct SDK?

**[14:49](https://www.youtube.com/watch?v=0vphxNt4wyk&t=889s)** Do we use the correct, um, model? Do we use the correct methods? Do we use any old patterns? And we created, um, very basic asserts for all of those cases, which are very cheap to run, so we can run our skill, uh, against the evals many times.

**[15:04](https://www.youtube.com/watch?v=0vphxNt4wyk&t=904s)** So if a new model releases, we have a very easy way to update those asserts to the latest, uh, model IDs, and it's very cheap to run as well because we don't need to use, like, LLM-as-a-judge.

**[15:15](https://www.youtube.com/watch?v=0vphxNt4wyk&t=915s)** But of course you can use LLM-as-a-judge if you have, like, more complex skills which need to look at the whole traces or the whole steps taken. And a very easy case is, like, you just create LLM-as-a-judge with a rubric on, like, what you want to look at, and then, like, take the output, put it through the LLM-as-a-judge,

**[15:33](https://www.youtube.com/watch?v=0vphxNt4wyk&t=933s)** try to get a pass or a fail. And then if it fails, look at the data, and then, like, try to, um, improve your skill based on that. And that's also how we now, uh, eval skills at Go- Google DeepMind.

**[15:45](https://www.youtube.com/watch?v=0vphxNt4wyk&t=945s)** So the-- We don't use YAML, but it's, like, just as, like, uh, an example. Uh, we have, uh, tests or evals alongside every skill we have internally at Google DeepMind.

**[15:59](https://www.youtube.com/watch?v=0vphxNt4wyk&t=959s)** Um, every test has multiple cases with, like, a prompt. Uh, we all run them in, like, clean workspaces. So you can define your workspace or environment, if it should include additional files like your application environments.

**[16:12](https://www.youtube.com/watch?v=0vphxNt4wyk&t=972s)** You have, uh, startup commands, which basically preloads or installs libraries into the environment. And then you have script validators. Those are those regex where we look at all of the traces to see was the skill triggered, was a certain command run, was a certain CLI run.

**[16:29](https://www.youtube.com/watch?v=0vphxNt4wyk&t=989s)** And then we ha- also have LLM-as-a-judge where we have some expectations which are basically matched against, like, hey, did it trigger the skill? Did it run a certain bash command to, like, also evaluate it?

**[16:41](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1001s)** And we run them on every change to the skill. So if a change happens to, or, like, a diff to the skill file, the eval will be run, and there will also be a result, and the change will not be merged if it is not improving the test cases.

**[16:56](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1016s)** So we always have those regression tests for every change to the skill, and you can only change the skill if it improves the eval or add new evals. And, um,

**[17:08](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1028s)** yeah, that, that's how we, we, we basically manage it. And then last but not least, uh, ten examples for best practices for skills. You don't need to take photos.

**[17:17](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1037s)** They are in the blog post I can share later. So, um,

**[17:22](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1042s)** the-- I mean, we had it many, many times. The, the s- skill description is very important. Uh, we have seen 50% of the failures, uh, because the skill was not triggered correctly because the prompt of the user was not, uh, detailed enough for the model to understand, "Hey, I need to use that skill to solve the task."

**[17:38](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1058s)** And especially if you build agents for others, they are not aware of the skill descriptions you have for your model and for your skill, so they might write something very, um, shallow, and then the model needs to know, "Okay, I need to trigger that skill."

**[17:54](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1074s)** Um, we should write directives over passive information, so we should always think about it. You should tell the agent what to do or not what to do and not just like, "Hey, if you feel happy today, please use the skill."

**[18:06](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1086s)** Um, include negative tests. Uh, we always forget negative tests. Start small. Even, like, 10 to 20 skill eval samples are better than nothing. You will be surprised on how much you will find even from, like, five to ten examples.

**[18:20](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1100s)** And then, like, definitely create outcomes, not paths. Uh, we don't want to- Test if the model loads the skill on, like, the first turn. We really want to test if it can achieve the task based on the prompt, and if it loads the skill, it loads the skill.

**[18:33](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1113s)** If not, then not. If it, um, loads the skill after five turns, that's also okay. Then we want to have isolated runs because coding agents are very good at finding or cheating.

**[18:46](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1126s)** So if you run inside, uh, your existing environment, it might look up previous chats or it might look up some other executions and then, like, try to cheat it and get the context from the skill without even using the skill.

**[18:59](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1139s)** Then definitely run more than one trial when running evals, like agents. Our models are non-deterministic. Maybe the first run works, the second one doesn't, so always run three to six, uh, trials per case.

**[19:12](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1152s)** And to measure reliability, um, test across different harnesses if you work with, like... or if you have employees or, um, people working with, like, different harnesses, not only just evaluate against Claude Code or Antigravity.

**[19:25](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1165s)** If you have people working with Cursor, try to include them as well because agent harnesses behave differently and, of course, model behaves differently. So maybe your skill is very good with a Gemini, but very bad with Codex, and then you have, uh, customers, consumers using your harness with Codex, and then it fails.

**[19:41](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1181s)** And then, um, create your eval. So if your, um, model is good enough, does-- it doesn't need the skill anymore, keep that eval. You don't need to throw that eval away because you throw the skill away.

**[19:53](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1193s)** You can keep that eval to make sure that the model or the agent keeps the performance, and as soon as you start seeing some degradation, you can reintroduce a skill.

**[20:01](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1201s)** You can maybe tweak some other tools or pieces to keep, like, the, the performance up, and then really detect when you can retire a skill, and you will be very surprised with all of the model updates, how fast you can retire a skill which you might needed, like, six months ago, but not today anymore.

**[20:18](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1218s)** And I have some homework for you. So if you are back from holiday on Monday, um, pick, uh, the most used skill and write five test prompts. Uh, you can also use your coding agent and ask it to see, look at your tra- uh, trajectories, which are my most used skills, and then try to create some, some

**[20:36](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1236s)** skills. As you have seen, it's, like, very easy to write your eval harness. It's like a JSON or YAML file and then, like, some Python script which runs your coding agent or your agent harness and then, like, look at the outcome.

**[20:48](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1248s)** Definitely, uh, try to look at, uh, removing no-ops. Maybe it does not change the eval performance, but it helps you save cost because all of the tokens which are not helpful or not changing the agent behavior are money you will, like, spend.

**[21:03](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1263s)** So look at, um, writing create skills, uh, from Matt. It's-- You can find it on, on GitHub. And then also run ablation tests. So run always evals with your skill loaded and without your skill loaded.

**[21:16](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1276s)** Only that way you will know when you can retire a skill or if a skill is really helpful for your performance. So don't ship skills without evals. Thank you. [audience applauding] [outro music]
