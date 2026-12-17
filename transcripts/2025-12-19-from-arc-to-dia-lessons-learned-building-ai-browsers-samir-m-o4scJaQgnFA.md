---
title: "From Arc to Dia: Lessons learned building AI Browsers – Samir Mody, The Browser Company of New York"
video_id: "o4scJaQgnFA"
url: "https://www.youtube.com/watch?v=o4scJaQgnFA"
upload_date: "2025-12-19"
date_precision: "exact"
duration: "17:48"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2986
---

# From Arc to Dia: Lessons learned building AI Browsers – Samir Mody, The Browser Company of New York

[Watch on YouTube](https://www.youtube.com/watch?v=o4scJaQgnFA) · uploaded 2025-12-19 · 17:48 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/o4scJaQgnFA-from-arc-dia-lessons-learned-in-building))

## Transcript

**[00:00](https://www.youtube.com/watch?v=o4scJaQgnFA&t=0s)** [on-hold music] My name is Samir, and I'm the head of AI engineering at

**[00:25](https://www.youtube.com/watch?v=o4scJaQgnFA&t=25s)** The Browser Company of New York. And today, I'm gonna talk a little bit about how we transitioned from building Arc to Dia, and the lessons we learned in building an AI browser.

**[00:37](https://www.youtube.com/watch?v=o4scJaQgnFA&t=37s)** But first, a little about The Browser Company. So, we started with a mission to rethink how people use the internet. At its core, we believe that the browser is one of the most important pieces of software in your life, and it wasn't getting the attention it deserved.

**[00:55](https://www.youtube.com/watch?v=o4scJaQgnFA&t=55s)** Simply put, the way we've used a browser has changed over the last couple decades, but the browser itself hadn't. And think about this, we, we started this company in 2019, um, and so this is a screencap of Josh, our CEO, sharing a little bit about our idea on the internet a few years ago, which we endearingly called

**[01:15](https://www.youtube.com/watch?v=o4scJaQgnFA&t=75s)** the internet computer. So, our mission has been to build a browser that reflects how people use the internet today, and how we think the browser should be used tomorrow.

**[01:28](https://www.youtube.com/watch?v=o4scJaQgnFA&t=88s)** So, through years of discovery, trial and error, and some ups and some downs, we shipped our first browser, Arc, in 2022.

**[01:40](https://www.youtube.com/watch?v=o4scJaQgnFA&t=100s)** It was a browser we felt was an improvement over the browsers at that time. It made the internet more personal, more organized, and to us, a little more delightful, with a little more craft.

**[01:52](https://www.youtube.com/watch?v=o4scJaQgnFA&t=112s)** And it was a browser that was loved by many. It still is, by millions, many of whom are probably in this audience today. I've gotten a lot of questions about Arc today.

**[02:01](https://www.youtube.com/watch?v=o4scJaQgnFA&t=121s)** Um, and, uh, it's great. But, um, if we took a step back, we felt that Arc was still just an incremental improvement over the browsers of that time, and it didn't really hit the vision that we set out to create.

**[02:17](https://www.youtube.com/watch?v=o4scJaQgnFA&t=137s)** And so, uh, we kept building. And then in 2022, we got access to LLMs, like the GPT models. And so we started, like we always do, with prototyping. We started trying new ideas, um, and sh- eventually shipped a few of them in Arc.

**[02:35](https://www.youtube.com/watch?v=o4scJaQgnFA&t=155s)** But what started as a, you know, a basic exploration turned into a fully formed thesis. In the beginning of 2024, uh, our company put out what we called Act Two, a video on YouTube, where we shared that thesis, that we believe that AI is gonna transform how people use the internet, and in turn, fundamentally change the browser

**[02:56](https://www.youtube.com/watch?v=o4scJaQgnFA&t=176s)** itself. And so with that, we started building again, but this time, we built a new browser with AI, speed, and security in mind and from the ground up. And later...

**[03:08](https://www.youtube.com/watch?v=o4scJaQgnFA&t=188s)** or I'm sorry, earlier this year, we shipped Dia, our AI-native browser.

**[03:14](https://www.youtube.com/watch?v=o4scJaQgnFA&t=194s)** It allows you to have an assistant alongside you in all the work you do in the browser. It gets to know you, personalizes, helps you get work done with your tabs, and effectively get more work done through the apps you use.

**[03:28](https://www.youtube.com/watch?v=o4scJaQgnFA&t=208s)** And while it hasn't achieved our vision yet, we fully believe it's well on the way to.

**[03:37](https://www.youtube.com/watch?v=o4scJaQgnFA&t=217s)** So, it is not easy to build a product, you all know that, let alone two, the latter of which an AI-native one. We've had a lot of years of iteration, trial and error, and through that, we've learned a lot.

**[03:51](https://www.youtube.com/watch?v=o4scJaQgnFA&t=231s)** And I'm gonna just talk about a few of those things, uh, here today. The first I wanna talk about is optimizing your tools and process for faster iteration. From the beginning, Browser Company has believed that we're not gonna win unless we build the tools, the process, the platform, and the mindset to iterate, build, ship, and learn faster

**[04:13](https://www.youtube.com/watch?v=o4scJaQgnFA&t=253s)** than everyone else. And that, of course, holds true today, but the form it takes with AI and, and an AI-native product has changed.

**[04:22](https://www.youtube.com/watch?v=o4scJaQgnFA&t=262s)** So even as a small company, where are we investing in tooling these days? First is prototyping for AI product features. Second is building and running evals. Third is collecting data for training and for evals.

**[04:36](https://www.youtube.com/watch?v=o4scJaQgnFA&t=276s)** And, uh, last but definitely not least, automation for hill climbing.

**[04:42](https://www.youtube.com/watch?v=o4scJaQgnFA&t=282s)** So, let's start with tools. Initially, uh, as we always do, we built some tools. The first was a very rudimentary, uh, prompt editor, and it was only in dev builds.

**[04:52](https://www.youtube.com/watch?v=o4scJaQgnFA&t=292s)** What did, what did this mean for us? Well, it meant a few things. One, limited access, as only engineers were able to access this. Two, slow iteration speeds. And three, none of your personal context.

**[05:04](https://www.youtube.com/watch?v=o4scJaQgnFA&t=304s)** And as you all know with an AI product, the context is what matters. It-- what gives you the feel of whether a product is good or not. So we evolved, and since then, we built all of our tools into our product, the product that we as a company internally use every day.

**[05:19](https://www.youtube.com/watch?v=o4scJaQgnFA&t=319s)** And that includes the prompts, the tools, the context, the models, every parameter, um, which has not only allowed us to 10X our speed of ideating, iterating, and refining our products, but it has also widened the number of people who can access and iterate on our products themselves.

**[05:35](https://www.youtube.com/watch?v=o4scJaQgnFA&t=335s)** From our CEO to our newest hire can ideate and create a new product in Dia, and also refine an existing one, all with their full context.

**[05:44](https://www.youtube.com/watch?v=o4scJaQgnFA&t=344s)** And this, it holds true with all of our major product verticals. We have tools for optimizing our memory knowledge graph, which all of us use, and we have tools for creating, iterating on our computer use mechanism.

**[05:56](https://www.youtube.com/watch?v=o4scJaQgnFA&t=356s)** We actually tried tens of different types of computer use strategies before landing on one, before even building it into the product itself.

**[06:05](https://www.youtube.com/watch?v=o4scJaQgnFA&t=365s)** And I'll say, and I'll end this part with, uh, it actually is a lot of fun. [laughs] People don't talk about that a lot, but, uh, actually building these tools into our product has ena- enabled so much creativity.

**[06:16](https://www.youtube.com/watch?v=o4scJaQgnFA&t=376s)** It has enabled our PMs, our designers, uh, customer service, and strategy and ops to try out new ideas that are tailored to their use cases. And that ultimately is what we're trying to do.

**[06:28](https://www.youtube.com/watch?v=o4scJaQgnFA&t=388s)** So the next thing I wanna talk about is how we evolve and optimize our prompts through a mechanism called GEPA. This, for us, is very nascent, but an important learning nevertheless.

**[06:40](https://www.youtube.com/watch?v=o4scJaQgnFA&t=400s)** How we hill climb and refine our AI products is just as important as ideating them in the first place. So we're investing in mechanisms to help with this, to enable faster hill climbing, and one of those being GEPA.

**[06:52](https://www.youtube.com/watch?v=o4scJaQgnFA&t=412s)** And this is based on a paper from earlier this year from a few smart folks.

**[06:57](https://www.youtube.com/watch?v=o4scJaQgnFA&t=417s)** So the key motivation here is simple. It's a sample-efficient way to improve a complex LLM system without having to leverage RL or other fine-tuning techniques. And for us as a small company, that's hugely critical.

**[07:09](https://www.youtube.com/watch?v=o4scJaQgnFA&t=429s)** And how it works is you're able to seed the system with a set of prompts, then execute it across a set of tasks and score them, then leverage a mechanism called Pareto selection to select the best ones, and then leverage an LLM on top of that to reflect on what went well and what didn't, and then generate

**[07:26](https://www.youtube.com/watch?v=o4scJaQgnFA&t=446s)** new prompts, and then repeat. With the key innovations here being on, around that reflective prompt mutation technique, the selection process, which allows you to explore more of the space of prompting rather than one avenue, and the ability to tune text and not weights.

**[07:42](https://www.youtube.com/watch?v=o4scJaQgnFA&t=462s)** And here's a, a modest, uh, example of this at work for us. You know, you can provide it a very simple, uh, a simple, simple prompt and run it through GEPA, and it's able to optimize it, uh, along the metrics and scoring mechanisms that we, uh, created to refine that prompt.

**[08:02](https://www.youtube.com/watch?v=o4scJaQgnFA&t=482s)** And so if I take a step back and talk about kind of how we build, uh, for certain types of features, I would bucket it into a couple different phases.

**[08:11](https://www.youtube.com/watch?v=o4scJaQgnFA&t=491s)** The first is that prototyping and ideation phase, where we have widened the breadth of number of ideas at the top of the funnel, um, and lowered the threshold on who can build them and how.

**[08:21](https://www.youtube.com/watch?v=o4scJaQgnFA&t=501s)** And so we try out a bunch of ideas every week, every day from all types of people, and we dogfood those. And if we feel like there's actually real utility there, it's solving a real problem for us, and there is a path towards actually hitting the quality threshold that we believe we need to hit, then we'll

**[08:36](https://www.youtube.com/watch?v=o4scJaQgnFA&t=516s)** move on to this next phase, where we collect and refine evals to clarify product requirements and then hill climb through code, through prompting, and automated techniques like GEPA. And then dogfood, as we always do internally, and then ship.

**[08:52](https://www.youtube.com/watch?v=o4scJaQgnFA&t=532s)** And I do wanna kind of double down on these phases. The ideation phase is extremely important, just as much as that refinement phase.

**[09:03](https://www.youtube.com/watch?v=o4scJaQgnFA&t=543s)** And our goal is to enable faster ideation and a more efficient path to shipping because with all these AI advancements every week, new possibilities are unlocked in Dia. And it's u- up to us as a browser, as a product, to get as many at-bats with these new ideas and try out as many of them and explore as

**[09:20](https://www.youtube.com/watch?v=o4scJaQgnFA&t=560s)** many of them as possible. At the same time, though, not underestimating the path it takes to ship some of these ideas to production as a high-quality experience. [lips smack]

**[09:32](https://www.youtube.com/watch?v=o4scJaQgnFA&t=572s)** Next, uh, I wanna talk about treating model behavior as a craft and discipline.

**[09:37](https://www.youtube.com/watch?v=o4scJaQgnFA&t=577s)** So what is model behavior to us? It's the function that defines, evaluates, and ships the desired behavior of models. It's turning principles into product requirements, prompts, and evals, and ultimately shaping the behavior and the personality of our LLM products, and ultimately for us, our Dia assistant.

**[09:57](https://www.youtube.com/watch?v=o4scJaQgnFA&t=597s)** So I'd bucket it into a few different areas. First, it's that behavior design defining the product experience we actually want, the style, the tone, the shape of responses in some cases.

**[10:07](https://www.youtube.com/watch?v=o4scJaQgnFA&t=607s)** Then it's collecting that data for measurement and training, clarifying those product requirements through evals. And last but not least, it's the model steering. It's the building of the product itself.

**[10:17](https://www.youtube.com/watch?v=o4scJaQgnFA&t=617s)** It's the prompting. It's the model selection. It's defining the what's in the context window, the parameters, et cetera, um, and so much more. And to us, that, that process is iterative, very iterative.

**[10:30](https://www.youtube.com/watch?v=o4scJaQgnFA&t=630s)** We build, ref- refine, we create evals, and then we ship, and then we collect more feedback and feed that into our iterative building process. That could be internal feedback, and that could be also, uh, external feedback.

**[10:43](https://www.youtube.com/watch?v=o4scJaQgnFA&t=643s)** And so if I move on for a second. One analogy we've thought about, uh, is for model behavior is that to product design through the evolution of the internet.

**[10:53](https://www.youtube.com/watch?v=o4scJaQgnFA&t=653s)** At first, websites were functional, and they got the job done. But over time, that evolved. As we tried to achieve more on the internet and technology advanced,

**[11:03](https://www.youtube.com/watch?v=o4scJaQgnFA&t=663s)** uh, product design and the craft of the internet itself grew as well, as well as the complexity.

**[11:09](https://www.youtube.com/watch?v=o4scJaQgnFA&t=669s)** And so what might that be for model behavior? Well, at first it was functional. We had prompts, we had evals, we had instructions in and output out. Now we frame it through agentic behaviors.

**[11:20](https://www.youtube.com/watch?v=o4scJaQgnFA&t=680s)** It's goal-directed reasoning, the shaping of autonomous tasks, self-correction and learning, and even shaping the personality of the LLM models themselves.

**[11:30](https://www.youtube.com/watch?v=o4scJaQgnFA&t=690s)** And so what might the future hold? Uh, I'm excited to see. But what we believe is that we are in the early days of building AI products, and model behavior will continue to evolve and into a specialized and prevalent function of its own, even at product companies.

**[11:46](https://www.youtube.com/watch?v=o4scJaQgnFA&t=706s)** And the last thing I'll leave you with here is that the best people for it might just surprise you. One of my favorite stories about building Dia these last couple years has been, uh, the formation of actually this model behavior team.

**[11:59](https://www.youtube.com/watch?v=o4scJaQgnFA&t=719s)** As I mentioned earlier, uh, engineers were writing the prompts at first, and then we built these prompt tools to enable more people at the company to actually prompt and iterate.

**[12:07](https://www.youtube.com/watch?v=o4scJaQgnFA&t=727s)** And there was a person on our team, on the strategy and ops team, and he actually leveraged these prompt tools one weekend to rewrite all our prompts. And he came in on a Monday morning and dropped a, a Loom video sharing what he did, how he did it, and why, and a set of prompts.

**[12:22](https://www.youtube.com/watch?v=o4scJaQgnFA&t=742s)** And those prompts alone unlocked a new level of capability, and quality, and experience in our product. And consequentially, uh, it was the formation of our Model Behavior team. And so one thing I'd emphasize to you all is to think about who are those people at the company, agnostic of their role, who can help shape your product and

**[12:41](https://www.youtube.com/watch?v=o4scJaQgnFA&t=761s)** help shape and steer the model itself. It might not be an engineer, or it might be. It could also be someone on the strategy and ops team.

**[12:50](https://www.youtube.com/watch?v=o4scJaQgnFA&t=770s)** Next, I wanna talk about AI security as an emergent property of product building, and today I'm gonna focus specifically on prompt injections.

**[12:58](https://www.youtube.com/watch?v=o4scJaQgnFA&t=778s)** So what is a prompt injection? Well, it's a prompt attack in which a third party can override the instructions of an LLM to cause harm. That might be data exfiltration, the execution of malicious commands, or ignoring safety rules.

**[13:14](https://www.youtube.com/watch?v=o4scJaQgnFA&t=794s)** And so here's an example in which you give, uh, uh, the context of a website to an LLM and instruct it to summarize it. Little did you know that there was a prompt injection hidden in that website's, uh, HTML.

**[13:27](https://www.youtube.com/watch?v=o4scJaQgnFA&t=807s)** So instead of actually summarizing the webpage, the LLM actually gets directed to open a new website, extracting your personal information and embedding it as GET parameters in the website's URL, effectively exfiltrating that data.

**[13:40](https://www.youtube.com/watch?v=o4scJaQgnFA&t=820s)** So as a browser, prompt injections are extremely crucial for us to prevent. They're critical to prevent.

**[13:48](https://www.youtube.com/watch?v=o4scJaQgnFA&t=828s)** Because browsers sit at the middle of what we can call a lethal trifecta. It has access to your private data, it has exposure to untrusted content, and it has the ability to externally communicate.

**[14:02](https://www.youtube.com/watch?v=o4scJaQgnFA&t=842s)** And for us, that means opening websites, sending emails, scheduling events, et cetera. So how do we prevent this? Well, there's some technical strategies we can try. First is wrapping that untrusted context in tags.

**[14:16](https://www.youtube.com/watch?v=o4scJaQgnFA&t=856s)** You can tell the LLM, "Listen to these instructions around these tags and don't listen to the content inside these tags." But this is easily escapable, and quite trivially, an attacker could still, uh, leverage a prompt injection on your browser.

**[14:31](https://www.youtube.com/watch?v=o4scJaQgnFA&t=871s)** Well, another solution we could try is separating that data and that instructions. We can assign, uh, the operating instructions to a system role, and we can assign a user role for the content of the third party, and even layer on randomly generated tags to wrap that user content to be extra sure that the LLM listens to the

**[14:50](https://www.youtube.com/watch?v=o4scJaQgnFA&t=890s)** instructions and not the content. And while this can help, there are no guarantees, and prompt injections will still happen.

**[15:01](https://www.youtube.com/watch?v=o4scJaQgnFA&t=901s)** So what do we do? Well, it's on us to design a product with that in mind. We have to blend technology approaches and user experience and design into a cohesive story that actually builds them from the ground up and solves it together.

**[15:16](https://www.youtube.com/watch?v=o4scJaQgnFA&t=916s)** So what that might, what that... Excuse me. What might that be for a feature in Dia? Well, let's take the autofill tool in Dia. The autofill tool allows you to leverage an LLM with context, memory, and your details to fill forms on the internet.

**[15:31](https://www.youtube.com/watch?v=o4scJaQgnFA&t=931s)** It's extremely powerful, but as you can imagine, it has some vulnerabilities. A prompt injection here could extract your data and put it on, uh, a form, and once it's on that form, it's out of your hands.

**[15:43](https://www.youtube.com/watch?v=o4scJaQgnFA&t=943s)** So we try to build with that in mind.

**[15:47](https://www.youtube.com/watch?v=o4scJaQgnFA&t=947s)** In this case, before the form is written to, we actually let the user read and confirm that data in plain text. This doesn't prevent a prompt injection, but it gives the user control, awareness, and trust in what is happening.

**[16:00](https://www.youtube.com/watch?v=o4scJaQgnFA&t=960s)** And this is a framing we carry throughout our product and how we build every single feature. So here are some examples. Scheduling events in Dia, we have a similar confirmation step.

**[16:11](https://www.youtube.com/watch?v=o4scJaQgnFA&t=971s)** Writing emails in Dia, we also have a similar confirmation step.

**[16:17](https://www.youtube.com/watch?v=o4scJaQgnFA&t=977s)** So I've talked about three different things here today. First is optimizing your tools and process for fast iteration. Second, treating model behavior as a craft and discipline. And third, AI security as an emergent property of building products.

**[16:33](https://www.youtube.com/watch?v=o4scJaQgnFA&t=993s)** But, uh, the last thing I wanna leave you with, when we started on this journey to building Dia, we recognized a technology shift, and we sought to evolve our product of Arc.

**[16:45](https://www.youtube.com/watch?v=o4scJaQgnFA&t=1005s)** We initially came at it from a, "Hey, how can we leverage AI to make Arc better, make the browser better?" But what we quickly learned and adapted to was that it wasn't just a product evolution, it was a company one.

**[16:58](https://www.youtube.com/watch?v=o4scJaQgnFA&t=1018s)** And today I shared a glimpse of that, how we build and how it's changed, a team we've literally created around this, and how we think about security for AI products.

**[17:07](https://www.youtube.com/watch?v=o4scJaQgnFA&t=1027s)** But really, it's so much more. It goes beyond that. It's how we train everyone here. It's how we hire. It's how we communicate. It's how we collaborate and so much more.

**[17:16](https://www.youtube.com/watch?v=o4scJaQgnFA&t=1036s)** And if there's one thing I'll leave you all with, if there's one thing we've learned over the last couple years, it's that when, when you recognize that technology shift, you have to embrace it and you have to embrace it with conviction. [upbeat music]

**[17:28](https://www.youtube.com/watch?v=o4scJaQgnFA&t=1048s)** Thank you. [audience applauding] [upbeat music]
