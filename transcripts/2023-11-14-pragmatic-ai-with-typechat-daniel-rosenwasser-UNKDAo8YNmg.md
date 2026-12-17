---
title: "Pragmatic AI with TypeChat: Daniel Rosenwasser"
video_id: "UNKDAo8YNmg"
url: "https://www.youtube.com/watch?v=UNKDAo8YNmg"
upload_date: "2023-11-14"
date_precision: "exact"
duration: "18:34"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3169
---

# Pragmatic AI with TypeChat: Daniel Rosenwasser

[Watch on YouTube](https://www.youtube.com/watch?v=UNKDAo8YNmg) · uploaded 2023-11-14 · 18:34 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/UNKDAo8YNmg-pragmatic-ai-typechat))

## Transcript

**[00:00](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=0s)** [upbeat music] Good afternoon, my AI engineering friends.

**[00:17](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=17s)** How are we all feeling today? Great. [cheering] There we go. We got some energy even post-lunch. All right, you heard. I'm Daniel Rosenwasser. I'm the program manager on TypeScript, as well as a new little experimental library I'm here to talk about today called TypeChat.

**[00:32](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=32s)** Now, this is an AI engineering conference. Everybody here has used something like ChatGPT, right? We use it for this continuous flow of information. We've been able to prototype things with it, just get useful answers just by having this adorable little chat interface, right?

**[00:49](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=49s)** Um, but that's just one end of the spectrum. And on the other end of the spectrum, we have our traditional apps. These apps that are looking for this more precise sort of data to work with.

**[00:59](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=59s)** So the question is, how do we make all of the new AI tools, all these language models that are so powerful, accessible to every engineer out there? And so just to start things off, um, what if we had this cute, you know, this little app right here.

**[01:14](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=74s)** You have some basic user input at the very top, followed by these items, and each of these items has a venue name and description. So this just helps me figure out what I need to do on a rainy day in Seattle, because this is every day in Seattle for me.

**[01:27](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=87s)** Um, a lot of weather apps at this conference. But

**[01:31](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=91s)** the, the problem that you may find with trying to bridge together these language models and these traditional apps is that you find that you need to sort of massage the data.

**[01:42](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=102s)** You need to sort of like really, really, really pamper the models to give you what you're looking for. And even after all that's said and done, by default, these apps will give you natural language, which is great for people, but it's not great for code.

**[01:59](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=119s)** So if you just prototype this in, you know, something like a chat view, maybe you'd actually use the playground to do this. You would find yourself saying certain things to pamper, like keep it short and do this, and put everything on its different line and do whatever.

**[02:13](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=133s)** Um, you might find that you're starting to glom onto the patterns of what the language model gives you because you've seen it in a certain way, right? And you've noticed, oh, well, it gives me this format.

**[02:23](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=143s)** Each of these things is on its own line. Um, each of the lines has a leading number. They are always separating the venue name by the des-- and the description by a colon.

**[02:31](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=151s)** So I'll just do some basic parsing, split by new line, remove the trailing, the leading numbers, and then, uh, split on the colon. Um, that is a disaster [chuckles] waiting to happen because you can't rely on the language model to always do this.

**[02:46](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=166s)** And you can't know whether or not you're going to have something in the middle of that input that is going to just sort of wreck your parsing strategy, right?

**[02:54](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=174s)** Parsing natural language is extremely hard, if not a fool's errand for most people.

**[03:01](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=181s)** The thing that many people at this conference and elsewhere have discovered is you can say, "Pretty, pretty please give me some JSON." And it works pretty well, right? You know, just, here's an example of what I'm expecting.

**[03:15](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=195s)** Please respond with the answer. And voila, it comes right back. But there's two issues with this. One is just doing that on its own is not enough to guarantee that your app is actually gonna get the data it's looking for, um, because maybe there's an extra property that doesn't seem to align.

**[03:34](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=214s)** Maybe there's not enough data in the actual response, so you need to do some level of validation. Um, but not just that. You can't comprehensively describe all of the things that you want practically.

**[03:47](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=227s)** In this case, I have really, really simple schema or really, really simple like example. All the objects are uniform. They all have the same properties. End of story, right?

**[03:58](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=238s)** But what if something is optional? What if something is required but needs to be null in some cases? What if this could be a string or a number, but never something else?

**[04:07](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=247s)** I don't know. So you will not be able to get that far for more complex examples because you end up with this combinatorial explosion. So what we found is that you can use types.

**[04:20](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=260s)** Types are this great description to actually guide the model. Here, I'm just using type definitions in TypeScript. These are just plain interfaces. All I want is a thing with a list, and the list has these objects, and the objects have these two properties that are both strings on them.

**[04:36](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=276s)** And the beauty of these type definitions is that the types can guide the model, right? So you can actually use these types to tell a model, "Hey, here's some user input.

**[04:48](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=288s)** Here's a user intent. Now use this with the types that I'm g- actually gonna use in my application. Throw it through your cool AI service," whatever that is. That may be OpenAI, Cohere, uh, Anthropic.

**[05:01](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=301s)** Maybe it's a local model. Maybe it's Llama code. I don't know. But the, the point is, what we found is that if you use an, a language model that is sufficiently trained on both human prose, natural language, and code, this actually bridges the two worlds together.

**[05:18](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=318s)** But like I said, the guidance is not-- it's only half of the problem, right? You need to be able to actually validate what you're getting. And that's the key insight is that the types can also validate the results.

**[05:30](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=330s)** And so what we found is, in our experience, you know, we're using TypeScript. TypeScript's great for JSON because it's a superset of JavaScript, which is a superset of JSON, which means that you can actually construct a miniature little program that underneath the hood, the TypeScript compiler is using to do that validation.

**[05:48](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=348s)** And if that all goes well, then great. You have well-typed data from your language model. And if it doesn't go well, well, underneath the covers, what we actually end up with is an error message, right?

**[06:01](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=361s)** Because it's actually using the TypeScript compiler under the hood.

**[06:04](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=364s)** That error message can be used to perform a repair when you are reaching out to a language model to say, "No, no, no, no, no, that's not what I wanted.

**[06:13](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=373s)** Try again." And so the key insight is types are all you need. Types can actually guide and validate, and it becomes a very powerful model because... Whoops.

**[06:27](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=387s)** Well, yes, actually. [laughing] That's a key insight that we have with TypeChat. It's an n- it's a library on npm right now. It's a TypeScript library at the moment. Um, and basically we've bundled this all together and make it easy to just guide a language model, perform these, uh, queries, and actually, like, make sure that you're actually getting

**[06:46](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=406s)** well-typed, um, data from the language models. And so you can actually use much more complex examples as well. You might say, like, "I have a coffee shop, and the coffee shop has this schema, these types."

**[06:58](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=418s)** You define them like this. And basically you can use that to combine that with a user intent and input, and you get well-typed output. And I'll actually demo that right now.

**[07:12](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=432s)** Um, what I have here is my, you know, the TypeChat repository cloned, npm installed, everything's set up, and we have an examples directory. And I think if you're just curious to get started with, um, TypeChat, the examples directory gets you started.

**[07:29](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=449s)** We have a table. If you look at the README, we have a table of all of our examples. They kind of increase in, in complexity and difficulty, and the first one is, like, a sentiment thing where we say if something is positive, negative, or neutral.

**[07:42](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=462s)** Um, but that's so basic, it's like our hello world. I actually wanna go back to that coffee shop example that I showed you just now. So

**[07:51](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=471s)** we have this coffee shop schema, and this is just a bunch of types, right? You probably have something similar in your preferred language as well.

**[08:01](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=481s)** Um, and what I can do here is I'm just gonna run

**[08:06](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=486s)** our entry point, and from the command prompt, I actually have a little prompt, and I can actually just make orders here. So I can say, "One latte with foam, please."

**[08:17](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=497s)** Ta-da. Right? I- [cheering] Yeah. [clapping] So, you know, it's, it's, it's... This is the key thing is that it's actually so simple, and it actually just works very well in a surprising way.

**[08:35](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=515s)** Um, now that's... I could, I could just tell you about that and I could walk off, and that's not really good enough, I know. Um, what happens if I say one latte and a medium purple gor- purple gorilla named Bonsai?

**[08:54](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=534s)** So what actually happened here is technically when we ran this prompt, this thing succeeded. But even though we got a successful result, we were able to do this sort of recovery here.

**[09:08](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=548s)** We actually in our app are able to say, "I didn't understand the following, a medium purple gorilla named Bonsai." And that actually showed up in the JSON. And the reason that it did is because we have this thing called unknown text.

**[09:21](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=561s)** So we've started to see these patterns in that instead of doing this sort of prompt engineering, you're doing schema engineering. You're able to sort of thread through these results, uh, into your app, because if you actually, you know, remove this stuff...

**[09:35](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=575s)** And let me show you what this actually looks like. If you look at the coffee shop example, this is under 40 lines of code, right? The magic here actually comes from, we create a model, we infer it based on your environment settings, um, and then the actual magic is that we have this JSON translator.

**[09:52](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=592s)** You give us the contents of your types, you select the type that you're expecting, and then every single time you need to translate the user intent, you just run this translate function.

**[10:02](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=602s)** Now I'm getting type errors because I removed the type and it's telling me, like, this will never happen. Whoops. Not that.

**[10:08](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=608s)** So if I rerun this thing and I say, "One cappuccino."

**[10:17](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=617s)** Cappuccino? I can't spell anything today. And a purple

**[10:22](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=622s)** gorilla named Bonsai. I wanna be precise here. [laughs]

**[10:30](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=630s)** So I got a bagel with butter because I asked for Bonsai, and the thing is that the lang- what's gonna happen is that the language model really doesn't wanna dis- disappoint you.

**[10:41](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=641s)** It really wants to make sure you're getting what you want. So

**[10:45](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=645s)** this is the, this is the thing is you can actually define a schema that is rich enough to encoun- you know, anticipate failure, gives you a chance to recover, show that to the user, say, "I got this and this and this and that.

**[10:58](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=658s)** It wasn't so clear on that." And that's kind of the beauty of this approach. It's very simple, and it's really just about defining types, which you're gonna use in your application anyway.

**[11:09](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=669s)** Now, there's this other thing that we started encountering when we s- showed this off to teams internally. Um, people said, "Well, that's all cool. You're turning coffee into code."

**[11:21](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=681s)** Um, I do too. How do I actually do something more rich like commands? What if I wanna actually script my application in some way?

**[11:32](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=692s)** Well, this approach that I just showed you actually works for very simple stuff as well, right? You can, you can imagine something where you say, "Schedule an appointment for me," and that turns into a specific command for a calendar app.

**[11:44](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=704s)** In fact, in our examples, we actually have that. Um, what if you wanna string together multiple things? Hey, that's just a list of commands, right? Um,

**[11:55](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=715s)** kinda. [laughs] What's the... The problem with this is if I want these to kinda thread through to each other, this is a simple example, so it's just going input, you know, run the command, get the output, go to the input, et cetera, et cetera, et cetera, et cetera.

**[12:10](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=730s)** Um, what if you have something that expects multiple arguments? What if you wanna reuse a result? Sure seems like you need variables and other things like that here. Um, so we asked ourselves, is there a thing here where you can imagine you can just generate code and

**[12:29](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=749s)** just take the same approach where types are all you need? So what if you could just define, here's all the methods that I want you to be able to call.

**[12:36](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=756s)** Come back with some code that only calls those methods, and then generates a program like this.

**[12:43](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=763s)** The problem is that you really wanna have some sort of sandboxing and safety constraints in place, right? And so you might start saying, "I need availability. I can't just endlessly loop here.

**[12:55](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=775s)** Um, so I'm not gonna allow loops. I'm not gonna allow lambdas and whatever." And the, the problem is that even if you decide, I'm gonna pick a subset of a language like JavaScript or Python or whatever you have, um, the language models have seen so much of that code that they're gonna draw outside the lines, and then

**[13:12](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=792s)** you'll hit this failure case, and then you just won't get a result. You won't get a bad result. You just won't get a result that conforms to what you're expecting.

**[13:19](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=799s)** And then you still have to worry about sandboxing, and then there's all these questions about synchronous versus asynchronous APIs and all this other stuff too, that language models don't tend to understand because I guess most people don't either.

**[13:31](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=811s)** Um [laughing] So what we actually [laughs] have been trying is, uh, we generate a fake language. Uh, we have the language models generate a fake language still based on the types,

**[13:43](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=823s)** but it's in the form of JSON, actually. And so you have things like refs, and refs are just pri- you know, references to prior results. And [laughs] if you're familiar with like, you know, if you're a compiler, this will look, may look like SSA.

**[13:54](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=834s)** It might look like an AST, whatever. Um,

**[13:58](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=838s)** but we use that to construct a fake TypeScript program in memory as well, and use that to make sure that not just are you calling all the, only the methods that are available to you, that you can only do certain actions, but also that the inputs from prior steps, um, matches up with the types that you're defining

**[14:18](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=858s)** from your API. And so that kinda comes back to types are all you need. We have another really simple example for...

**[14:28](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=868s)** We have a math schema. This is basically a calculator in sheep's clothing. So if you go back and we run this here,

**[14:38](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=878s)** we have another prompt that's an abacus. That's the closest thing to a calculator I could get. Um, if we could say something like add one to forty-one and then divide by seven.

**[14:51](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=891s)** Now, basically what happened here is we made a language model good at math. So we've also solved a whole other set of problem, right? [clapping] Yeah. Um, more seriously, though, uh, so at each of these steps, we're actually performing, not having the language model call a method, perform an operation.

**[15:14](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=914s)** And if you actually look at the code here, um, math main.

**[15:20](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=920s)** This is all under fifty lines of code. We are able to do the same sort of translation. We have a separate thing called a program translator. And in that program translator, when you are successfully able to validate your results, you know, you say, "If this thing is not a success, just jump out, otherwise do

**[15:38](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=938s)** some stuff with it." We have this evaluate function, and this evaluate function takes a callback, and that callback is just sort of like this instruction interpreter. And so you can do this with objects, you can do this with a function, with a switch case or whatever.

**[15:52](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=952s)** Um, but the point is that this actually allows you to do some richer tasks. Um, now, there are other approaches for many of these things, and they overlap with what TypeChat does.

**[16:04](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=964s)** But the cool thing is that TypeChat is able to actually give you this level of validation for both JSON and programs. Um, and it's something that we're also experimenting with, with other languages too.

**[16:15](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=975s)** So for example, people at this conference have been saying, "Yeah, I, you know, TypeScript is very cool," and I agree with them because I work on TypeScript. Um, but how would I wor- make this work with Python?

**[16:27](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=987s)** And so we have been experimenting with this, and we've been getting fairly good results. I'm able to do something like the coffee shop with a very similar approach using types.

**[16:37](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=997s)** Um, I'm able to do something similar with the calculator app, just defining methods on a class with comments and all this other stuff that helps the model do a little bit better, and it works really well.

**[16:50](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=1010s)** Um, we can even do more complex examples too. Like we have this CSV example. Um, maybe I want to be able to... Well, I'm not gonna get into... Oh, pipenv.

**[17:04](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=1024s)** The demos, demo gods are gonna kill me here. [laughs]

**[17:10](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=1030s)** That. Brutal. Okay. I can just create a program that does this now. I have this entire API that grabs columns and is able to perform certain operations, and then do joins that do filtering and joining and all this other stuff as well because it just sort of does this selection based on Booleans.

**[17:34](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=1054s)** So read a CSV, find all the values that equal N/A, and then drop the rows. And so this becomes this sort of powerful approach, and this is just a prototype of the Python stuff that we've been working on as well.

**[17:45](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=1065s)** Um, it's not primetime, and if you wanna talk to me about it, I'm definitely game.

**[17:52](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=1072s)** So what I want from you all is to try TypeChat out. Reach out. What I'm here at this conference for is to learn about what you're all trying to build, trying to help bridge the gap as well between what we're all learning on the cutting edge and making that more accessible to everyday engineers who have been at

**[18:10](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=1090s)** this more precise end of the spectrum, bringing the power of these language models that are so rich to the traditional apps. Thank you very much. Come see me at the Microsoft booth.

**[18:19](https://www.youtube.com/watch?v=UNKDAo8YNmg&t=1099s)** I'll be hanging out for a little bit. And thank you. [clapping] [upbeat music]
