---
title: "Rust is the language of the AGI - Michael Yuan"
video_id: "bbq0b_FpYEY"
url: "https://www.youtube.com/watch?v=bbq0b_FpYEY"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "29:14"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 5078
---

# Rust is the language of the AGI - Michael Yuan

[Watch on YouTube](https://www.youtube.com/watch?v=bbq0b_FpYEY) · uploaded 2025-06-03 · 29:14 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/bbq0b_FpYEY-rust-is-language-agi))

## Transcript

**[00:00](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=0s)** Hello, welcome to my talk. So the topic of my talk is Rust is the Language of AGI, artificial general intelligence. I explain why. It's about Rust tools for AI coders and their human assistants.

**[00:13](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=13s)** You read it right. The AI first, human second. That's, you know, um, I say I believe it's a lot of how things are evolving. So my name is Michael Yuan, and, uh, um, you can...

**[00:24](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=24s)** So this link and this QR code goes my, goes to my GitHub page, where you can find my email and contact information, X account, and you know, things like that.

**[00:32](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=32s)** And you can also see some of the open source projects that I'm involved in, including this project that I want to talk to you about called RustCoder. Anyway, this is a AI conference, so I think may, it may be prudent to get started with, uh, a little bit background about what is Rust.

**[00:50](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=50s)** And Rust, as you know, is a programming language. It's hard to believe it's just celebrated its ten years anniversary, so it's took a long time to grow a programming language.

**[00:59](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=59s)** And one of its distinctions is that people love it. You know, that's, uh, um... So

**[01:07](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=67s)** since the Stack Overflow has its developer survey, so Rust is the most beloved programming language every single year in the past ten years. It's, it just celebrated its ten year anniversary, right?

**[01:18](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=78s)** So s- pretty much since it was born, it was very beloved by the programming community. Uh, so this is this year's data.

**[01:27](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=87s)** But you can also see some of the, I would say, troubles or the signs, you know, that's, uh... So you can see, let's let-- from the top, it's Python, JavaScript, SQL, HTML, TypeScript, Rust, and Go, right?

**[01:42](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=102s)** And you can see the red, uh, the red bar is how people admire the language. People really admire and really love Rust. It has eighty-two percent. It's much higher than anyone else, than anything else that's in this list, right?

**[01:56](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=116s)** You know, that's, uh... But what about the blue? The blue is actually desired, how much people want to actually use it, right? You know, so f- in that measurement, Python is really high and Rust is not really that high.

**[02:12](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=132s)** But surprisingly it's higher than, than Go, right? You know, so, you know, that's brings to the issue. Rust is a language that people really love for many reasons, which I'm gonna get into why.

**[02:23](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=143s)** But also people find it's diff, somewhat difficult or somewhat they are re- hesitant to use it themselves. Why? Because for humans, Rust has a very steep learning curve. Okay?

**[02:37](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=157s)** So you know, so there's, uh, um, you can, you can just search for Rust learning curve on the internet. You can see a lot of examples. And people find it's difficult to learn because it has a very powerful compiler that forces you to do the right thing.

**[02:52](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=172s)** You can do a lot of things that are not only wrong, you know, that's not only not optimal, but also very bug-prone in languages like C++ or in languages like Python or JavaScript that are not even a compiler, right?

**[03:05](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=185s)** You know, so it's just a, um... So you can anything goes, right? No strong type system and all that. So Rust forces you to write from, write the correct and optimized code from the get go.

**[03:18](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=198s)** And, uh, that is, a- apparently very difficult for beginners. And I have to say I went through the same learning curve when I started to learn Rust. The, the good news, of course, is once you mastered that, it's, uh, it become a lot easier to write correct code in Rust than any other language.

**[03:33](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=213s)** But the initial, um, learning curve is hard to get over. So that's one of the big issues with Rust, right?

**[03:41](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=221s)** However, that's the human-centric world. The human-centric world will want a language that easy to write. Maybe it has bugs, but then we can get the result quicker, right? You know, maybe it's hard to maintain, but you know, that's, uh, let's have something working first.

**[03:57](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=237s)** So that's why Python and JavaScript are so popular. Rust is not that language. So what is Rust good for? So I, I, I think there's a very enlightening talk, um, you know, by, i- in the Latent Space podcast by Bret, um, Bret Taylor, you know, who's, uh, you know, um, the chairman of OpenAI and, you know, very

**[04:15](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=255s)** famous guy. And, uh, so he basically said a human would prefer Python over Rust, um, because y- you know, it's easier. But Rust is better suited for machines, not only because it's more efficient, but because it's all more structurally oriented for the strong compiler checking, the strong type system and all that.

**[04:38](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=278s)** It's just more rigorous. And, uh, because the compiler provide a very tight feedback loop. You know, one of the experiences that a lot of Rust developer have is that there's little debugging once the project compiles.

**[04:55](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=295s)** You know, once your Rust project compiles, there's a high likelihood it's gonna run correctly. You know, [laughs] and it's, uh, uh, it, it would run as you intended. You know, that's, uh, um...

**[05:05](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=305s)** So the same can't be said by man- many other languages, especially languages without compilers. But though because of this, because this property, the, the compiler of the Rust language provide a very good feedback loop for the AI.

**[05:19](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=319s)** So it forces AI to gen-- It creates what we call a very good reward function, right? You know, so if you think about reinforcement learning, which is where popularized by, say, I mean, the large language model space.

**[05:31](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=331s)** It's popularized by DeepSeek, you know, in a, in a general space. Popularized by, say, AlphaGo, AlphaZero, right?

**[05:37](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=337s)** You provide, uh, you, um... For any ans- for any question or any request, you have a correct answer in the world of Rust is what the compiler accepts, right?

**[05:47](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=347s)** It provide a very strong feedback to the, uh, to the large language model, so it can get really good at those things. So that's why we say, uh, a programming like, a programming language like Rust, maybe it's difficult for humans, but it's a per- really a perfect fit for AI code generators.

**[06:04](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=364s)** So if we, if we see a future where most of the code is written by AI, I would think That's, you know, to have AI write human incomprehensible Python or JavaScript is not the way to go because those languages-- the benefit of those languages are human comprehensible, right?

**[06:20](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=380s)** You know. If you are going to write code that is hard for humans but easy for AI, but you can eas-- you can fairly easily verify its correctness, then Rust would be the way to go, right?

**[06:30](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=390s)** You know. So that's a background, you know. That's why we think, you know, in the, in the world of AI, in the world of generated code, Rust, a language like Rust is so important because it's friendlier to the AI and also reasonably friendly to the humans.

**[06:43](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=403s)** So what do we want to do? So that's why we, uh, started a project called Rust Coder with a very specific goal of, um, making, uh, Rust more... Teaching Rust to AI and making AI generator b- generate better Rust code, right?

**[07:02](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=422s)** So this project, by the way, it's sponsored by two, uh, internship grants from the Linux Foundation. You can think of this as, uh, you know, Google Summer of Code, that type of thing, but sp- paid for and sponsored by Linux Foundation.

**[07:13](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=433s)** And they do use copyrighted materials from the, uh, educational materials from the Rust Foundation as well. So, um, the goal of this Rust Coder project really is for humans, make it easier, makes the AI assistant of learning Rust, make it easier to learn Rust, to write code with Rust, and to

**[07:33](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=453s)** make Rust easier to work with in IDEs, for instance. But perhaps more importantly, as we'll see in a minute, for machines, make it possible to generate Rust code on the fly.

**[07:42](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=462s)** For instance, uh, one thing that people do believe is that the path to AGI may come from code generators, right? You know. So if the large language model planned for something and it want to execute on it, it could call API, or it could generate code to perform this task for it, right?

**[07:58](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=478s)** You know. So this-- So we-- Our goal is to make it easier for machine to generate correct Rust code. And to make it... Yeah, so, you know, you give it a specific task, it can generate code on the fly and make sure that the code, by working with the compiler, to make sure that the code is correct,

**[08:15](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=495s)** you know, at least can correctly execute. Right? So that's the goal of the Rust Coder project. So first, I'll show a, a demo that is help humans learn Rust.

**[08:28](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=508s)** And, uh, there's a link here that's, um, goes into the process. So the process really is that we take Rust education materials and we, um, ask our, um, um, software interns to generate, um, several hundreds of tasks that, um, you know, common Rust developer would do, and, uh, build that into a knowledge base by creating embeddings, put

**[08:49](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=529s)** that into vector database and all that. And to build a system where you can ask a, a programming question or asking a programming task to the AI agent, and the AI agent would be able to give you, um, you know, a Rust answer, right?

**[09:04](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=544s)** You know. So let's see a demo. In this test, the student needs to write a Rust program to convert numbers to different bases. This is a complex problem. Let's see if a Qwen Coder model running on Gaia network can pass this test.

**[09:24](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=564s)** We are accessing this Gaia node from the Cursor IDE.

**[09:29](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=569s)** In Cursor's AI assistant panel, we'll first give it the question.

**[09:34](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=574s)** Since this is a complex question, we'll also give it some examples like this input, get this output.

**[09:42](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=582s)** Finally, we'll, we'll tell it to implement it in Rust so that it wouldn't do it in Python or JavaScript.

**[09:50](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=590s)** Now we send the question and everything to the Gaia node that runs the Qwen Coder model. It immediately start to give the answers as well as the code that implements its answer.

**[10:19](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=619s)** After that, it even give the explanation of the code.

**[10:24](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=624s)** It tell you how the, how it structures the, the data and, uh, the purpose of different functions in the code.

**[10:37](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=637s)** Now I'll just copy the entire code and put that into the main IDE.

**[10:50](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=650s)** After that, I can go ahead and run cargo run, which would compile and run the application, and it gives the right result.

**[11:02](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=662s)** So now have, you have seen the demo. Here is, uh, um, this project is actually used by over a thousand developers that in a, in a, um, in a university-ba- based Rust camp.

**[11:14](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=674s)** And one of the questions that you have just saw are the exam questions. And, uh, so all, essentially all the exam questions are like that, and the Rust Coder would be able to do it in one shot.

**[11:24](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=684s)** And will be, would be able to explain its answers to the, um, to the learner and, uh, help them explore more. Right. So this is the first demo.

**[11:36](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=696s)** Now let's look at the second demo because that's more vibe coding. You know, that's, uh, you have an instruction, generate some Rust code that is, you know, it's has similar examples in the database, in the vector database.

**[11:50](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=710s)** Now we want to do something that is more advanced, that is to help humans code in Rust in IDE, right? So for that, we made a MCP server in the, in the Rust Coder.

**[12:02](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=722s)** So in the same, same approach, we can integrate MCP server into Cursor IDE, right? So we provide several MCP tools that allow Cursor to generate a new project and compile and fix a pr- uh, existing project.

**[12:18](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=738s)** So here's the demo So here y-you can see I have Cursor opened up and, uh, in the Cursor MCP servers, I have added a local Rust coder MCP server.

**[12:31](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=751s)** And, uh, you can go to our documentation to find out how to do that. And you can see once connected, it's available at localhost port three thousand. So it's, uh, it's running entirely on my local machine.

**[12:42](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=762s)** And you can see it creates two tools. One, one tool is called Generate. So

**[12:49](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=769s)** the, the Generate MCP tool, um, allows you to give it a description and, and then a requirement both in string format. And, uh, it would generate the whole, um,

**[13:01](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=781s)** um, a, a whole Rust project for you. Um, because it has a vector database that has many common, you know, um, algorithms and Rust use cases and, you know, things like that.

**[13:13](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=793s)** So it can find a template and then, um, based on your description, modify the template and generate for you. But I want to show you today really is that...

**[13:21](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=801s)** Um, so let me refresh this. So let's get back. So what I, what I really want to show you here today is the Compile and Fix. So Compile and Fix is a MCP tool that allows you to take, um, files, um, Rust project files, um, in the context, and then ask the large language model to send that--

**[13:43](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=823s)** to send those files to the MCP server so that the MCP server compiles it using its own Rust compiler to compile it. Uh, if it encounter any error, it's gonna use the error to use its own large language model, coding large language model, to figure out what the error is and, uh, then attempt to fix the source

**[14:01](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=841s)** code. And after the fi-- after it try to fix it, it's gonna run the compiler again. It's gonna repeat until it gets, uh, um, gets the right results. So this tool, I believe, is pretty useful, you know, when used with, um, IDEs because it allows, uh, because it allows you to just give your Rust project to the,

**[14:23](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=863s)** to the MCP and have it automatically fix the bugs, right? So here, uh, what are we gonna do is that I'm gonna, um, go to... Because I have a Rust project open.

**[14:33](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=873s)** And you can see it's a very simple project. It's, uh, just to print "Hello, world!" And, uh, it's obviously wrong because there's no closing there, right? You know, so the syntax is wrong.

**[14:45](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=885s)** So what I'm gonna do is that I can in a, in agent chat, I'm gonna tell it to compile the Rust project file in the context. So two files in the context, the Cargo.toml and src/main.rs, and fix all the compiler bugs.

**[15:01](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=901s)** Go. So Cursor sees my re-request and sees the files in the context, and it knows the best way to do that is to call the MCP tool that I've just-- that's connected, called Compile and Fix.

**[15:14](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=914s)** So I'm gonna say run the tool. Oh, so it's really fast. So it c-comes back and says the syntax error is this. So just, uh, you know, adding those so you can-- we can just accept this and then now fixed.

**[15:30](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=930s)** It can-- the, the code can compile now. But before we go, let's go into the tool and see what's being--

**[15:39](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=939s)** what's a request and response. So the request really is... So it sends two files here. One is file name Cargo.toml and the content of this file being underneath it.

**[15:50](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=950s)** And then s-start a new section called file src/main.rs. And then the file that's in here, that's the broken main.rs that wouldn't pass the compiler. So we send that to the tool, and the re-response from the tool is still the entire-- the, the source code of the entire package.

**[16:11](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=971s)** So it has a file name toml dot-- Cargo.toml, and then the

**[16:16](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=976s)** src/main.rs. But you can see it fixed this already. So this-- by having this results coming back from the MCP tool, the built-in, uh, large language model inside the Cursor would be able to figure out what's the difference and then tell you.

**[16:32](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=992s)** And then it also intelligent enough to know that this is a hint. So it can just fix this and then it ask-- it goes back to the editor and ask to fix it.

**[16:43](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1003s)** Now I know you must be asking, you know, that's... For a simple example like that, the built-in Rust compiler and built-in large language model like Claude, uh, inside Cursor can probably figure it out as well.

**[16:54](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1014s)** A-after all, it's just missing a, you know, uh, missing something obvious, right? Um, but what I would like to note is that, uh, for tools like, um, the Rust coder, the MCP server, it's a fully integrated solution with its own knowledge base of all the, all the Rust compiler error messages and how to fix those error messages.

**[17:15](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1035s)** And as you use it, the knowledge base also grows, right? Because sometimes it can't fix it, but Cursor would give a different, uh, answer, or you would give a different answer.

**[17:24](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1044s)** So it would know-- it would learn as it goes how to fix this type of issues. And, uh, it's integrated with its own prompt, its knowledge base, and its own large language, uh, large language model.

**[17:36](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1056s)** Uh, in this particular case, we use, uh, the Gaia network and LlamaEdge to run a, um, a Qwen Coder model, right? You know, so it's have all these things packaged together.

**[17:46](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1066s)** So it's a whole package that's gets more intelligent about Rust development over time. So I believe it's gonna be a lot better than, say, using, um, the generic coding large language models that's available in Cursor, which is really designed for Python and JavaScript and such, but knows a little bit of Rust.

**[18:06](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1086s)** So it can solve easy Rust problems, but probably not the big ones.

**[18:10](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1090s)** All right. So now you have seen the demo. So l-let's recap how it works, right? So there's, uh, MCP tools that, um, two MCP tools. One generate a project and then compile and fix any errors, as you can see.

**[18:23](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1103s)** And, uh, so under the hood, it's an integrated stack. Of several tools that work together that has been fine-tuned and to-- and programmed that they call each other and knows each other's behavior so that they all work together to complete those tasks.

**[18:40](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1120s)** So we have coding large language models that you can use commercial. You can configure to use commercial ones or use open source ones. Um, in this partic-- um, you know, so in this particular case, we are using open source model.

**[18:50](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1130s)** That's Qwen Coder. It optimized for the prompt tailored to the model. So each model takes a different prompt. So for instance, the Gemma 3 model would not have a system prompt, so you have to put the system prompt in the, in the user message, right?

**[19:04](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1144s)** For others, you can put the code in context into the system prompt. So there's different variations in what type of language that the model responds to, right? And then most importantly, a self-improving knowledge base of Rust compiler error messages.

**[19:18](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1158s)** So Rust compiler has a lot of error messages, and we gave examples. If this error message is typically triggered, if the code looks like this, and this is how to fix it.

**[19:27](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1167s)** So but we can't cover all of them. So one of the goal of this, uh, long-term goal of this project is for people to contribute this knowledge back into the knowledge base so that it can be more intelligent.

**[19:40](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1180s)** It can search more relevant examples and allow it to fix even, uh, error more complex, you know, error messages, right? So the tech stack behind that are all open source.

**[19:51](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1191s)** So we have a LlamaEdge project, which is, um, uh, based on Linux Foundation project that runs large language model and AI models everywhere. So, you know, so, uh, you may think this is, oh, maybe this is a llama.cpp or Ollama, but no.

**[20:04](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1204s)** It's, uh, it actually, it's more like Python. It runs a large variety of different models, just not, not just, uh, large language models, but things also like YOLO, Whisper, TTS, Stable Diffusion, and all that stuff.

**[20:18](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1218s)** Runs all those models and runs across many different GPUs and NPUs. But other than... Uh, unlike Python, it is much, much smaller. So it's only measured in tens of megabytes, the runtime itself.

**[20:30](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1230s)** Tens of megabytes instead of gigabytes for PyTorch, right? And, uh, um, then on top of that, we have integrated a knowledge base, as we have mentioned. It's m- it's a core part of the system, so it has, um, full-text search using Elasticsearch.

**[20:45](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1245s)** It has u- and also full text search use TiDB, and also, um, uh, vector search use Qdrant. And it has also, um, various, um, vector embedding models that you can choose from.

**[20:56](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1256s)** So that's all packaged into, uh, a product that build on LlamaEdge. It's called Gaia Network, which you can... I would also encourage you to check it out. And then we turn that into MCP server using the m- open MCP proxy, and this is its own open source project.

**[21:10](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1270s)** And, uh, please go check it out if you have time.

**[21:16](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1276s)** So now we have seen, you know, h- um, how do we use the Gaia and the R- Rust Coder project to help humans, right? To help them getting started with Rust programming, write code Rust program, and, uh, debug your Rust program.

**[21:32](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1292s)** But I think even more poten-- even larger potential that's, um, you know, that's would happen in the near future is MCP is not really for humans, although we are using it for humans at this moment.

**[21:44](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1304s)** It's really for machines. So we take a little step back through the memory lane. You know, who are the real user of computers, right? You know. So that's in the early days or maybe fifteen years ago, it was mostly humans.

**[22:00](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1320s)** That's why we have the web UI, we have desktop, we have mobile UI and all that. It's all geared towards humans. The human with their eyes, with their fingers.

**[22:08](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1328s)** You know, we can... The multi-touch is, you know, it's, it's the UI is designed for human fingers, right? You know, so the humans are the human computer interface. And then the API era comes.

**[22:19](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1339s)** You know, the API first approach, meaning develop your applications as API first, not as, uh, u- human inter-interface first. Meaning at that time, the consumer would be a computer.

**[22:30](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1350s)** You know, some other computer or some other workflow engine would consume your services, you know, as a API. There's, um, many big, uh, many very successful companies grow out of that era.

**[22:40](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1360s)** So for instance, Stripe, right? It's a payment solution. It's pretty much only API, you know. That's, uh, um, you know, it's integrated into another application that actually has a UI, right?

**[22:51](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1371s)** And, uh, uh, Twilio is another one, right? You know, sending, uh, you accessing the, the, the telecom infrastructure. The, the list go on. There are many, many applications like that.

**[23:00](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1380s)** But since, um, large language model come out, I think tool use become one of the ways that, um, your software and your application can be consumed by its user.

**[23:11](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1391s)** Now, the user is no longer a computer that is, uh, deterministic but fairly dumb. It can only follow certain rules. It'd be the large language model that behave like humans, but it's really computers.

**[23:22](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1402s)** So, you know, that's where we have the MCPs, the tool calls, right? You know, so we provide, we provide our services. In this, in this particular case, we provide the Rust compiler service.

**[23:34](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1414s)** We also provide the large language model-based bug fixing service as a tool for other language, large la- large language model to use. So you can envision a future where we build a system that is not an IDE, but say, to control a drone, you know.

**[23:50](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1430s)** That's, uh... So the Rust code generated is to, um, is to direct where the drone gonna fly and how would they behave in certain circumstances. It would just generate that code using the SDK that is specified, that is, um, the Rust crate that's included in the knowledge base of the MCP server.

**[24:10](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1450s)** And, uh, then, you know, automatically compile and debug until it works, and it's get uploaded to the drone. And then the drone fly out and do whatever, do whatever the AI wants it to do, right?

**[24:23](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1463s)** Entirely without human intervention, you know, but with reasonable guarantees of the correctness of the code that have been generated, right? So that's- Our long term vision for the Rust Coder project.

**[24:35](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1475s)** I know it's a big, big vision, but, you know, that's, uh, um, you know, that's what-- where we want to go in, in the world of AGI, right? So

**[24:45](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1485s)** at the last section of this talk, so I would just, uh,

**[24:50](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1490s)** give you a little bit, um, you know, um, because we talked about how to use the Rust Coder, what is it used for, and how do you use it?

**[24:56](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1496s)** But we haven't really talked about what's inside it, you know, how do you get started and, you know, things like that. So the Rust Coder is part of the program we call Low-Code Rust.

**[25:06](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1506s)** And here's the URL and the, the, um, the QR code. Um, please do go visit it. So it's a set Rust tools for computers, right? You know, so Rust Coder is one of those.

**[25:17](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1517s)** And, uh, so it provide, like I said, provide APIs and MCP services. So the API allow it to work with workflow engines or deterministic software programs. And MCP allows it to work with large language models, which I believe in the, in the world of, um, you know, autonomous agents, both would play a very important role.

**[25:36](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1536s)** So it provide services in both interfaces, right? So to install and run it is really easy. So it has a GitHub repository. You can just clone it, and then it has a, um, you know, Docker Compose script.

**[25:49](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1549s)** So anywhere where you have Docker Desktop installed, you can just run docker compose up, and, uh, it would spin up all the containers, right, and connect to the appropriate large language model, uh, coding large language model that you specify.

**[26:02](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1562s)** It has, uh, a vector database embedded in it. So once you install and run, you'll be able to access the APIs for workflow managers. Here are examples of two APIs that we talked about.

**[26:15](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1575s)** So we talked about the, um, how to use it as MCP, right? But here you can see you can just use it as web service APIs as well. So you can generate and by passing it a JSON object that has the description and the requirements, it can generate the files in that Rust project that meets your description,

**[26:37](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1597s)** right? You know, so it's, um, um... And then follow-up tools would be able to separate out those files and save them and, you know, things like that, which we have seen that in, in, uh, in IDE, that's the Cursor can already do that.

**[26:50](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1610s)** When it sees things like that, it knows which file it's operating and then it would be able to write into that file. So you can build your own tools to do that as well.

**[26:56](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1616s)** You know, if you have autonomous agents works that you have to do, right? And then the second is compile and fix errors. So it's the same as we have just seen in our, uh, in our Cursor demo, which is, you know, send, um, you know, flat-- combine all the files in your project into one single flat text

**[27:13](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1633s)** file and separate it by certain markers, and then send that to the API. And the API would run the Rust compiler, would run the large language model to fix any errors and then return the, um, the whole project in the same format back to you.

**[27:28](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1648s)** So you can, from that point on, you can continue to process it, right? And, you know, that's, uh, obviously with API, uh, we also have MCP service, which is the same as, you know, so it's just using a command.

**[27:41](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1661s)** So the documentation here just shows how to use a command line MCP client instead of Cursor to, um... But if you, um, in any, you know, I would say modern agent framework today, um, you would have MCP integration.

**[27:56](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1676s)** So, so you will have to figure out how to integrate MCP servers into your framework. But, um, once you do that, it's just a very standard tool calls that you can ask your large language model to figure out when to generate code in Rust and when to fix, compile and fix code in Rust, right?

**[28:13](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1693s)** So those are, yeah, that's pretty much, um, what I want to cover in this talk. Um, uh, what I want to emphasize is this is pretty much a work in progress.

**[28:23](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1703s)** And, uh, um, so our, um, second, um, you know, Linux Foundation internship is still ongoing and the progress is being tracked by, um, on GitHub in this issue. So if you are interested, um, you know, um, come check it out.

**[28:38](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1718s)** Um, come check out the works that we have done and, uh, and we'd love your contribution. You know, I think, um, because I, uh, I truly believe that, um, you know, for, um, you know, the, the road to AGI is AI coders and, uh, Rust is the best language for AI coders to use.

**[28:54](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1734s)** It's far better for AI than, say, Python or JavaScript, okay? So, you know, so we want to build, um, a larger knowledge base and make this smarter and, uh, um, make more-- create more functionalities for other agents to use.

**[29:08](https://www.youtube.com/watch?v=bbq0b_FpYEY&t=1748s)** So, um, thank you very much and, uh, um, I hope I will see you on GitHub.
