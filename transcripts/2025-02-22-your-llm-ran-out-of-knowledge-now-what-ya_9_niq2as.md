---
title: "Your LLM Ran Out of Knowledge — Now What?"
video_id: "ya_9_niq2as"
url: "https://www.youtube.com/watch?v=ya_9_niq2as"
upload_date: "2025-02-22"
date_precision: "exact"
duration: "12:51"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2352
---

# Your LLM Ran Out of Knowledge — Now What?

[Watch on YouTube](https://www.youtube.com/watch?v=ya_9_niq2as) · uploaded 2025-02-22 · 12:51 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/ya_9_niq2as-your-llm-ran-out-knowledge-now-what))

## Transcript

**[00:01](https://www.youtube.com/watch?v=ya_9_niq2as&t=1s)** So it wasn't that long ago that we were all talking about chatbots, and it felt like only yesterday that we were excited about agents. But today, all we're talking about is reasoning and how these models can now reason through complex problems.

**[00:16](https://www.youtube.com/watch?v=ya_9_niq2as&t=16s)** But how is a model going to solve a problem when we haven't been able to give it any training data or knowledge in that specific domain? [upbeat music]

**[00:43](https://www.youtube.com/watch?v=ya_9_niq2as&t=43s)** So what I want to do here is share a technique that you might want to try in one of these low-knowledge domains. So what do I mean by that?

**[00:52](https://www.youtube.com/watch?v=ya_9_niq2as&t=52s)** Well, we know that the models are great at coding and the models are great at math, and that's not surprising because we have large bodies of trainable material, well-structured information and data that we can give to the models to train them for math and coding and the law and physics because everything is structured in a consistent way

**[01:13](https://www.youtube.com/watch?v=ya_9_niq2as&t=73s)** and it's in a format where we can easily convert that into training data and give it to a model. The problem that we have is that we also have other areas where we don't have well-structured information.

**[01:24](https://www.youtube.com/watch?v=ya_9_niq2as&t=84s)** So as an example, think about, uh, corporate negotiations. We know what the start point was because there was a story in The Wall Street Journal that company A wants to acquire company B, and we know what the end point was because CNBC or the Financial Times had a headline explaining what the outcome was.

**[01:42](https://www.youtube.com/watch?v=ya_9_niq2as&t=102s)** But what we don't know is what happened in the room. What did those negotiations actually look like? We might have some rules or guidelines that, uh, come from an MBA course, but we don't know what those discussions were.

**[01:53](https://www.youtube.com/watch?v=ya_9_niq2as&t=113s)** So there are a lot of domains where that specific knowledge, that wisdom, is locked away. It's in people's minds. It's never written down. And where this is taking us or where this could take us is that we still have these areas where this knowledge gap is not being filled.

**[02:07](https://www.youtube.com/watch?v=ya_9_niq2as&t=127s)** So actually, we have, uh, sectors or professions who are becoming, um, better served by these models, who have more powerful models at their disposal. They can do more and more.

**[02:19](https://www.youtube.com/watch?v=ya_9_niq2as&t=139s)** But then we have other domains who are almost being left behind. [upbeat music] [crickets chirping]

**[02:32](https://www.youtube.com/watch?v=ya_9_niq2as&t=152s)** They don't have models that understand what they do, uh, and aren't able to apply them to the problems that they come across. So what we wanna do is actually close that gap.

**[02:41](https://www.youtube.com/watch?v=ya_9_niq2as&t=161s)** How can we close that gap where we do have this lack of knowledge? And as practitioners in the sector I'm from, risk and security management, it is the fault of the practitioners.

**[02:50](https://www.youtube.com/watch?v=ya_9_niq2as&t=170s)** We don't write things down. So this is not the fault of the people training the models, and this is nobody's particular fault. But the sheer fact is we don't write things down and therefore there won't be, there isn't and there won't be the material to train a model.

**[03:04](https://www.youtube.com/watch?v=ya_9_niq2as&t=184s)** So what do we do to overcome that? How can we overcome this knowledge gap, uh, in order to make sure that we have models that can work in all of the domains where we want to apply their expertise, skill, and ability?

**[03:16](https://www.youtube.com/watch?v=ya_9_niq2as&t=196s)** Well, one of the things we can do is we can use a technique that we already use. We already use this in the workplace. Someone who has just left college, they're a recent graduate, highly intelligent, but probably lower in wisdom.

**[03:27](https://www.youtube.com/watch?v=ya_9_niq2as&t=207s)** They haven't had the experience. Now, there are lots of things we can do, but one of the things that works really well is giving them guidelines, giving them rules of thumb, heuristics, whatever you want to call them.

**[03:37](https://www.youtube.com/watch?v=ya_9_niq2as&t=217s)** We can give them some guidelines to apply in specific domains. What that then means is they can use their intelligence, apply these rules for that domain in order to solve problems, in order to understand what's happening, and start to work through things in that specific domain while they build up their personal knowledge.

**[03:56](https://www.youtube.com/watch?v=ya_9_niq2as&t=236s)** And so the technique that I'm talking about today takes that same approach, except we do that with the LLMs, with the models. We're gonna give them a set of rules to follow for specific domains and ask them to apply those on top of the very powerful reasoning capabilities that they now have.

**[04:15](https://www.youtube.com/watch?v=ya_9_niq2as&t=255s)** And that's gonna give us the benefit of the powerful LLM, the benefit of the reasoning, but overcome these wisdom gaps and give them the subject matter expertise they need to start working in these other domains.

**[04:28](https://www.youtube.com/watch?v=ya_9_niq2as&t=268s)** All right, so let's see what this looks like in practice. So I'm gonna toggle between this front end, which is an easier way to show the, the, the inputs and outputs, and, uh, we'll go and look at the back end as well and see what's happening behind the scenes and how the logic's working.

**[04:42](https://www.youtube.com/watch?v=ya_9_niq2as&t=282s)** But this is an easier way just to show the process. So I'm gonna drop in a prompt, and right away you'll see this is quite a long prompt. It concerns an intelligence estimate.

**[04:52](https://www.youtube.com/watch?v=ya_9_niq2as&t=292s)** And so what's happening in the background now is it's trying to figure out what kind of problem do I have and what rules should I apply, and we'll see how that works in a second.

**[05:01](https://www.youtube.com/watch?v=ya_9_niq2as&t=301s)** The other thing it's gonna do, it's gonna reformat the, uh, question that I give it, and it's gonna put it into a standard format because, again, what I found, uh, is that standardization really helps these models work most effectively.

**[05:16](https://www.youtube.com/watch?v=ya_9_niq2as&t=316s)** Okay, so here's what's going on behind the scenes. Um, the heuristic match, this is basically the same as tool use. Um, I found that tool use wasn't working out, uh, as well as I would hope, um, and so I've taken a little bit more of a, a long-winded way of doing it.

**[05:31](https://www.youtube.com/watch?v=ya_9_niq2as&t=331s)** So there's a specific LLM, there's a specific prompt, um, that is going to match up, um, the user input and look for a match with one of the heuristics, and you'll see that these are listed, um, down here.

**[05:44](https://www.youtube.com/watch?v=ya_9_niq2as&t=344s)** It's analyzing for those. And so that's the first thing that it's doing. Whatever you've presented to this model It's looking for a match for the specific rules that you want it to apply.

**[05:55](https://www.youtube.com/watch?v=ya_9_niq2as&t=355s)** We want it to be consistent in the way it's presenting the information to the actual simulation. So we haven't got to the simulation yet. When we get there, though, we want to make things as consistent as possible and make sure that they're formatted so that the kind of material the, um, the s- the simulator needs is, is

**[06:13](https://www.youtube.com/watch?v=ya_9_niq2as&t=373s)** contained in the prompt. And so we've asked it to parse the scenario and return it in the structured format, and you'll see at the front end, you actually have the opportunity to go in and edit it if necessary.

**[06:23](https://www.youtube.com/watch?v=ya_9_niq2as&t=383s)** But we're just trying to make things consistent so that each time it gets a scenario, it's in the standard format. So the first two things it's doing is looking for a match, standardizing the format.

**[06:36](https://www.youtube.com/watch?v=ya_9_niq2as&t=396s)** So once we have a match, we're now gonna come over to the rule set, uh, and find the appropriate rules and behavior for that particular type of problem. So we have two, uh, different types of, uh, scenario rules in the, uh, in the demo.

**[06:51](https://www.youtube.com/watch?v=ya_9_niq2as&t=411s)** Negotiations, geopolitics. So these are the rules. Um, these are written in a, a fairly binary way. You must do, must not do. They're provable. It's provable if you have prioritized agreements that create highest combined value.

**[07:04](https://www.youtube.com/watch?v=ya_9_niq2as&t=424s)** It's provable if you've got these, um, three-plus independent paths for crit-critical resources. And that's deliberate because we want to make it nice and straightforward rather than having sort of abstract, vague rules.

**[07:14](https://www.youtube.com/watch?v=ya_9_niq2as&t=434s)** We want to give it quite clear rules. But by the time you combine these together, you've quite a sophisticated model for, uh, these are corporate negotiations or geopolitical strategy.

**[07:23](https://www.youtube.com/watch?v=ya_9_niq2as&t=443s)** So these are the rules. These are the same heuristics we might give to our, our consultant that we were imagining before. And then we have this heuristics list, which is a higher level prompt, a sort of system level prompt, how you want it to behave, and you can see at the end it, it then pulls in, uh,

**[07:40](https://www.youtube.com/watch?v=ya_9_niq2as&t=460s)** the rules either for negotiations or geopolitical strategy. And the only reason these are split out is just because it, it helps avoid the prompt becoming too unwieldy. It's a little easier to go in and edit these.

**[07:51](https://www.youtube.com/watch?v=ya_9_niq2as&t=471s)** And so you would have these rules for the rules you want to apply. You might want to adjust these in different scenarios and different situations. So you've quite a lot of flexibility around here.

**[08:01](https://www.youtube.com/watch?v=ya_9_niq2as&t=481s)** But what this gives you is this high level, uh, very comprehensive prompt set of rules and guides that really focus the model in on how you want it to behave.

**[08:11](https://www.youtube.com/watch?v=ya_9_niq2as&t=491s)** Okay, so we've now got the result. So here's my original, um, my original question, and you can see it's done two things. First, it's identified the type of problem as, uh, geopolitics, and now it's re, uh, reformatted the question into a specific format, and this is just so that we've got consistent input to the actual, uh, reasoning

**[08:32](https://www.youtube.com/watch?v=ya_9_niq2as&t=512s)** or planning model. So a lot of work's happened up front to take everything that the user has presented to it, identify what that is, package it up correctly, and then it's gonna send it off to the model for analysis.

**[08:45](https://www.youtube.com/watch?v=ya_9_niq2as&t=525s)** So as far as the model's concerned, you can send it to whichever model you're comfortable with, whichever model you think will perform best. In this case, it's actually going to Anthropic because I'm running this WorldSim and, um, this is something, you know, I owe a great deal to, uh, Nous Research and Karan because I first saw this,

**[09:03](https://www.youtube.com/watch?v=ya_9_niq2as&t=543s)** um, uh, from one of his demos. And so it's running this WorldSim version to give it this sort of realistic view of what the world looks like, because we're dealing with geopolitics, so it's particularly relevant to this particular example.

**[09:16](https://www.youtube.com/watch?v=ya_9_niq2as&t=556s)** And that's just gonna add on more realism and give it some additional, uh, constraints to think about. So the, the physical geography of the world, uh, things like the UN and the WTO need to be considered where appropriate.

**[09:28](https://www.youtube.com/watch?v=ya_9_niq2as&t=568s)** So we're just sort of very quickly giving it a, a whole set of other parameters to consider or to lean upon. And so particularly, as I said, for this example of, uh, geopolitics, this is useful.

**[09:39](https://www.youtube.com/watch?v=ya_9_niq2as&t=579s)** But at this stage, you could point it towards whichever model, um, you see fit, uh, and whichever one you're comfortable with. So when we come back and look at the results, obviously we've got these in a, in a presentable format.

**[09:51](https://www.youtube.com/watch?v=ya_9_niq2as&t=591s)** They're easy to read. We can see right away it's following the structure that we've given it, so we know that it's obeying the general rules. And as we go down and look at the output, you'll see that it's starting to reference two times leverage, greater than fifty percent control.

**[10:06](https://www.youtube.com/watch?v=ya_9_niq2as&t=606s)** And those are all rules that it was given in that large, uh, rule set for, uh, geopolitics. So we can see that it's applying those in our thinking. We know it's applied the rules that we asked it to in the considerations.

**[10:18](https://www.youtube.com/watch?v=ya_9_niq2as&t=618s)** And then when you come down to examples like scenario five, it would breach one of the rules, and therefore it's being eliminated. And so not to get into the detail of whether this is the best approach or not for US, uh, semiconductor development, um, the point is we can see now that it is not only using its

**[10:35](https://www.youtube.com/watch?v=ya_9_niq2as&t=635s)** reasoning ability, the intelligence that we know the model has, but it's also overcoming perhaps a lack of domain expertise or a lack of insight into how these decisions might be made. But it's overcoming that by applying the rules that we gave it, and we can see that the r- the rules are being applied.

**[10:53](https://www.youtube.com/watch?v=ya_9_niq2as&t=653s)** So by this point, I'm hoping that it's given you a sense of one other approach. Um, it is a, an approach I'm still working through. However, so far, the first results are very positive.

**[11:04](https://www.youtube.com/watch?v=ya_9_niq2as&t=664s)** It is able to identify the type of problem, and using, uh, a larger prompt instead of just tool use gives us a lot more granularity there. We're able to then work with a subject matter expert to give us really tight rules and heuristics to follow, and then it can apply those on top of these powerful reasoning tools

**[11:22](https://www.youtube.com/watch?v=ya_9_niq2as&t=682s)** and things like the WorldSim to start to iterate through lots and lots of different options and come up with the optimum solution or give us multiple scenarios. And again, I would always want a human in the loop.

**[11:34](https://www.youtube.com/watch?v=ya_9_niq2as&t=694s)** I would want the subject matter expert to be part of this discussion. But obviously, these machines are able to work so much more quickly that a human expert could generate dozens of scenarios to review in a fraction of the time it would take them normally.

**[11:48](https://www.youtube.com/watch?v=ya_9_niq2as&t=708s)** And that allows us to either challenge, um, problems or take on more challenging problems, to work through, uh, many more options in a, in a finite amount of time where time is of the essence, or even look for new, uh, s- approaches that we might not have thought about.

**[12:03](https://www.youtube.com/watch?v=ya_9_niq2as&t=723s)** So if you come across one of these areas, I'm hoping this technique, this approach will help you, where you're using the parsing engine, you're using the rules of thumb and, uh, applying those in that problem-solving in addition to using all of the LLMs.

**[12:19](https://www.youtube.com/watch?v=ya_9_niq2as&t=739s)** Uh, and I hope that that helps, uh, us move these models into other areas, uh, that are currently a little, uh, underexplored.
