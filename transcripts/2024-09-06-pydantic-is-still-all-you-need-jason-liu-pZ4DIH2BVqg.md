---
title: "Pydantic is STILL all you need: Jason Liu"
video_id: "pZ4DIH2BVqg"
url: "https://www.youtube.com/watch?v=pZ4DIH2BVqg"
upload_date: "2024-09-06"
date_precision: "exact"
duration: "15:21"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3152
---

# Pydantic is STILL all you need: Jason Liu

[Watch on YouTube](https://www.youtube.com/watch?v=pZ4DIH2BVqg) · uploaded 2024-09-06 · 15:21 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/pZ4DIH2BVqg-pydantic-is-still-all-you-need))

## Transcript

**[00:00](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=0s)** [upbeat music] So the context from last year's talk was Pydantic All You Need.

**[00:15](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=15s)** It was a very popular talk. You know, it kinda like kicked off my Twitter career. And, uh, today I'm coming back a year later to basically say the same thing again.

**[00:25](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=25s)** Uh, Pydantic is still all you need. And really my goal is to share with you sort of what I've learned for the past year. And, and, and the problem has always been the fact that if I had hired an intern to write an API for me, and that API returns a string that I have to json.loads

**[00:39](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=39s)** into a dictionary, and then just pray that the data was still there to begin with, I would be pretty pissed off. I would probably just fire them, replace them with Devin, and just prompt it to use FastAPI and Pydantic.

**[00:51](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=51s)** Because, you know, I'm really tired of writing code like this, right? And this is the kind of code that we wrote when we had to work with things like ChatGPT-- uh, GPT-3, uh, and stuff like that.

**[00:59](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=59s)** But there's a lot of, uh, good tools that we have in the Python ecosystem, and the ecosystem in all of these languages, whether it's Ecto and Elixir, Active Record, or anything like that, that can make our lives, uh, much, much easier.

**[01:11](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=71s)** And so the problem is that by not having schemas and structured responses, we tend to lose compatibility, composability, and reliability when we build tools and write code that interact with external systems.

**[01:23](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=83s)** But it seems that we're very happy with using LLMs for the exact same reason. And so last year we mostly talked about how Pydantic and function calling was a great alternative for how we can use structured output to do a lot of additional benefits, right?

**[01:37](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=97s)** We, we, we are able to have nested objects and nested models for modular structures, and then we can also use validators to improve the reliability of the systems that we build.

**[01:45](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=105s)** And I'll talk about some of these examples. And so it's been about a year and a half. I think the big question is, what's new in Pydantic? What's new in the library?

**[01:54](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=114s)** And the answer is basically nothing. Um- [laughing] I'm basically coming back to say that I was right, and it feels really, really good. [laughing] It's still pip install instructor, right? And since then, we've rel-released 1.0.

**[02:07](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=127s)** Uh, we've launched in five languages, Python, dot-- uh, TypeScript, Ruby, Go, Elixir. We just built out a version in Rust. And again, it's mostly because this is just the exact six hundred lines of code that you do not want to write.

**[02:20](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=140s)** And at least in the Python library, we've seen, you know, forty percent growth month over month. And, you know, we've only had about two percent of the coverage of the OpenAI download.

**[02:28](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=148s)** So there's still tons of room to grow in terms of how we can, you know, make these APIs a lot more ergonomic. And so you saw 1.0, you know, you might be going like, "Jason, like, what did we break in the API?"

**[02:39](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=159s)** Uh, I renamed a method, and now we support things like O- Ollama and LlamaCPP, and along with a bunch of other APIs. So we, we support things like Anthropic, Cohere, Gemini, Groq, everything that you need.

**[02:52](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=172s)** And as long as language models support more function calling capabilities, this API will pretty much stay standard.

**[02:58](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=178s)** And if you haven't seen the talk last year, the general API looks like this. You define a Pydantic object. You can then, you know, patch the OpenAI client or any client that you want.

**[03:08](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=188s)** And all you have to do is you gotta pass in response_model=User, right? This is basically it. This is very similar to how FastAPI works. And, you know, it took a, a little bit of, of hackiness, but now we can also leverage some of the new Python tooling to also infer the return type.

**[03:23](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=203s)** And so here, because response_model is a user, the object is inferred as a user object. You get nice red squiggly lines if you've messed up your code. The same thing happens when you wanna create an iterable.

**[03:34](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=214s)** Here you see that I have a single response model as a user, but I wanna extract two objects. And as long as you set stream=True, you're gonna get each object as they return.

**[03:43](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=223s)** And this is kind of a way of using streaming to improve the latency while having a little bit more structured output.

**[03:50](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=230s)** We also have partials, right? The difference here is that instead of just returning a partially correct or validated JSON object, we can validate the entire object. And this means that if you have things like generative UI that use a structure, you can render that while streaming without having to write this like very evil like JSON stack code

**[04:07](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=247s)** to figure out how to render this in real time.

**[04:11](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=251s)** And so, yeah, nothing's really changed. You have one noun, which is the client, and you have three verbs. You can create, create_with_iterable, and create_with_partial based on whether or not you wanna use streaming.

**[04:20](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=260s)** And everything you-- else you think about is gonna be around the response model, the validators that you have to build, and the messages array that you pass in. So if, if OpenAI supports some new weird API call, as long as it fits within messages, there's not gonna be any break in code.

**[04:35](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=275s)** And that's why I think Pydantic is still all you need.

**[04:39](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=279s)** And so the rest of this talk is basically gonna be about, you know, two, really three things. I'm gonna cover some examples of generation, in particular, uh, around RAG and extraction.

**[04:49](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=289s)** Then I'm just gonna cover what we learned this year. And, and it's really not that much, right? Uh, validation errors are very important, and usually they can fix any errors that we have.

**[04:57](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=297s)** Uh, not all language models can really support retry logic right now. I think that's something we're gonna work towards. And ultimately, whether you use vision or text or RAG or agents, they all benefit from structured outputs, right?

**[05:09](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=309s)** Because the real idea here is we're gonna be programming with data structures, which is something everyone knows how to do, rather than trying to like beg and pray to the LLM gods.

**[05:17](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=317s)** And really, again, the theme of this talk is the fact that nothing really has changed. The language did not change. All we learned to do is relearn how to program.

**[05:27](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=327s)** And so the first concept that I think many people might not have seen in Pydantic is the validators, right? Here you can define a validator on any kind of attribute and add additional logic that tells you what correct looks like.

**[05:38](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=338s)** And so you see in my prompt, I don't really ask the language model to uppercase all the names, but I can actually write Python code to verify that something is correct and throw an error message.

**[05:48](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=348s)** And if I want to, I can turn retrying on, and that error message is caught by the language model and then used to correct the outputs. And so in this example, it is the error message that is part of the prompt, but conditionally added to the language model.

**[06:00](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=360s)** And as you can see, you know, after one API call, Jason is now all caps. Pretty nice.

**[06:06](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=366s)** We can also do model-level validation. This is a very simple example, you know, you, that you might see something like Ramp where you're processing receipts. You might want to use a vision language model to extract the receipt data.

**[06:18](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=378s)** There's a total cost, and the price is a list of products, and the validator does, does something a little bit more interesting. It says, "Make sure that the price and the quantity add up to the total cost."

**[06:27](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=387s)** Right? Again, this basically doesn't really happen for ninety-nine percent of the cases, but when it does happen, you see like a red bar in Datadog, and that's really what I care about.

**[06:36](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=396s)** And if I wanna ask re-asking, I wanna make sure that, again, everything's done correctly.

**[06:41](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=401s)** So let's jump into generation, right? Why should I use structured outputs? Well, it turns out if you don't use structured outputs, the structure you get is just response has a content string, right?

**[06:51](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=411s)** You still get an object back out, but you're just hoping that you don't have to call json.loads yourself and, you know, eat, eat whatever cost, uh, you have in terms of, uh, parsing.

**[07:01](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=421s)** And so a really simple example of a RAG application is not only having a content, but having a list of follow-up questions, right? The follow-up questions can be informed by the existing context, but now you're gonna let the user feel like, hey, like there's other questions that you can answer based on the context that I've put in

**[07:15](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=435s)** the prompt. A really funny example that I've actually done in production quite a bit is just making sure that the links we return are valid. And so here I have a very simple validator.

**[07:26](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=446s)** I just have a regular expression parse all the URLs, and I use post to figure out if the URL returns a two hundred. And now I can make sure very easily that no URLs are, you know, hallucinated.

**[07:37](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=457s)** And in my instructions, I just say, "Well, if it's not real, just throw it out next time," right? "Don't try to-- Don't try too hard." The same thing happens with retrieval-augmented generation.

**[07:48](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=468s)** We all kind of know at this point that embeddings won't really solve all the problems you have in search, right? For example, if I ask the questions like, "What is the latest news from Z?"

**[07:56](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=476s)** Like, latest news isn't something that embeddings can capture, right? The source of that may, maybe that is relevant if you use BM25, but really there might be separate indices that we wanna query.

**[08:07](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=487s)** And we can use something very simple in the structured output world that makes this very reasonable, right? Here I can define a search object. I say it has a query, a start date, an end date that is optional.

**[08:18](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=498s)** Maybe there's a limit in case I wanna see the top five results. And then a source that allows the language model to choose which backend I wanna hit.

**[08:26](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=506s)** And then, you know, well, how you actually search the endpoint is kind of an implementation detail that we don't care about. And now you just define a very simple function, you know, create_search.

**[08:34](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=514s)** It takes in a string, returns the object. And even the API call itself now is an implementation detail, right? As long as I get the search query out and it's correct, I can do a lot more.

**[08:43](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=523s)** And in particular, like even the validations themselves, you know, I can figure out whether or not the date ranges are zero days, one day, and, and figure out even distributions based on the structured output.

**[08:54](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=534s)** Then if I ask a question like, "What is the difference between X and Y?" I can just turn on iterable mode. Now, if I ask this question, I'm gonna have a search question query for Y, a search query for X, and again, my RAG application can figure out that I can do two parallel search queries, collect them

**[09:09](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=549s)** together, and continue on. And so this means that you can build a fairly sophisticated RAG application in two functions and two models. First, you have the model for how you respond with the data and then how you process a search query, right?

**[09:22](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=562s)** As you can see here. And then you define two functions that return those objects.

**[09:29](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=569s)** And then this is basically your advanced RAG application, right? You make a search query, you return multiple searches, you search each one, and then you pass the context into the answer mo-- answer_question function.

**[09:39](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=579s)** Right? This is very, very straightforward code. But what this means is you get to render something very structured, and then whether or not this endpoint is used by OpenAPI, is parsed by a React model, you know, again, these are all just implementation details.

**[09:50](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=590s)** The LLM is very hidden behind the, the type system that we can now guarantee to be correct.

**[09:57](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=597s)** And the last one I think is really interesting is this data extraction. Um, you know, if you wanna do something like labeling, it's really easy to just say, "Okay, class label is a Literal of either spam or not spam."

**[10:07](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=607s)** You've built a classifier. If you want the accuracy to improve about fifteen percent, you can add chain of thought, right? And again, it's the structure that tells you how the language model works, but you still have good validation on whether or not you're gonna get, you know, spam or some, some bl-- like babble on like, you know,

**[10:21](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=621s)** here's the JSON that you care about. You can do the same thing for things like extracting like structured information out of transcripts. Like a very common example is people wanna process transcripts.

**[10:31](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=631s)** Now it's very structured, right? I have a, I have a classification in the meeting type. I've given myself a title, a list of action items, and a summary. Here, the owner is a string, but you could imagine having a validator that makes sure that the owners are the, at least one of the participants of the email based

**[10:46](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=646s)** on some Google Calendar integration. Uh, again, these are all implementation details. It's all up to you. And then lastly, you can do some really magical stuff. In this example, the type I've given is called table.

**[10:58](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=658s)** It has a caption string and a very weird data, markdown data frame type hint. And here what you can see is that I'm really just trying to extract images or tables out of an image.

**[11:08](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=668s)** But this is a bit wild. Like, don't worry if you don't understand it. But basically what we're using is we're using the new PIP, uh, PEP

**[11:16](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=676s)** basically to figure out how we can use annotations to create new type hints. And so this type hint is pretty advanced. It says that it is an instance of DataFrame, which means your IDE will now auto-complete all the DataFrame methods as you continue to program.

**[11:29](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=689s)** But the BeforeValidator says, "I know M markdown is gonna come out, but I wanna parse it to a DataFrame." The serializer says, "I know it's a DataFrame, but when I serialize it, I want it to be markdown."

**[11:39](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=699s)** And then lastly, you can a-add additional JSON schema information, which becomes the prompt that you would use to send to a language model. But the idea here is, you know, it's really just a type system that we've defined that can be used by a language model.

**[11:53](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=713s)** And then you can get pretty interesting outputs out of this, right? And because of the data frame, you can instantly call to_csv or something like that without worrying about other implementation details.

**[12:03](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=723s)** And so what we've seen is that we can now just generate things like date ranges, relationships. We can generate knowledge graphs that we've shown last year. And generally just think about DAGs and workflows and tables.

**[12:12](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=732s)** And again, all we really care about is just coming up with a creative response model, s-having a good set of validators. And as models get smarter, we're only gonna have to do less and less, right?

**[12:23](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=743s)** This is fairly bulletproof. And so for the last, like, five minutes, I really just wanna share what I've learned in the past year, right? The first thing is that often one retry for models like OpenAI and Anthropic are basically enough, and really all you care about is having good, well-written, informative error messages, which has been hard for

**[12:42](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=762s)** all time, but now you're more incentivized to build this out because this not only makes the code more readable to you, but to the language model. Then lastly, for the new models from, like, 3.5 and, you know, 4.0, they're so much faster now that we can actually eat the cost of latency for performance.

**[12:57](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=777s)** And so again, you know, as these models get far smarter and faster, you're still fairly bulletproof.

**[13:03](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=783s)** One thing I've noticed in a lot of, like, consulting that I've done is that we see, like, 4% to 5% failure modes in very complex validations, but just by fine-tuning language models on function calling, we can get them down to zero for even simple models like Mistral or GPT 5-- Sorry, GPT-3.5.

**[13:19](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=799s)** And lastly, structured output is here to stay, mostly because even in domains like vision or RAG or agents, really what I care about is defining the type system that I wanna program with on top of how I wanna use language models, right?

**[13:31](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=811s)** Prompting is an implementation detail. The response model is an implementation detail. And whether or not we use something like constrained sampling that's available in LlamaCPP or Ollama or Outlines, again, the benefits I get as a programmer is sort of on a different level of abstraction.

**[13:46](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=826s)** And then even with things like RAG and agents,

**[13:49](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=829s)** right now we think of RAG as much more like question answering systems, but in larger enterprise s-situ-situations, I see a lot of report generation as a step to make, you know, better decision-making, right?

**[14:00](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=840s)** In agents, a lot of it now becomes generating workflows and DAGs to then go send to an execution engine to do the computation ourselves rather than having some kind of ReAct loop and hope that these things terminate.

**[14:12](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=852s)** And so really there's no new abstractions, right? Everything that we've done today is just reducing language models back to very classical programming, right? What I care about is that my IDE understands the types, and we just get red squiggly lines when things are unhappy.

**[14:25](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=865s)** And what we've done is we've turned generative AI just to becoming generating data structures, right? You can now own the objects you define. You own the functions that you implement.

**[14:34](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=874s)** You own the control flow, and most importantly, you own the prompt because we just give you this messages array, and you can do anything that you want.

**[14:41](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=881s)** And what this means to me, and I think what this means to everyone else here, is that we are actually turning software 3.0 and making it backwards compatible with existing software, right?

**[14:50](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=890s)** We're allowing ourselves to demystify the language models and go back to a much more classical structure of how we program.

**[14:57](https://www.youtube.com/watch?v=pZ4DIH2BVqg&t=897s)** And that's why I still think Pydantic is basically all we need. Thank you. [audience applauding] [upbeat music]
