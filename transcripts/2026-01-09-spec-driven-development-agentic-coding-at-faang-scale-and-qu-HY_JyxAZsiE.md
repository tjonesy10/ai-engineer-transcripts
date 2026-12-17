---
title: "Spec-Driven Development: Agentic Coding at FAANG Scale and Quality — Al Harris, Amazon Kiro"
video_id: "HY_JyxAZsiE"
url: "https://www.youtube.com/watch?v=HY_JyxAZsiE"
upload_date: "2026-01-09"
date_precision: "exact"
duration: "1:03:50"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 12067
---

# Spec-Driven Development: Agentic Coding at FAANG Scale and Quality — Al Harris, Amazon Kiro

[Watch on YouTube](https://www.youtube.com/watch?v=HY_JyxAZsiE) · uploaded 2026-01-09 · 1:03:50 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/HY_JyxAZsiE-spec-driven-development-agentic-coding-at-faang))

## Transcript

**[00:12](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=12s)** [upbeat music] For those of you who haven't heard of us, Kiro is an agentic IDE. Um, we launched generally available this most recent Monday, I think the seventeenth, but we launched public preview on, uh, in July, uh, I think July fourteenth.

**[00:34](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=34s)** So out there for a few months, getting customer feedback, um, all that good stuff. We're gonna talk a little bit about using spec-driven development to sharpen your AI toolbox.

**[00:42](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=42s)** I did a show of hands. About a quarter of the people here are familiar with spec-driven dev. My name's Al Harris, um, Principal Engineer at Amazon. I've been working on Kiro for the last year.

**[00:50](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=50s)** Uh, and we're a very small team. We were basically [REDACTED:generic_id] or four people sitting in a closet doing what we thought we could do to improve, um, the software development life cycle for customers.

**[01:00](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=60s)** So we were cha-- we were charged with building a development tool that's-- that answered, um, that improved the experience for spec-driven development. We were theoretically funded out of the org that supported things like Q Dev, but we were purposefully a very different product suite from the Q ecosystem to just take a different take on these things.

**[01:18](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=78s)** So we wanted to work on scaling, you know, helping you scale AI dev to more complex problems, uh, improve the amount of control you have over AI agents, and improve the code quality, and maintain, uh, reliability, I should say, of what you got out the other end of the pipe.

**[01:32](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=92s)** Now we're back to new content. Um, so our solution was spec-driven. We took a look at some existing stuff out there and said, "Hey, vibe coding is great," but vibe coding relies a lot on me as the operator getting things right.

**[01:43](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=103s)** That is me giving guardrails to the system. That is me, uh, putting the agent through a s-- uh, kind of a strict workflow. We wanted spec-driven dev to sort of represent the holistic SDLC because we've got, you know, twenty-five, thirty years of industry experience, um, building, uh, software, building it well and building it with different practices,

**[02:02](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=122s)** right? We've gone through Waterfall, Agile, XP. Um, we have all these different ways that we represent what a system should do, and we wanna effectively respect what came before.

**[02:12](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=132s)** So, uh, this animation looked a lot better. It was initially just the left diamond. But I-- the idea was, hey, you know, you basically are iterating on an idea.

**[02:22](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=142s)** I think like half of software development is discovery requirements. Um, and that discovery doesn't just happen by sitting there and thinking about what, what should the system do? What can the system do?

**[02:31](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=151s)** We, we realized though, kind of working on this, that the best way to make these systems work is to actually synthesize the output and be able to feed that back really quickly.

**[02:39](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=159s)** Things like your input requirements, um, to actually do the design and feed that, you know, realize, oh, actually, if we do this, there's a side effect here we didn't consider.

**[02:46](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=166s)** We need to feed that back to the input requirements. And so this compression of the SDLC evolved to bring structure into the software development flow. We wanted to take, um, the artifacts that you generate as part of a design.

**[03:00](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=180s)** That's the requirements that maybe a product manager or developer writes. That's gonna be the acceptance criteria. What does success look like at the end of this? And then we wanna take the design artifacts that you might review with your dev team, you might review with, you know, stakeholders and say, "This is what we're going to go build

**[03:14](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=194s)** and implement the thing." And we wanna make sure that you can do this all in some tight inner loop. Um, and also that was initially what spec-driven dev was.

**[03:23](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=203s)** Um, what spec-driven development in Kiro is today, or at least was before we went GA, was, uh, you give us a prompt, and we will take that and turn it into a set of clear requirements with acceptance criteria.

**[03:36](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=216s)** We represent these acceptance criteria in the EARS format. EARS stands for the Easy Approach to Requirements Syntax. Um, and this lets you really easily, uh, it's effectively a structured natural language representation of what we-- you want the system to do.

**[03:50](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=230s)** Now, for the first four and a half months this product existed, the EARS format looked like kind of an interesting decision we made, but just that sort of interesting.

**[03:58](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=238s)** Um, and with our launch, our general availability launch on Monday, we have finally started to roll out some of the side effects of that, which is property-based testing. Um, so now your EARS requirements can be translated directly into properties of the system, which are effectively invariants that you wanna deliver.

**[04:14](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=254s)** Um, for those of you who have or, like, have not, I guess, done property-based testing in the past using something like, I think it's, uh, Hypothesis in Python or fast-check in Node, um, Clojure's spec library is another example.

**[04:30](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=270s)** These are, uh, approaches to testing your software system where you're effectively trying to produce a single, uh, test case that, that falsifies the invariant that you wanna prove. And if you can find any, uh, contrapositive, then you can say this requirement is not met.

**[04:46](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=286s)** If you cannot, you have some high degree of confidence where the word high there is doing a little bit of heavy lifting because it depends on how well you write your tests.

**[04:54](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=294s)** But you can say with a high degree of confidence that the system does exactly what you're saying it does. Um, yeah. So a property-- We, we'll get a little bit more into property-based testing and PBTs a little later.

**[05:09](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=309s)** But this is the first step of many we're taking to actually take these structured natural language requirements and then tie this with a through line all the way to the finished code and say, if your code, if the properties of the code meet the initial requirements, we have a high degree of confidence that you have re-- uh,

**[05:27](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=327s)** reliably shipped the, the software you expected to ship. So with spec-driven dev, we take your prompt, we turn it into requirements, we pull a design out of that, we define properties of the system, and then we build a task list, and we go, and you can run your task list.

**[05:44](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=344s)** Effectively, the spec then becomes the natural language representation of your system. It has constraints, it has concerns, um, around functional requirements, non-functional requirements, and it's this set of artifacts, uh, that you're delivering.

**[05:57](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=357s)** So I don't think I have the slide in this deck, but ultimately, the way I look at spec is that it is, one, a set of artifacts that represent sort of the state of your system at a point in time T.

**[06:06](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=366s)** It is, two, a structured workflow that we push you through to reliably deliver high-quality software, and that is the requirements, design, um, and execution phases. And then [REDACTED:generic_id], it is a set of tools and, and, um, systems on top of that that help us deliver reproducible results where one example of that is property-based testing.

**[06:25](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=385s)** Another example of that, which is a little less obvious, but we can talk about later, is going to be... Um, I don't even know what to call it. Uh, requirements verification.

**[06:34](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=394s)** So we scan your requirements for over-ambiguity. We scan your requirements for, um,

**[06:40](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=400s)** invalid constraints, e.g., you have, uh, you have conflicting requirements, and we help you resolve those ambiguities using sort of classic, uh, automated reasoning techniques. Um, and I could talk a little bit more about sort of the, the features of Kiro.

**[06:55](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=415s)** I think that's maybe less interesting for this talk 'cause we wanna talk about spec-driven dev. We have all the stuff you would expect, though. We have steering, which is sort of memory and sort of Cursor rules.

**[07:04](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=424s)** We have MCP integration. We have, you know, image, yada, yada. Um, so we have ways to... And we have software hooks. Um, so let's talk a little bit about sharpening your tool chain, and I'm gonna take a break really quick here.

**[07:17](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=437s)** Uh, just pause for a moment for folks in the room who had maybe tried downloading Kiro, um, or something else, and just say, are there any questions right now before we dive into how to actually use Spec to achieve a goal?

**[07:32](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=452s)** No questions. It could be a good sign. Could mean I'm not, uh, talking about anything that's particularly interesting. So, um, I actually wanna, like, talk in some concrete detail here.

**[07:43](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=463s)** Uh, this is a talk I gave a few months ago on how to use MCPs in Kiro. And so one of the challenges that people who had tested out Kiro had, that might be a little easier to see, was that they,

**[07:56](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=476s)** um, they felt that the flow we were pushing them through was a little bit too structured. Like, you don't have access to external data. You don't have access to the, to all these other things you want.

**[08:06](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=486s)** And so one thing that we said on our sort of journey here towards opening your, um... Oh, you know what? It's out of order. Here's my nice AI-generated image.

**[08:15](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=495s)** So you can use MCP. Everybody here, I assume, is familiar with MCP at this point. But, uh, Kiro integrates MCP the same way all the other tools do. Uh, but what I think people don't do enough is use their MCPs when they're building their specs.

**[08:30](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=510s)** And so you can use your MCP servers in any phase of the spec-driven development workflow. That's gonna be requirements generation, design, um, and implementation. Um, and you can use...

**[08:42](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=522s)** We, we'll go through an example of each. So first of all, to set up a spec in Kiro is fairly straightforward. We have the Kiro panel here, which is a little ghosty.

**[08:52](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=532s)** Um, and then you can go down to your MCP servers and click the plus button. You can also just... My favorite way to do it is to ask Kiro to add an MCP, uh, and then give it some, some information on where it is, and it can go figure it out usually from there.

**[09:06](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=546s)** Or you just give it the JSON blob, and it'll figure it out. Once you have your MCP added, you'll see it in the control panel down here, and you can enable it, disable it, allowlist tools, disable tools, et cetera.

**[09:16](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=556s)** So you can manage context that way. Worth noting, changing MCP and changing tools in general is a cache-breaking operation, so if you're very deep into a long session, maybe don't tweak your MCP config 'cause it will slow you down dramatically.

**[09:29](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=569s)** But let's talk about, um, MCP and spec generation. So something I, the Kiro team uses Asana, um, for reasons I don't know, but it's our task tracker of choice.

**[09:42](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=582s)** Uh, but so one thing I wanna do is, uh, maybe go and say, "I don't wanna write the requirements for a spec from scratch. My product team has already done some thinking.

**[09:49](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=589s)** We've iterated in Asana to kinda break a project down." This is not always how things work, but sometimes how things work. So in this case, I have, I have a task in Asana...

**[09:58](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=598s)** Oh, no. I did the wrong thing. That's what I get for zooming. So I have this task in Asa- in Asana that says, "Add the view model and controller to this API."

**[10:09](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=609s)** In this case, this was a particular demo app that I can share in a few minutes, and we even had like, it's kind of peaking under here, but we had some details about what we wanted to have happen.

**[10:19](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=619s)** Now, I can go into Kiro and just say, "Start executing task XYZ URL from Asana." And Kiro's gonna recognize this is an Asana URL. I have the Asana MCP installed.

**[10:29](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=629s)** It goes and pulls down all the metadata there, um, da, da, da. So it's going to break out and from there start, um,

**[10:36](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=636s)** start determining what to work on. Um, oh, it's funny. These titles are backwards.

**[10:46](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=646s)** Basically, create a spec for my open Asana tasks. Again, go pull from Asana all the tasks, and then for each one, generate, um, requirements based on those tasks. So I think I had, like, six tasks assigned to me.

**[10:57](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=657s)** One is do user management, do some sort of, um,

**[11:04](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=664s)** uh, property management, da, da, da. It pulled them in, generated the requirements, and then in this case... Title is wrong. Apologies. Start executing task. This is, I wanna go and do the code synthesis for this.

**[11:16](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=676s)** Um, and I will take a quick break here to talk about how you can do this in practice. So for those of you who are, you know, following along in room, uh, feel free to fire up your Kiro, open a project, and then pick an, uh, an MCP server.

**[11:30](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=690s)** I'll share a few repos here really quick that you can play around with.

**[11:35](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=695s)** So I have an MCP server implemented. I have,

**[11:44](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=704s)** hmm, this Lofty Views, which I think implements the Asana. Um, and then these should all be public. Let me just double-check.

**[11:57](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=717s)** Yeah, okay. So for example, if you wanted to extend my... I have a Nobel Prize MCP, which curls. Gramps, unsurprisingly, there is a Nobel Prize API, um, so you can use uvx to install it, or you can git clone this Al Harris at Nobel MCP.

**[12:13](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=733s)** Uh, this is just one example. Another one here is if you wanna play around with the sample that's in the video, um, I have Al Harris at slash lofty views.

**[12:21](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=741s)** Um, I'll leave these both sort of up on the screen for a few moments for folks who do wanna copy the, uh, the URLs.

**[12:31](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=751s)** But while that is happening... Oh, no. Let's put you on the same window[clears throat]

**[12:48](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=768s)** So what I'll demo quick is the usage of an MCP to make, like, spec generation much easier or more reliable. So here I have... Let's see.

**[13:01](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=781s)** Got a lot of MCPs. Which ones do I actually wanna use?

**[13:11](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=791s)** Let's use the GitHub MCP. Oh, no. Ignore me.

**[13:22](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=802s)** That's better. Okay, well, I have the Fetch MCP. So in this case, I could, for example, come in here and say, "Hey, I've generated a bunch of tasks here, this lofty views app."

**[13:33](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=813s)** This is basically a very simple CRUD web app. Um, but I want Kiro to,

**[13:41](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=821s)** uh, use the Fetch MCP to pull examples from similar products that exist on the internet. You could also use, you know, Brave Search or Tavily Search MCP servers, but in this case, I'll just use Fetch 'cause I've got it enabled.

**[13:54](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=834s)** Um, so let's say... Oh, actually we can run the web server and use Fetch. That's a good example.

**[14:21](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=861s)** This is one example of, you can, at any point in the workflow generating a spec, go through and, um,

**[14:26](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=866s)** you know, use your MCP servers to get things working. Oh, no. This is what I get for not using a project in a while.

**[14:35](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=875s)** Uh, we'll cancel that. We can actually do something a little more interesting, which is a separate project I've been working on. Um, so I've been working on a, an AgentCore agent, and that might be...

**[14:47](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=887s)** I, I know the project works, which is the reason I'll fire it up here. What did I call it?

**[15:04](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=904s)** Well, maybe we'll do live demos at the end.

**[15:07](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=907s)** So that's sort of like the most basic thing you can do with Kiro is just use MCP servers. But any tool uses MCP servers. I actually don't think that's particularly interesting.

**[15:16](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=916s)** So let's say in sort of this process of trying to sharpen our, our spec-driven dev toolkit, we've finished up with the two hundred grit. We've added some capabilities with MCP.

**[15:25](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=925s)** It's useful, but it's not gonna be a game changer for us. I wanna come in here and actually get it up to the four hundred grit. Let's get, start to get a really good polish on this thing.

**[15:33](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=933s)** I wanna customize the artifacts produced because you've got this task list, you've got this requirements list, and I don't agree with what you put in there, Al. Um, you could say that, a lot of people do, and I...

**[15:43](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=943s)** That's a, a great starting point. So here's something I heard earlier in the week at, um, uh, you know, earlier in the conference, is that people like to do things like use wireframes in their mocks.

**[15:54](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=954s)** Um, use wireframe mocks because in your specs are natural language, using specs as a control surface to explain what you want the system to do. Uh, therefore, I wanna be able to actually put UI mocks in here.

**[16:05](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=965s)** So the trivial case is that I just come in here and say, Kiro's asked me here, "Does, does the design look good? Are you happy?" And I said, "This looks great, but could you include wireframe diagrams in ASCII for the screens we're going to build here?"

**[16:17](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=977s)** I'm adding... This is again from that lofty views thing. I'm adding a user management UI. But I wanna actually see what we're sort of proposing building, not just the architecture of the thing.

**[16:27](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=987s)** So Kiro's gonna sit here and churn for a few seconds, but you can add whatever you want to any of these artifacts because they're natural language. So they're structured, which means we want some re, re, um, some sort of, uh, reproducibility in what they look like, but ultimately, what they look like doesn't matter 'cause we've got the,

**[16:43](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1003s)** the any machine here, the agent sitting that can help translate it to what it needs to be. So Kiro's churning away here. It's thinking, thinking, and then it's gonna spit out these, uh, text-wrapped ASCII diagrams.

**[16:55](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1015s)** I'll fix the wrapping here in a second in the video. But ultimately, like,

**[17:01](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1021s)** you know, it does whatever you want. So if you want additional data in your requirements, you can do that. If you want additional data in the design like this, uh, you can easily add that.

**[17:13](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1033s)** Here we've got sort of these wireframes in ASCII that help me sort of rationalize what we're actually about to ship. Um, and then I can again continue to chat and say, "Actually, in the design, I don't want, um, you know, maybe I don't want this Add User button to be up at the top the entire time," in

**[17:27](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1047s)** which case I could chat with it to make that change easily. And now we're on the same page up front instead of later during implementation time. So we've again sort of left shifted some of the concerns.

**[17:37](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1057s)** Um, so that's one example. You know, I wanna add UI mocks to the design of a system. Another example, though, could be this, um... Oh, this is a just quick snapshot of the end state there, where now my design does have these UI mocks.

**[17:51](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1071s)** Um, but another example that I actually like a little bit more is this, uh, including test cases in the definition and tasks. So today, the tasks that Kiro will give you will be, will be kind of the bullet points of the requirements and the acceptance criteria you need to hit.

**[18:05](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1085s)** But I wanna know that at the end state of this task being executed, we have a really crisp understanding that it is correct. It's not just, like, done. 'Cause the a-- anybody who's used an agent can probably testify that, um, the LLMs are very good at saying, "I'm done.

**[18:20](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1100s)** I'm happy. I'm sure you're happy. I'm just gonna be complete." Oh, the... Yeah, the tests don't pass, but they're annoying. I tried [REDACTED:generic_id] times to get them to work.

**[18:26](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1106s)** I'm just gonna move on. Um, no, I don't want that. I wanna actually know that things are working. So in this case, I've asked Kiro to, um, include explicit unit test cases that are going to be covered.

**[18:36](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1116s)** So my task here, for example, in create, creating this AgentCore memory checkpointer is going to have all the test cases that need to pass before it's complete, and then I can use things like agent hooks to ensure those are correct.

**[18:47](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1127s)** We'll run this, uh, sample a little later in the talk. Um, this is the thing I'm ready to demo

**[18:53](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1133s)** Uh, yeah, so this is another example where you can-- Again, you're, you're working on your tool bench, you're sort of... You have all these capabilities and primitives at your control, and you can tweak the process to work for you, not just the process that I think is the best one.

**[19:08](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1148s)** And then sort of last but not least, the eight hundred grit. At this point, we're getting a final polish on the tool. Uh, we might be stropping next, but we wanna, y-you know, you can iterate on your artifacts, but you can also iterate on the actual process that runs.

**[19:22](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1162s)** So one thing you might have, and I do this a lot, is I'll, I'll be chatting with Kiro and I say, "Hey, I want to, um..." In this case, I wanna add memory to my agent in AgentCore.

**[19:34](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1174s)** Um, let's dump conversations to an S3 file at the end of every execution. Kiro's gonna say, "That's great. I know how to do that. I'm gonna research exactly how to do that thing.

**[19:43](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1183s)** I will achieve this goal for you." But ultimately, what I've done is actually introduce a bias up front, which is I'm steering the whole agent. It's using S3 as the storage solution just because maybe I'm familiar with it, but it's probably not the best way to go about it.

**[19:57](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1197s)** So then after it had synthesized the design and all the tasks and all this stuff, I came back and said, "Well, like, we don't need to stick to this rigid spec-driven dev workflow that I've-- that has been defined by Kiro."

**[20:07](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1207s)** I can ask for alternatives. Like, is this the idiomatic way to achieve session persistence? I-I don't know. Maybe there's a better way. Maybe if we're talking AWS services, S3, it's Dynamo or yada yada.

**[20:18](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1218s)** Uh, Kiro's gonna come in here and say, you know, "Good question. Uh, da, da, da. Let me research." It's gonna go through, call a bunch of MCP tools that I've given it access to.

**[20:27](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1227s)** This kind of ties back to that you should be using MCP. And then it comes back with this recommendation that I didn't know was a feature, which is AgentCore memory.

**[20:36](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1236s)** Um, it says it's more idiomatic and future-proof. That maybe is TBD and should be checked a little closer. Um, but, uh... Or you could use S3, which is the thing you recommend.

**[20:47](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1247s)** Now, actually, I, I bet there's far more than two options here. So you could probably keep asking the agent, are there other options, yada yada, and it would go and continue to investigate.

**[20:55](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1255s)** But you should not lock yourself into the rigid flow that is sort of the starting point here. Um, yeah. So that, that's actually, I think, it for my deck.

**[21:04](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1264s)** Um, what I will talk about is let's just run through that sample I just had up there, which is that, um...

**[21:15](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1275s)** So basically, let me delete, delete it, and I'll just do a live demo of sort of specs in Kiro and how we can fine-tune things a little bit. So this project is a Node.js app.

**[21:29](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1289s)** It is a, um, it's a CDK... A-again, I'm not trying to sell more AWS. This is just the technologies I'm familiar with, so I can move a lot more quickly.

**[21:39](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1299s)** So I wanted to know a little bit about AgentCore, which is a new AWS offering. And as somebody building an agent, I should probably be familiar with it, so.

**[21:46](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1306s)** And I'm not familiar enough with it, so I've got-- we've got some other people here who know a lot about it, so gonna put my hand up a little bit and, you know, you caught me.

**[21:54](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1314s)** So I set up a CDK stack, which is just, um, you know, IaC technology to deploy software. I'm familiar with it and I love it. Uh, so I have a stack here that lets me deploy whatever an AgentCore runtime is.

**[22:07](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1327s)** I don't know. I asked Kiro to do it. We vibe coded this part. So we vibe coded the general structure. We got an agent. We got IaC set up.

**[22:14](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1334s)** I then vibe code added commitlint. I added Husky, a few things like this that I like for my own TypeScript projects, um, Prettier and ESLint, I think. So we've a basic product here, or like a basic project here that I know I can deploy to my personal AWS account.

**[22:29](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1349s)** Um, now I'm gonna come in here and... Oh, and then importantly, this is super important because I don't know how the hell AgentCore works. And I could go read the docs, but the docs are long and they're complicated, and I'm really just trying to build out a POC to, to, like, learn about it myself.

**[22:44](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1364s)** So I added two MCP servers. Oh, no, maybe I didn't. Let me check. Oh, okay. Yes, sorry. Buried down here at the bottom. So this is my Kiro MCP config.

**[22:59](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1379s)** I added one important MCP server here, which is the AWS documentation one. There's other ways to get documentation. You can use things like, um, Tessl level seven. But in this case, this is vended by AWS, so I have some confidence that it might be correct.

**[23:13](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1393s)** So I used this to help the agent have knowledge about sort of what technologies exist, and I think I used Fetch quite a bit as well. So these are the two sets of, um...

**[23:24](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1404s)** These are the two steps-- sets of, uh, MCP servers I provided the system. That's great. Move on.

**[23:32](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1412s)** Um, so... And I'll just rerun this from scratch. So what I had done yesterday evening or maybe the evening before was I sat down and I have this system sort of basically working, and now I wanna start doing spec-driven development.

**[23:48](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1428s)** So I wanna add this, uh, session ID concept, and then I wanna read/write conversation to an S3 file, blah, blah, blah. This is the whole sort of bias thing I showed you earlier.

**[23:58](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1438s)** We're gonna fire that off through Kiro. It's gonna start running, uh, chugging away, and then it's gonna, you know, see if the spec exists. Uh, okay, the folder does exist.

**[24:07](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1447s)** It's probably gonna realize there's no files there and start working away. But, um, from here, I'll sort of live demo. It's gonna read through require-- It's gonna read through existing docs.

**[24:17](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1457s)** It's gonna read through existing files, gather the context it needs, churn away. Um,

**[24:23](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1463s)** but in a moment, once it generates sort of the initial requirements and design, I am gonna challenge it to use its own, you know, MCP servers. I want you to go and do some research on the best way to do this and provide me some proposals.

**[24:35](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1475s)** Um, and this is why I was hoping to get the clip-on mic working, 'cause I've gotta set this down for a moment.

**[25:05](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1505s)** Okay. So, you know, I don't know if this is the best way to do this. Um, go read docs, go use Fetch, da, da, da. It's gonna keep kinda churning away here, and then come back to me after it's probably got a few ideas and proposed it.

**[25:17](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1517s)** But, um, this is an example of me just using additional capabilities. Uh, use Fetch, use the docs MCP, use whatever you can to get the best information, and don't take at face value the things that I said.

**[25:30](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1530s)** These are usually things we have to prompt pretty hard to get the agent to do, but if you're doing it in real time, it works fairly well. Um, again, the agent...

**[25:37](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1537s)** All of these agents are gonna be very easy to please, so, you know, just 'cause I said something in the steering docs, it may or may not actually be the most important thing from the agent's perspective down the road.

**[25:48](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1548s)** So, you know. Okay, so it's done a little bit of research. It understands the LangGraph, which is the agent framework we're using, already has this knowledge of persistence. Um, da, da, da.

**[26:00](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1560s)** And actually, in this case, it didn't find... It did not use the MCP for, uh, AgentCore docs. It didn't find that A- AgentCore has this knowledge of persistence. Um, so maybe, like, let's assume I don't...

**[26:11](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1571s)** I still don't know that exists because I didn't dry run this a few days ago. Um, we might have to find that later in the design phase. So the first thing it's gonna do is kind of iterate over all my requirements here.

**[26:21](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1581s)** Um, you know, change the requirements based on what it now knows about LangGraph and how it can natively integrate with the, uh, checkpointing, but it's still really crisply bound to this, like, S3 decision that I made implicitly in the ask.

**[26:34](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1594s)** Um, so that is just something to be aware of. Any- anything you put in the prompt is effectively grounding the agent, um, for better or for worse. I see it's still iterating.

**[26:45](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1605s)** So yeah, comes through, says, "Does this look good?" We change da, da, da. I'm gonna say, "Looks great. Let's go to the design phase." So now Kiro's gonna take my requirements and take me into the design phase of this project.

**[26:55](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1615s)** I can make this so things are a little bit bigger.

**[27:00](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1620s)** But, um, here's an example of what I meant by these EARS requirements. So the user story here is, as a dev, I wanna implement a custom S3-based checkpointer so the agent can use LangGraph's native persistence mechanism with S3.

**[27:13](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1633s)** Great. That sounds reasonable to me as a person, you know, sort of co-authoring these requirements. This here, this sort of when-then-shall syntax, this is the EARS format, and the structured natural language is really important for us to pass this through non-LLM based models and give you more deterministic results when we parse out your requirements.

**[27:33](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1653s)** 'Cause ultimately, our goal is to actually use the LLM for as little... Not as little as possible, but less and less over time. We wanna use classic, uh, automated reasoning techniques to give you high-quality results, not just, you know, whatever the latest model is gonna tell you.

**[27:45](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1665s)** Um, so Kiro's gone through, spits out a design doc. Let's actually just look at this in markdown.

**[27:53](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1673s)** This... Sure, you got a server, da, da, da. Checkpointer, it goes to S3. That makes sense. Pseudocode. Again, in a real scenario, maybe I read this a little bit more closely.

**[28:05](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1685s)** And what's actually... This is the new thing we shipped in, um, on the seventeenth, is that now Kiro's going to go through and do this formalizing requirements for correctness properties.

**[28:15](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1695s)** Um, and so right now, what the system is doing is it's taking a look at those requirements you generated, uh, the requirements we agreed upon with the system earlier.

**[28:23](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1703s)** These look good. I agree with them, yada, yada. It's taking a look at the design, and it's extracting correctness properties about the system that we wanna run property-based testing for down the road.

**[28:32](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1712s)** This is something that may or may not matter for you in the prototyping phase but should matter for you significantly when you're going to production. Because if these properties are correct and these properties are all met, the system aligns one-to-one with the input requirements you provided.

**[28:46](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1726s)** Um, yeah. So while this is chugging away, any questions yet? Any folks kinda

**[28:53](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1733s)** curious about this?

**[28:55](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1735s)** Um, yeah.

**[28:56](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1736s)** Oh. We're hearing them there.

**[28:59](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1739s)** Um, what would you say is the main difference between planning mode that Cursor has?

**[29:05](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1745s)** Uh, I haven't used the planning mode in a couple of weeks, so it's... I'm... Things move so fast, it's a little wild. Um, but I think ultimately, uh, what we would say is that Kiro's spec-driven dev is not just LLM driven, but it is actually driven by, like, a structured system.

**[29:21](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1761s)** Um, and so planning mode, I'm not sure if there's actually, like, a workflow behind it that takes you through things. But, um, yeah, this is our take on it, for sure.

**[29:31](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1771s)** I'm not familiar enough to give, like, a more concrete example, unfortunately.

**[29:34](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1774s)** Well, pretty similar. I mean, it doesn't give you, like, this... I think that this tool is cool.

**[29:38](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1778s)** Mm-hmm.

**[29:38](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1778s)** It's, it's bringing you to the point, it's cool. But, uh, what Cursor does is to basically give you a plan. That's it.

**[29:46](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1786s)** Just an execution plan.

**[29:47](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1787s)** Right.

**[29:47](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1787s)** Okay.

**[29:48](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1788s)** Yeah.

**[29:48](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1788s)** Oh, I see. So I think that the fundamental difference there, uh... Does that plan get committed anywhere, or is it just ephemeral?

**[29:57](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1797s)** Uh, it's kind of [inaudible].

**[29:59](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1799s)** Okay. So what I want over time is not, is not just how we make the changes we care about, but it is actually the documentation and specification about what the system does.

**[30:09](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1809s)** Um, so the long-term goal I have is that as Kiro, we are able to do sort of a bidirectional sync. That is, as you continue to work with Kiro, you're not just accruing these sort of task lists.

**[30:21](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1821s)** Uh, and so I'm just gonna say go for it to go to the tasks. Um, but we're not just accruing task lists, but actually, if I come back and, let's say, change the requirements down the road, we will mutate a previous spec.

**[30:32](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1832s)** So I'm looking at really just a diff of requirements, which, as you go through the greenfield process, you're gonna produce a lot of green in your PRs, which is maybe not the best, 'cause then I'm just reviewing [REDACTED:generic_id] new huge markdown files.

**[30:43](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1843s)** But on the next time or the subsequent times that I go and open that doc up, I want to be seeing, "Oh, you've actually r- you know, you've relaxed this previous requirement.

**[30:53](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1853s)** You've added a requirement, and that actually has this implication on the design doc." Um, that is the process the Kiro team internally uses to talk about changes to the Kiro system.

**[31:01](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1861s)** So we review... Our design docs have, in general, been Uh, replaced by spec reviews. So we will, you know, somebody will take a, a spec from markdown, they'll blast it into our wiki basically using an MCP tool we use internally, and then we'll review that thing and comment on it in a, in sort of a design session

**[31:20](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1880s)** as opposed to, you know, this markdown file or a wiki from scratch. Um, so it becomes sort of if, uh, well, it's actually not like an ADR because it's not point in time.

**[31:30](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1890s)** It is like this living documentation about the system. Um, but yeah. Yeah. Thanks for the question. There's one over here.

**[31:39](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1899s)** Um, this may be more a spec-driven development question, but are there like, like, is there like a template for a set of files that you fill out? Like right now you're in the design.md.

**[31:51](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1911s)** Mm-hmm.

**[31:52](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1912s)** Are there like... Is this, is the design.md the spec and it's a single doc or are there like-

**[31:59](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1919s)** Oh, great question. So the-- Yeah, the question was, um, are there, uh, and correct me if I'm wrong here, but question is, are there a set of templates that are used for the system?

**[32:08](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1928s)** And is the question you're driving at, can you change the templates or is just are there? Okay. So the, yeah, question is, are there a set of templates? Um, there are implicitly in our system prompts for how we take care with your specs.

**[32:20](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1940s)** So you'll see here at the top nav bar here, right now we're really rigid about this requirement design task list phase, but we know that doesn't work for everybody.

**[32:28](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1948s)** For example, if you're starting-- We get this feedback from a lot of internal Amazonians actually, that I wanna start with a... I have an idea for a technical design, and I don't necessarily know what the requirements are yet, but I know I wanna make...

**[32:39](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1959s)** Maybe design is even the wrong word. I wanna start with a technical note. Like I wanna refac- This comes up a lot for refactoring actually. Um, so I wanna refactor this to no longer have a dependency on, um, here's a good example.

**[32:54](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1974s)** Here we use a ton of mutexes around the system to make sure that we're locking appropriately when the agent is taking certain actions because we don't want different agents to step on each other's toes.

**[33:02](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1982s)** But maybe I wanna challenge the requirements of the system so I can remove one of these mutexes, uh, or semaphores I should say. Um, so I might start with something like a technical note, and then from there sort of extract the re- the requirements that I wanna share with the team and say, "Hey, you know, I had

**[33:17](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=1997s)** to kind of play with it for a little while to understand what I wanted to build, but I still wanna generate all these rich artifacts." So today it's this structured workflow.

**[33:25](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2005s)** We're playing a lot around with making that a little bit more flexible. But the, the structure is important because the structure lets us build reproducible tooling that is not just an L- So I think that that's an important distinction we make, is that our agent is not just an LLM with a workflow on top of it.

**[33:40](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2020s)** The back end may or may not be an LLM, or it may or may not be other neurosymbolic reasoning tools under the hood. Um, and so we, we try to keep that distinction a little bit clear, uh, that you're not just talking to like Sonnet or Gemini or whatever.

**[33:54](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2034s)** You're talking to sort of an amalgam of systems based on what type of task you're executing at any point in time. Um, although when you're chatting, you are talking to just an LLM. [laughs]

**[34:04](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2044s)** Um, but yeah, so we have a template for the requirements. We have a template for this design doc because there's sections that we think are important to cover. Um, and again, like if you disagree and you're like, "I don't care about the testing strategy section," just ask the agent to do it.

**[34:19](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2059s)** And similarly, the task list has, is structured because we have sort of UI elements that are built on top of it as well, is like task management and, um...

**[34:27](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2067s)** Do we have-- We'll get there when we do some property-based testing, but, um, there's some additional UI we'll add for things like optional. You can have optional tasks and stuff like that.

**[34:38](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2078s)** And so we, we need the structure there for our, uh, task list LSP to work, for example. Um, yeah, thank you for the question. Anything else before we truck on?

**[34:50](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2090s)** Cool. Uh, I may need somebody to remind me what we were doing. Oh, that's right. So we went through and we synthesized the spec for adding memory and some amount of persistence to my agent.

**[35:02](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2102s)** By the way, I didn't introduce you to this project. This project is called Gramps. It is, uh, it is an agent that I'm deploying to AgentCore to learn about it.

**[35:10](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2110s)** I mentioned that, but what I didn't tell you is that is, it is, uh, a dad joke generator. A very expensive one since we're powering it via LLMs. But effectively, you're a dad joke generat-generator.

**[35:25](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2125s)** Jokes should be clean. They should be based on puns, you know. Obviously, bon-bonus points if they're slightly corny but endearing, um, yada, yada. So we're deploying this to the back end.

**[35:34](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2134s)** So the reason I want memory is because every time I ask the dad joke generator for a joke, it gives me the same damn joke, and that's just super boring, and my kids are not gonna be excited about that.

**[35:43](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2143s)** So I want memory so that as I come back for the same session, I get different jokes over and over again. Um, that's the context on the project. So we've come through here and we actually said we generated this thing.

**[35:54](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2154s)** We did the task list. I said, "Hey, is this the idiomatic way to do it?" But what I know is that we didn't actually, uh, we're not using AgentCore's memory feature, which is probably a big oops.

**[36:05](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2165s)** Um, and so, you know, quick show of hands, do we wanna make the mistake and go all the way to synthesis and deployment, or should we fix it now?

**[36:11](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2171s)** Who wants to fix it now 'cause we know better? No, I wanna make the mistake. Let's keep on trucking. I, I had [REDACTED:generic_id] yeses in a room full of nothing.

**[36:19](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2179s)** So we're gonna make the mistake and then come back and fix it later. So, uh, let's say run

**[36:26](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2186s)** all tasks in order. Uh, the reason I mention in order, which seems very specific, is because this is a preview build of Kiro. Um, and so somebody just added to the system prompt, "I should only do one task at a time," and I found that if I say run all tasks, it thinks I somehow mean do them

**[36:45](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2205s)** all in parallel. So we'll-- that'll be fixed before these changes get out to production. So Kiro's gonna keep kinda going through here and chewing away on the system in the back end.

**[36:54](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2214s)** Um, it has steering docs that explain how to do its job. It has, which I guess I should show you guys, steering again is like memory. So I have some steering on how to do commits, uh, you know, how I like to have commits, but also steering on things like how do you actually deploy this thing?

**[37:10](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2230s)** Um, how do you deal with AgentCore? And then how do you run the commands that are necessary for you to deploy this to my local dev account? Um, and th-those are mostly just an example again of sharpening your tools.

**[37:21](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2241s)** Like, uh, I went through this kinda painful process of figuring out Oh, you know, you have to use this parameter on the CDK, y- the CDK command. You have to use this flag, otherwise it doesn't work correctly.

**[37:32](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2252s)** And so once I go through that pain of learning, I just say, "Kiro, write what you learned into a steering doc," and it will usually do a very good job of summarizing.

**[37:39](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2259s)** Um, and so it generated automatically this AgentCore LangGraph workflow MD file. Um, yeah. So I mean, it's just gonna kinda go away here and truck, truck on and do its job, and we can watch it in the background.

**[37:52](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2272s)** But in the interim, um, I think at this point we're at a pretty flexible spot. Uh, so for folks who want, feel free to use Kiro, try out spec-driven dev on your own.

**[38:00](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2280s)** I'm gonna keep just kind of running this in the background and taking questions and comments, but that's kind of it for the scheduled part of today.

**[38:09](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2289s)** Yep.

**[38:10](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2290s)** How does Kiro work for, like, existing large code bases or this-

**[38:14](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2294s)** Yeah.

**[38:15](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2295s)** That.

**[38:16](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2296s)** Yeah. Question was, how does Kiro work for large and existing code bases, basically the brownfield use case. Uh, and the answer is, it depends on what you're trying to do.

**[38:23](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2303s)** Um, for spec-driven dev, you can ask Kiro to do research into what already exists. So when you start a new spec, it will usually start by reading through the f-- the working tree.

**[38:31](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2311s)** Um, but the agent is generally starting from a, a scratch perspective, right? It needs to understand the system. Um, in practice, what that means is that you're going to end up with a bunch of things like if your system already had good separation of concerns, uh, your-- the components in your system are highly cohesive, and they're sort

**[38:49](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2329s)** of-- or highly coherent and highly cohesive, it's gonna have a great job, right? It's gonna be able to say, "This is the module that does this thing. I don't need to keep eighteen things in my context to do my job," and it's gonna do well.

**[39:01](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2341s)** Um, if you, uh, let's just take a, an example that's off the top of my head. If you were trying to launch an IDE very quickly, uh, leading up to an AWS launch, and you, um, you know, took a lot of tech debt along the way that you need to unwind, and, you know, nobody here would do

**[39:17](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2357s)** that, I'm sure. But, um, in case you did that like me, then your agent might actually have a much harder time traversing the code base in the same way that a dev would, right?

**[39:26](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2366s)** So, uh, from just kind of that perspective, the more reliable things like your test suite are and the more understandable things like module separation and sort of decomposition of concerns are, the better the agent will do.

**[39:38](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2378s)** Um, and reverse is true, of course. Now, for things like, uh, understanding the code base, this is a bad example because this is a very small code base. But, uh, we do have things like, you know, code search and workspace, um, uh, I don't know what to call these, context providers.

**[39:59](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2399s)** Um, so you can come in here and just say, "I wanna do code." Oh, what is it?

**[40:06](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2406s)** I might have turned this off, actually. Oh, I did turn it off because the code base isn't big enough. We'll do things like indexing in the background so the agent, like, you can do semantic search over what you've got, um, if you're just chatting.

**[40:18](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2418s)** But in general, uh, Kiro should go in and do sort of background search to figure out how to do its job. Like, as the code base scales up, it's gonna be less-- do probably less well overall, but that's one thing we're working on as a team.

**[40:31](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2431s)** Yeah. Did that answer your question, or did I kinda glance off the side a bit?

**[40:36](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2436s)** Yeah, I think I got it.

**[40:36](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2436s)** Okay, cool. Anybody else?

**[40:40](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2440s)** With the, uh, uh, repo size.

**[40:44](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2444s)** Uh, how long are you willing to wait for indexing to complete? [laughs]

**[40:49](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2449s)** Uh, so one example I have is that the Code - OSS, um, if it's not supremely obvious by looking at it, Kiro is a CodeOSS fork, just like, you know, Cursor and Windsurf.

**[40:59](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2459s)** Um, one of the challenges we've had is the Code - OSS code base is very large, fairly large. There's other big ones out there, but that's kind of my large code base because I'm not forced to get to work in it fairly frequently.

**[41:13](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2473s)** Um, and so there, there's definitely some perceived slowdown when you're dealing with something large like that, especially when you talk about code base indexing. It's a very active area of work for us, though.

**[41:23](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2483s)** So we're trying to do things like, um, either remove indexing from the critical path so that you're not waiting there on some kind of slowed down render thread because indexing is running.

**[41:34](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2494s)** Um, but in practice, there should not be. I mean, again, the agent may practically do less well, but we're gonna be talking in a couple weeks at re:Invent about how some of the temporal features in Kiro were built via spec in a code base we did not understand particularly well because we're just not VS Code devs.

**[41:51](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2511s)** Um, and Kiro did a fine job of it. But again, that's a testament to the fact that code base is reasonably well, um, structured. And, like, if you've taken the time to understand how it works, it's very understandable.

**[42:04](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2524s)** If you've not, it will-- might be a little bit opaque to, to stare at.

**[42:09](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2529s)** Yep.

**[42:10](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2530s)** Uh, in terms of indexing, is this like just, just putting, um, uh, as, as, as much information from the code base into context, or it just-

**[42:19](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2539s)** Mm-hmm.

**[42:19](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2539s)** Is there a way to, like, create some kind of, like, vector database of all the, uh, uh, code base and then, like, query it? Or just-

**[42:30](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2550s)** Yes. Um, so the question was, what do you mean by indexing? Um, 'cause indexing can mean a bunch of different things. And what I mean is that, um, the agent is actually not provided the index.

**[42:42](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2562s)** We wanna keep the agent context as small as possible. We use the, uh, the index for most, like, secondary effects. Things like if you're doing a, uh, a code search or if I do something like search for, um, pound, uh, what's a file in here?

**[42:58](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2578s)** Issue server. Like, we use it more for these types of UI, um, than giving it to the agent because the agent does... This is sort of anecdotal and based on our benchmarks, does better when given less context, but given the tools to understand where to go find things.

**[43:13](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2593s)** Um, something we've heard a lot about is sort of incremental disclosure here at this conference, and that's, again, we don't wanna load too much at the beginning of the context and conversation with the agent.

**[43:21](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2601s)** We want the agent to self-discover the right context for the task. Yeah.

**[43:26](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2606s)** Thank you. Yep.

**[43:29](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2609s)** You guys managing session length? Like, is there any kind of compression or pruning or offloading? The regular cap [audio glitching]

**[43:36](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2616s)** Yeah. So, um, the question was how do we manage session length? We have no incremental pruning today or incremental summary. Um, you basically just accrete context until you hit your limit, which I think right now I'm on auto, which has like a two hundred K token limit, um, similar to the Sonnets.

**[43:54](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2634s)** Um, uh, so we don't have a very sophisticated algorithm here yet. We've looked at a few things, but our number one concern actually is, um, prompt caching hit rate.

**[44:04](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2644s)** And so in a normal use case, I can achieve something like ninety, ninety-five percent cache token usage here on per turn, which means that my interactions are very fast.

**[44:13](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2653s)** And that's-- or they're much faster than the alternative, which is I'm sending one hundred and sixty K tokens to b- to Bedrock cold. Um, so that's one of the reasons we've actually not done much experimentation with incremental summary.

**[44:25](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2665s)** Um, our summarization feature exists when you hit the cap. It's not great. It's something we're trying to, uh, ship an improved version very, very shortly, um, e.g., in the next couple of weeks, which should be faster.

**[44:38](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2678s)** Today, it's like a one-off operation that can take up to thirty or forty-five seconds, which is a horrendous experience. We're hoping to fix that here and make it sort of a real-time experience.

**[44:48](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2688s)** Just as a follow-on to that-

**[44:49](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2689s)** Yep

**[44:50](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2690s)** ... managing statefulness between sessions then, is that how you-- while you're relying on this area of being made it spec-driven [audio glitching]

**[45:01](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2701s)** So sort of. Um, that is not the only reason. I mean, the spec-- the spec-driven dev is less to do with performance and more to do with reproducibility and accuracy of the agent.

**[45:13](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2713s)** Um, because if we can give you the right result, the, the, the way I, and I think that we talk about it internally as this team is, if I spend ten seconds giving a prompt to the agent and then it goes off and it gets it wrong, it's like, eh, it's kinda no skin off my back, right?

**[45:29](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2729s)** I burned however many tokens and, you know, a couple cents of credit usage with whoever my LLM provider is, but I spent ten seconds generating a prompt. If I spend five to ten minutes with the system producing a detailed design doc, or let's just say even a detailed set of requirements, I want it to do a fairly

**[45:47](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2747s)** good job. If I spend an hour generating a design doc, reviewing it with my team, and then synthesizing from that, I want it to get it right. So the goal necessarily is not just latency, but actually accuracy when we talk about that.

**[46:00](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2760s)** Yeah.

**[46:00](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2760s)** So it's a both/and. You need to do both. But, um, spec comes more from a con-- uh, the goal to have, um, highly reproducible output.

**[46:12](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2772s)** I'm gonna go over here first and then you.

**[46:14](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2774s)** Yeah. How do each of these task agents pass context to each other? And then are you only supposed to run this, this parent task? Because it just finished all like [REDACTED:generic_id] point one, [REDACTED:generic_id] point two, [REDACTED:generic_id] point [REDACTED:generic_id], but then it still thought that [REDACTED:generic_id] point one wasn't done and ran that and [REDACTED:generic_id] point two.

**[46:30](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2790s)** Oh, did it?

**[46:31](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2791s)** Yeah. Well, no, mine right-

**[46:32](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2792s)** Oh, okay. Yeah, yeah. Um, so if you--

**[46:39](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2799s)** The, uh, the question is if you're in the UI and you're like running tasks, and I can just kinda pull up my task list here. Um, so if I just hit start, start, start, each of these is going to be a new session, which means the context is completely unique.

**[46:52](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2812s)** Um, personally, I like to just... if I can-- if I've got the context space to afford it, I just say do all the tasks 'cause I find that more understandable, and I think I actually get better performance.

**[47:01](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2821s)** But by default, each task will be a new session that has no shared context with the previous ones. So the session is effectively just seeded with your specification and then, like, here you're working on a spec that does all this stuff, block of text, um, and you are doing this task, da, da, da.

**[47:18](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2838s)** Don't do any other tasks. Just do this. Um, so that sounds like a bug. Um-

**[47:22](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2842s)** There has been a sub-agents for, for certain things.

**[47:25](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2845s)** We don't have sub-agents yet in Kiro. Some we're working on. Yeah. Yeah, 'cause I mean, ideally, right, if we click on task [REDACTED:generic_id], and I've got [REDACTED:generic_id] [REDACTED:generic_id] [REDACTED:generic_id] [REDACTED:generic_id] [REDACTED:generic_id] [REDACTED:generic_id] and they're w- separated, there's no good reason they couldn't have different systems working on them.

**[47:38](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2858s)** Yeah. Uh, right here.

**[47:42](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2862s)** We do have in the Kiro CLI custom agents that you can also run off.

**[47:47](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2867s)** Yeah. Kiro CLI has a concept of custom agents, um, which can be run sort of as a task. Um, and it's something we're playing with right now in Kiro Desktop.

**[47:55](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2875s)** Um, and I think you have another one.

**[47:57](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2877s)** Yeah. I'm sorry if I missed this, but in the spec folder, um, as you do more and more of these tasks over time-

**[48:05](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2885s)** Yep

**[48:06](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2886s)** ... is it, is it just all in one design requirements tasks, your whole project is defined there, or is it, is it grouped by like-

**[48:13](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2893s)** Oh, that's a good question. Um, yeah, so I will have many... I will have, uh... The question was, as you do more, you generate, let's say, more specs over time, are you sort of just creating one massive spec?

**[48:25](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2905s)** And no. Uh, let me open a different project.

**[48:48](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2928s)** Um, so this is, for example, the Kiro extension, which is like a 1P extension inside the Kiro IDE. This is where the agent itself lives. And so we have pruned some specs, but there are specs in here that we can talk through or I can just kinda demo.

**[49:02](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2942s)** Um, so these are-- The way I think about it is the spec sort of represents a feature or a problem area in the, in the project. And so, for example, I can blast this a little, uh, larger.

**[49:14](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2954s)** So for example, we have, um, like some of these are just tests. We've done things like, oh, could we have a prompt registry? Could we have a prompt registry file loader?

**[49:23](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2963s)** They may or may not make it all the way to production. Um, I want telemetry on the chat UI. So these are just like, somebody will go off and spend, or maybe represents a few days of work for an SDE.

**[49:34](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2974s)** Um, AGENTS.md support is a good one where we just, you know, I sort of said, "Research what AGENTS.md is and build it in the way you build steering in, like support in the same way."

**[49:43](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2983s)** The spec is fairly unlikely for us to come back and revisit in the future, so I may actually just delete it, um, which is what we've done with some of the older ones.

**[49:49](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=2989s)** But a good example of one that we might come back to is our message history sanitizer. So one thing we've had issues with or we had issues with early in the vel- the development of Kiro is that we would send these sort of invalid, um, sequences of messages because, let's say, the Anthropic API required tools to be

**[50:07](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3007s)** in the same order they were invoked in the responses, but the system wasn't doing that. So we built this whole sanitizer system that has a bunch of requirements around, um...

**[50:17](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3017s)** Let's see. Very specifically... Yeah. When conversation is validated, the system shall verify that each user input is either non-empty content or tool responses. So we had things where like empty strings would get passed in, but there was a tool response.

**[50:31](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3031s)** This is a good example where we've come in over time and actually just added, maybe not to the requirements, but to the, to the acceptance criteria of the requirements as new validation rules are uncovered.

**[50:42](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3042s)** Yeah.

**[50:42](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3042s)** So how do you handle, like, that? So for example, you have like-

**[50:47](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3047s)** Yep

**[50:47](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3047s)** ... telemetry up there.

**[50:48](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3048s)** Yep.

**[50:49](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3049s)** You add a feature that needs telemetry. Is it gonna go back and update that spec too or you're just-

**[50:53](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3053s)** It should, yeah. So if you... Usually you'll see... And let me just ask, uh,

**[50:58](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3058s)** a new chat here. Um. No, that's a terrible idea.

**[51:13](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3073s)** So let me... Back. So here I've asked, I've made a, in spec mode, I've made some requests to, um, add UI telemetry to the thing. I'll help you add it.

**[51:28](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3088s)** Let me first check if there's any relevant runbooks, then explore the code base and understand the implementation. It might go do a little bit of research here, da, da, da.

**[51:36](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3096s)** And then flip of a coin, again, it's an LM, so it may or may not discover the existing te- uh, spec. But ideally, it will, after doing its research, say there exists a spec already for things like UI telemetry.

**[51:49](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3109s)** I'm gonna go and amend that one. Um, and if it doesn't in this case, like I would come in and just ask it to, um, as sort of the operator for the system.

**[51:57](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3117s)** But over time, again, we want that to be easier for you as a user to not have to think about so much.

**[52:04](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3124s)** We can watch it while it chugs along.

**[52:10](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3130s)** Is there anything preconfigured in Kiro that makes it better to work with AWS? So trying to, you know.

**[52:18](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3138s)** No, not really. Um...

**[52:22](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3142s)** What was the question?

**[52:23](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3143s)** Oh, uh, question was, uh, is there anything in Kiro that is preconfigured to make it work better with AWS? No. Um, we are, uh, sort of purposefully, we're in, we are brought to you by AWS, which so, you know, uh, Andy Jassy and Jeffy B pay my check.

**[52:39](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3159s)** But, um, we're not like an AWS product that's deeply, deeply integrated with the rest of the AWS ecosystem. Now, that said, I still answer emails when somebody says, "Why is this other thing we built with AWS not working with Kiro?"

**[52:51](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3171s)** Yay. But, um, similarly, like if you're building on GCP or Azure, whatever, um, or you're running some on-prem system, the product should work just as well for you. That's our goal.

**[53:02](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3182s)** A good, a good answer potentially is the AWS documentation MCP server.

**[53:07](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3187s)** Yes.

**[53:08](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3188s)** So there are MCP servers that you can add into any of these specs that will make them better at working with AWS stuff.

**[53:14](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3194s)** Yeah, that's a good point. So like in this case, I actually had to add the AWS MCP documentation here. We could, of course, have natively bundled this, but I don't wanna ship this to customers who don't need it.

**[53:27](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3207s)** Yeah. 'Cause again, AWS is not the only docs that we might care about. Um, by the way, coming back to your question, so it did find the existing spec for telemetry.

**[53:35](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3215s)** It read it, it read different sections of it, and now it's actually making amendments to it, so we can follow the diff as it shows up here. So it's added new, uh, requirements, um, to the preexisting spec.

**[53:45](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3225s)** So this is effectively another case where we're mutating the system as opposed to just adding this sort of never-ending spiel of specs.

**[53:54](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3234s)** I guess what I'm, I'm wondering is like how does it know or decide where to put the spec? You know, if you break down your project into these different categories-

**[54:04](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3244s)** Yep

**[54:05](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3245s)** ... I would imagine like crossover.

**[54:07](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3247s)** Yeah, I mean, it's, that, that's sort of like software development in a nutshell though, right? Like how do you actually define the seams between different parts of your system, different concerns, the product.

**[54:17](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3257s)** Right. But if you want to like build something, like I have a task and it's gonna cost, require changing like [REDACTED:generic_id] or four things.

**[54:23](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3263s)** Yep.

**[54:23](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3263s)** You're gonna change [REDACTED:generic_id] or four specs and then run tasks across [REDACTED:generic_id] or four specs?

**[54:27](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3267s)** Oh, yeah, yeah. No, it should not do that. It would probably... So again, I don't have a good example offhand that we can do for that. But, um, my, my perspective would be that if you're working on something that is cross-functional...

**[54:38](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3278s)** Uh, by the way, the question was, um, if I'm working on something that, let's say I have a spec for security requirements and I have a spec for API design, uh, like the API shapes, and I have a spec for logging, and I am changing something in the API public interface that is a security-facing concern because we're

**[55:01](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3301s)** redacting logging PII. Um, I think that's maybe a semi-tangible use case, uh, that we can all imagine coming down from our governance teams. Um, I want to...

**[55:13](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3313s)** I would imagine that you either pick one of those to load the requirements into, or you create sort of a cross-functional spec. But that would come down to, I think, you as a, as an operator making that decision.

**[55:23](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3323s)** In much the same way that if I-- how you actually implement it might be you, you would not necessarily implement my PII, API redaction module as a standalone thing.

**[55:34](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3334s)** It's gonna be a cross-cutting theme across your code base, I'd imagine.

**[55:38](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3338s)** This is also a good example. There's like multi-root workspace came out when it went GA on Monday, and now you can like drive different... So like in your example, you just went through with like APIs and Auth and like even the front-ending.

**[55:50](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3350s)** You can bring in those projects if you have them separately and then still work [audio cuts out]

**[55:57](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3357s)** .

**[55:58](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3358s)** Yeah. Thanks, Brooke.

**[56:04](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3364s)** Uh, the mental model. If the spec generates the code after that, like what flow you can specify? How does that work?

**[56:12](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3372s)** Yeah. So, um, we have now synthesized effectively the spec. So we, we sat down, we defined the requirements, design, and task list. I've had Kiro now go through and run all the tasks in this spec.

**[56:25](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3385s)** So it ran them one at a time. It basically worked on small bite-sized pieces of work, uh, chunk by chunk. And then, uh, now this is done. So what we've actually produced is not just like the completed spec, but it went here into my agent, and it did a few things.

**[56:42](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3402s)** In the CDK repo, because it's doing persistence to S3, I'm sure it added a bucket. Yep, some new bucket encryption and yada, yada. It then went in to the agent, added the S3 checkpoint saver.

**[56:53](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3413s)** It looks like it, you know, created a checkpointer. It adds this to the graph, and it kind of passes this all the way through the system. And the S3 checkpointer here, I'm sure, has some knowledge of how to write the checkpoints to and from S3.

**[57:07](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3427s)** So like we have gone not just for defining the system, but we've now, um, produced it end to end, or we've, uh, delivered it end to end, including property tests, I believe.

**[57:16](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3436s)** Um, yeah.

**[57:20](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3440s)** Oh, I have a answer to an earlier question related to like, um, some specific AWS related features like that makes it easier to work with. The Kiro CLI comes with a use_aws tool which helps with the AWS CLI.

**[57:36](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3456s)** Yep, yep. So, uh, what Rob's pointing out is the Kiro CLI, which we just rebranded, um, this week, has a use_aws tool, which is basically a wrapper over the AWS SDK, um, to make some of those things easy.

**[57:47](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3467s)** Uh, but again, BYO use GCP tool as an MCP server if you were so inclined, if that's your, uh, tool of choice. And I believe, don't quote me on this, um, 'cause the CLI is kind of new, new to my-- new to me, I should say.

**[58:03](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3483s)** Um, but I believe you can turn off tools in the CLI as well. Let me know if that's not right, Rob.

**[58:08](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3488s)** Yeah, you can turn it off like that.

**[58:09](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3489s)** Yeah. So that's like you're actually not strict. Uh, in the desktop product today, you can't control the tools, the native tools built in, but in CLI you can.

**[58:21](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3501s)** Um, so I, I intuitively get the benefits of having a spec. Have you done any work to empirically see like how a project or a problem would work with or without a spec?

**[58:34](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3514s)** Yeah. Um, we do have benchmarks, uh, covering the data offhand. Um, I think part of that's in our blogs. So if you go to the Kiro.dev/blog, or it's on the site, we, we talk really crisply about some of the lift that things like property-based testing give to task accuracy.

**[58:51](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3531s)** Giant's team's always working on that stuff.

**[58:53](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3533s)** Uh, I remember a blog about specs when Kiro was first introduced two decades ago. Um, [audio cuts out]

**[59:00](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3540s)** .

**[59:00](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3540s)** Yep. Distinguished engineer for databases. Yep.

**[59:03](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3543s)** His, like, blog post really sums it up, and I think it has the data specifically that you are asking for, but I think it will be useful.

**[59:10](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3550s)** Yep. Yeah. Yep.

**[59:13](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3553s)** How does it work? I, I understand the feature side of it, but how does it work in a non-functional side, like latency,

**[59:21](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3561s)** dealing with, you know, a little bit more harder problems?

**[59:25](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3565s)** Well, yeah, I mean, that is ultimately the goal here, right? Is we're saying you're making a slightly larger investment up front, but we believe that the, uh, the structure we're bringing is going to help you get-- increase the accuracy of your, uh, result.

**[59:37](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3577s)** So, um, while we've got a team of people who are basically working on making spec better, my job, when I fly back to Seattle, is to make Kiro as a whole much faster.

**[59:45](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3585s)** Um, one, execution time and like, kind of like lagginess in the UI. But two, how do we get tokens through the system faster? How do we get responses to you faster so that, like, you're not sinking as much cost into Kiro to use a spec?

**[59:58](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3598s)** Yeah, yeah. Fair. I'm not talking about the Kiro tool itself.

**[1:00:01](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3601s)** Okay.

**[1:00:02](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3602s)** Code generated from the spec.

**[1:00:04](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3604s)** Oh, oh, okay. Yeah, you mean like the non-functional requirements of the generated code. So, uh, that's gonna come down to, I think, what you're specifically trying to do. So you could add, uh, one of the slides I had here was talking a little bit about how to tweak the process and tweak the artifacts for your use cases.

**[1:00:21](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3621s)** Um, again, you could very easily add something like, "I want non-functional requirements for speed and runtime and things like lock contention to be considered in the design phase." Um, yeah, that's something you could certainly add.

**[1:00:33](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3633s)** So you could generate a code in Rust or, uh, or Java?

**[1:00:37](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3637s)** Yeah, totally. Yeah.

**[1:00:39](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3639s)** And it will vary in the functional depending on what language it generated.

**[1:00:45](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3645s)** I mean, it would, it would have to. Like, yeah, there's no other way, I think, to approach it. Um, again, I'm just-- I'm familiar with Node, so I'm doing everything here in Node, but you can use this with any language.

**[1:00:53](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3653s)** I think technically we say we support Java, Python, JavaScript, um, and type-- Jesus. JavaScript, TypeScript, Java, and Rust. But in practice, there's no reason that this doesn't work with any language.

**[1:01:07](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3667s)** I mean, it's just an LLM. The g-- there's nothing language specific or framework specific in the system. And for those of you, um, so there was a conference earlier this week hosted by Tessl, which are doing sort of specs for knowledge base.

**[1:01:19](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3679s)** Um, as long as you've got the right grounding docs in there, and this is sort of the, uh, their argument is that it should not matter what you're building.

**[1:01:27](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3687s)** Like, that's all just informed by the, the context you're building for your system.

**[1:01:32](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3692s)** This is also a really good point for steering. So steering, you can get the agent to develop code in the way you want. Like, being a developer is all about making trade-offs, and the problem with Kiro out of the box is it's like so polite 'cause it's trying to be everything to everyone.

**[1:01:46](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3706s)** Um, and especially like with latency and cost and other things like that, just tell it in steering What you want it to prioritize, and then that will influence any code that gets generated.

**[1:01:56](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3716s)** Yep.

**[1:01:56](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3716s)** Even, like, how it designs based on that as well. So if there's something that's very specific to your use case or your industry or whatever, just shove it in that steering file and then it will be more engaged with-

**[1:02:05](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3725s)** Yeah, that's exactly right. So for example, I, I will have Kiro generate, um,

**[1:02:11](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3731s)** commits for me, and one of the things I care, I personally care about is that I can track commits I generate versus commits that Kiro generates, being the ones that come from the system.

**[1:02:20](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3740s)** And so my steering doc, while short, includes things like very specifically my requirement for Kiro is... Let's just use the UI.

**[1:02:32](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3752s)** Um, da, da, da. Attributed to the co-author of Kiro Agent, um, which is trivial, but also I want it to happen every time. So in this case, it just generated a commit co-authored by Kiro Agent, da, da, da.

**[1:02:45](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3765s)** So that's an example of, like, you could add whatever you want in there, not just something related to git commits. But you could do code style, you could do, um, uh, you know, code style, code coverage.

**[1:02:56](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3776s)** Uh, whenever you add a spec or you're adding a new module, make sure that you annotate it with coverage minimums that are 90%, because that's the thing I care about.

**[1:03:03](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3783s)** Um, you can kinda put anything you want up in there. The good news is it looks like what we built works. Um, Kiro's very happy with itself at least, and it looks like all tests passed.

**[1:03:14](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3794s)** But, um, yeah, so we'll... We can deploy this to the back end and see how things work.

**[1:03:21](https://www.youtube.com/watch?v=HY_JyxAZsiE&t=3801s)** We're, uh, technically just about at time, so, you know, if anybody has any other questions, I'm gonna stick around here for a while. But, uh, thank you all for joining, listening, and, uh, learning a little bit more about spec-driven dev. [upbeat music]
