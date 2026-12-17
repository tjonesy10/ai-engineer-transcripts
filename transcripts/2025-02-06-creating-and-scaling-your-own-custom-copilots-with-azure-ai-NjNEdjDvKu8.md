---
title: "Creating and scaling your own custom copilots with Azure AI Studio: Hanchi Wang"
video_id: "NjNEdjDvKu8"
url: "https://www.youtube.com/watch?v=NjNEdjDvKu8"
upload_date: "2025-02-06"
date_precision: "exact"
duration: "24:21"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3056
---

# Creating and scaling your own custom copilots with Azure AI Studio: Hanchi Wang

[Watch on YouTube](https://www.youtube.com/watch?v=NjNEdjDvKu8) · uploaded 2025-02-06 · 24:21 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/NjNEdjDvKu8-creating-scaling-your-own-custom-copilots-azure))

## Transcript

**[00:00](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=0s)** [on hold music] Hello, everyone. My name is Hanchi Wang.

**[00:15](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=15s)** I'm a software engineer lead at, uh, Azure AI of Microsoft, and welcome to this talk. Um, if 2023 is the year when the world discovered generative AI, then 2024 is the year organizations truly began using and deriving business values from this new technology.

**[00:35](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=35s)** And, um, I can actually s- go quick on some of the slides because Cedric showed some of them already. But, uh, Azure at Micro- at Microsoft, Azure AI is, um, helping a lot of customers, and we definitely saw the AI adoption ex- accelerating.

**[00:53](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=53s)** Um, and our customers, enterprise customers are lar- landing their AI solutions. At the same time, many other companies are just starting to explore what AI can do for them.

**[01:04](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=64s)** And, um, but like as AI engineers, you and I know that AI is not just a plug-and-play solutions. Uh, it cannot be just tagged onto existing applications. Large language models need to integrate with domain-specific knowledge and tools.

**[01:21](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=81s)** O- outputs of these models must be carefully filtered for content safety and thoroughly evaluated. Moreover, once the AI application is deployed, engineers must continuously monitor its performance to ensure it operates ef- effectively.

**[01:37](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=97s)** Um, at Microsoft, my team has developed a suite of comprehensive tools that enable engineers to build their AI applications efficiently. And today, I'll introduce to you two of our products, Azure AI Studio and Prompt flow, and describe how they help engineers to build their own AI-powered applications.

**[01:59](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=119s)** Um, Cedric showed this a little bit already, um, and AI, Azure AI's portfolio is hosted on Azure AI Studio, the development hub for building AI applications. Within Studio, you'll find AI services like models, cognitive capabilities, and search, giving you pre-trained APIs so that you can get into production faster.

**[02:21](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=141s)** We offer Azure Machine Learning for advanced data science, model training, and full LLMOps management. We also have an end-to-end suite of tools to make AI systems trustworthy, safe, and secure.

**[02:36](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=156s)** And obviously, last month at Microsoft Build, Satya announced the general availability of Azure AI Studio, which is a big milestone. Uh, we now have more than twenty thousand monthly enterprise customers using the platform.

**[02:50](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=170s)** And Prompt flow, on the other hand, uh, complementing the Azure AI Studio, provides SDK, CLI, VS Code extension, and other developer tools to streamline the end-to-end development cycle of AI applications.

**[03:06](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=186s)** It helps developers to build, test, trace, and evaluate their applications with ease. Prompt flow is one hundred percent open source and free. You can use it purely in a local setup without the need of an Azure account, but it's, it's more powerful when used together with Azure AI Studio, where you can track your assets, traces, service connections,

**[03:28](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=208s)** and run results in the cloud. And, uh, Azure AI Studio and Prompt flow have so many amazing features. I'd like to highlight three of their superpowers in this talk.

**[03:43](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=223s)** Tracing and instrumentation allow developers to capture events from their applications and gain insights into what might have went wrong. Evaluation capabilities give you ways to improve your application for quality and safety.

**[03:59](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=239s)** And monitoring enables developers to be proactive and have visibility into production workloads.

**[04:06](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=246s)** To show you a real-world example, here's an application my colleagues and I have built using Azure AI Studio and Prompt flow.

**[04:17](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=257s)** Okay. Um, it's a basically a chatbot app that helps to answer sales data questions for a outdoor equipment company. I have some questions prepared here already

**[04:33](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=273s)** so that you don't need to see my awkward typing. Um, but this app is using the Assistant API, and Assistant API has access to two tools. The first tool knows how to translate a natural language question to SQL query and fetch data.

**[04:51](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=291s)** Uh, and the second tool is a code interpreter tool, which knows how to m- make use of that data and draw charts, right? And so this is the result of the first question, and you can see it helps to...

**[05:06](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=306s)** It, like it draw the chart and also explained what it is doing. And we can also ask a follow-up question like- It's not on the screen. Oh. Oh, okay.

**[05:17](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=317s)** Sorry about that. What's going on? Um.

**[05:42](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=342s)** Do I need to duplicate?

**[05:43](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=343s)** Oh, it's either on mirror or on extended mode. If it's on extended mode, you would have to move your item over to that screen, yeah.

**[05:50](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=350s)** Oh, okay. Maybe that will be easier. Where is that? Okay.

**[05:56](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=356s)** Yeah. You could do duplicate as well.

**[05:58](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=358s)** Okay. I'll do this. Um, yeah

**[06:10](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=370s)** Main display here. Here's your, here's your mouse. Um, main display.

**[06:23](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=383s)** And mirror

**[06:23](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=383s)** Mirror?

**[06:23](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=383s)** Yeah.

**[06:26](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=386s)** Okay. Okay, cool. And do I switch back once I go back to my slides?

**[06:32](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=392s)** No, because it's just mirroring from here to here.

**[06:35](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=395s)** Okay.

**[06:35](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=395s)** Yeah.

**[06:35](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=395s)** Okay, cool. That's good. Thank you. Cool. Um, so yeah, you can see that the question I asked is the, "Show the sales data in twenty twenty-four by month," and ask it to draw a line chart, right?

**[06:45](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=405s)** And it, it just did that. And I can ask a follow-up question like, uh, overlay that, the bar chart with a line showing the percentage difference comparing to twenty twenty-three.

**[06:58](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=418s)** And what's cool about the Assistant API is that it always has the chat history in the context, so that I don't need to restate the previous question. It has, like, everything, um, in the context ready so that it hopefully will be able to, uh, like, answer that in a little bit.

**[07:19](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=439s)** Okay. It's thinking about this. Okay. Um, this, um, uh, it did draw a line chart, but, like, it's incorrect.

**[07:37](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=457s)** And, um, it does happen from in my preparation, so I had a backup plan, which is like, um, this is actually the line chart. And that's why actually it is important to do evaluation monitoring, which is something I will show next, right?

**[07:51](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=471s)** But this is the correct line chart. Um, unfortunately, the numbers are all negative, so it looks like this company is not very doing-- uh, not doing very hot currently, unfortunately.

**[08:02](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=482s)** Um, okay. Now going back to my slides. Okay, cool.

**[08:14](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=494s)** And here's the sequence diagram of the app. With the Assistant API, it has access to, to two tools. The first one knows how to fetch data using the query generated from a natural language question, and the second tool is a code interpreter.

**[08:28](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=508s)** And by adding Prompt flow as a outer layer of the application, it enables superpowers like tracing, monitoring, as we will see.

**[08:40](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=520s)** Okay. Uh, before I show you the code, uh, can you guys see this link? You can write a little bit. Yeah, so all the code I will show, you can find it from this GitHub repository, and you can, like, uh, clone it and try it out yourselves.

**[08:58](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=538s)** Tracing and the instrumentation are top priorities for developers. Let's face it, the code we developers write doesn't always run the way we expect, right? Um, so that's why it's critical for developers to understand how the code really runs.

**[09:11](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=551s)** Let me show you the code of the chatbot app now.

**[09:15](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=555s)** If I... Okay. Oh. Um. Okay, you don't see it, right?

**[09:34](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=574s)** Hmm. It's still in... Okay. Um... Okay. So this is the public interface of the chatbot, and it's just a typical function.

**[09:50](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=590s)** It takes a question from the user and returns a chat output here. The only thing special here is the trace decorator. Oh, sorry about that. Provided by, um, Prompt flow.

**[10:01](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=601s)** And the trace decorator helps, um, to emit, uh, events, uh, emit traces to capture inputs, outputs, and events of a Python function, and it also automatically captures any interactions with LLMs, like Azure OpenAI.

**[10:20](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=620s)** And I can also quickly show you the code for the sales data insight tool.

**[10:26](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=626s)** Again, it's nothing but a typical callable Python class with the trace decorator here.

**[10:33](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=633s)** And with the, um, and f- the second tool is a code interpreter, which is the built-in tool from the Assistant API, so there's no code for that. And, uh, as a engineer, you might be wondering what is the best way to test this application and look at traces.

**[10:51](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=651s)** Prompt flow provides a local UI just for that. Okay.

**[10:57](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=657s)** And to... Okay. To start the UI, this is a command you would run, and it pf flow test, and you point at, point it at the chat completion function we were looking at earlier.

**[11:17](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=677s)** And I have already ran the command earlier, so, um, here is the UI. You can see it's running purely on my local machine, and we can ask it a question.

**[11:31](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=691s)** Like... Oops. Like the same question we were asking the chatbot app.

**[11:43](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=703s)** While this, while this is running, I can look at the traces.

**[11:50](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=710s)** Already that is coming up. It's still thinking about it, so I can click refresh to see the upcoming traces.

**[12:01](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=721s)** Um, now looks like it has completed. Let's dig into the trace a little bit.

**[12:07](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=727s)** From the high level, this is the-

**[12:10](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=730s)** Outer layer of the chatbot app, you can see the input and output from the chat. And, uh, we can look, dig into the sales data insight tool a little bit and see that the assistant API actually modified the question a little bit, and the, the tool was able to reply the right output.

**[12:31](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=751s)** And if we really want to understand how the LLM was able to do that, we can drill down even one layer deeper to see, oh, this is the question from the customer, and this is the auto-generated SQL query.

**[12:47](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=767s)** And lastly, this is the code interpreter tool which writes some Python function and eventually draw the chart we were looking at

**[12:59](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=779s)** here. Okay. And what, what do I should point out is that all the instrumentation emitted by Prompt flow are open s- OpenTelemetry's traces and events, uh, and OpenTelemetry is obviously, uh, industry standard.

**[13:15](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=795s)** That means you can configure your collectors to send the traces to your preferred destination, like Azure Monitor. And it also means that if you have other part of your application already sending OpenTelemetry traces, you can look at that and the traces sent by Prompt flow at the single place.

**[13:36](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=816s)** And, um, you may also wondering, like if I want to like collaborate with a colleague, how do I do that on a local UI, right? And Azure AI Studio has that covered.

**[13:48](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=828s)** Uh, in my local environment, I have configured my

**[13:53](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=833s)** traces to go to the, um, Azure AI Studio already, and that's how I got to this page. And you can see it's the same trace view on Azure AI Studio, and I can s- simply copy and paste this URL and share with, share it with someone.

**[14:13](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=853s)** Okay. Coming back to this. Yeah, that wraps up the first superpower, tracing. Uh, the trace decorator can be added to any apps from single LLM calls to RAG, function calling, or single/multi-work, uh, agent workflows, and is framework agnostic.

**[14:37](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=877s)** Prompt flow provides a local UI for testing with trace views. To keep the traces for longer time or share with a colleague, I can view the traces in Azure AI Studio.

**[14:50](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=890s)** Now let's talk about evaluation, focusing on application quality. LLM-based application can be unpredictable, uh, and may fabricate data or give incorrect responses, impacting the application quality.

**[15:04](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=904s)** Um, and o- often, like, folks may want to, like, try out different models, compare the pros and cons, and see which one is the best for their application in terms of accuracy, cost, or performance.

**[15:17](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=917s)** Um, and if you recall, the... A lot of the magic in the chatbot app happened in a single tool called Sales Data Insight tool, and that was able to kind of translate natural language questions into SQL queries using LLMs.

**[15:30](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=930s)** Let's see how we can evaluate that. Okay.

**[15:39](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=939s)** Okay. Cool. So the... Okay. Okay.

**[15:55](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=955s)** Um, due to the non-deterministic nature of LLMs, it's, running evaluation regularly is definitely critical, and what's im- equally important is to have high-quality test dataset. If you don't, um, Prompt flow has a suite of tools to help you to generate a synthetic test dataset.

**[16:15](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=975s)** In my case here, I have already prepared a test dataset, and the question column is what a user would ask the chatbot app, and the ground truth column is what the sales data insight tool would generate based on that question.

**[16:34](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=994s)** Okay? Let's also take a look at the evaluation code.

**[16:37](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=997s)** I'm using the evaluate function provided by Prompt flow for the evaluation. Uh, sorry, I'm using the evaluate function, um, provided by Prompt flow

**[16:49](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1009s)** from this namespace for the, um, evaluation, evaluation logic here. And the evaluate function, you can consider that as an execution engine that links the test dataset and the target, evaluation target and evaluators together.

**[17:09](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1029s)** I like to focus on the evaluators here. The first evaluator here is a content safety evaluator that comes with the Prompt flow SDK. It helps to act as a safeguard to make sure the query and the generated output are free of any harmful, hateful, or, um, uh, violent content.

**[17:30](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1050s)** And the evaluate-- the three evaluators following are custom evaluators, which gave me execution time, error rate, and sync- SQL similarity scores. The SQL similarity scores is calculated based on how similar the generated SQL query is to the ground truth.

**[17:49](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1069s)** Okay? I have pre-- Uh, I have ran a evaluation previously, uh, before this talk, and I can look at the evaluation results briefly from the terminal.

**[18:07](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1087s)** But what is even better is that I can look at the evaluation result on Azure AI Studio for a better view.[background chatter]

**[18:27](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1107s)** Okay. I can see the aggregated metrics at the top and... Okay. [chuckles]

**[18:37](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1117s)** If I refresh. Okay. Uh, I can see the aggregated re-results at the top. I can see my content safety metrics here, looks like I'm golden for that, and per row level result below.

**[18:50](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1130s)** What's really cool about this page is that I can also look at traces for the evaluation, in case I wonder how some of the metrics might have been calculated.

**[19:04](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1144s)** Okay. Uh, Cedric, in his talk, showed the model catalog, so I don't need to, like, talk too much about that. But another scenario that, um, evaluation really shines is to compare across different models, right?

**[19:19](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1159s)** Obviously, like you- there are, like, more than sixteen hundred models on Azure, um, AI Studio for the model catalog, and I can look at, like, benchmarks, right? But what is even better, like, in my case, is that I have a custom data set, and I want to evaluate the same data set across different models.

**[19:40](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1180s)** I did just that earlier this week, and here is the result. I found a couple of popular models on the model catalog. Uh, you can see the Cohere here, three...

**[19:51](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1191s)** Phi-3, Mistral, uh, Llama, and GPT, and I, uh, y- in a list view.

**[20:02](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1202s)** I can pick a couple of them to compare. For example, I can pick the GPT-35-Turbo, GPT-4 Turbo, and maybe Mistral Large.

**[20:15](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1215s)** Okay. In this comparison view, you can see that if I, if we use the GPT-35-Turbo as the baseline,

**[20:22](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1222s)** um, Mistral Large has higher execution time, which means it's slower, but it has better error rate and higher SQL similarity score.

**[20:33](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1233s)** If we put GPT-4 Turbo into picture, GPT-4 Turbo has the highest execution time, which means it's the slowest among the three. It has the same error rate compared to Mistral Large, and it has the highest SQL sim- SQL similarity score.

**[20:48](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1248s)** So this is telling me that if speed is not a concern, then GPT-4 Turbo is still the best choice for my situation.

**[21:00](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1260s)** Okay. With the second, uh, superpower, I just showed you the evaluate function and, uh, the built-in evaluators like the content safety evaluator, and also you can write your own custom evaluators using Python function.

**[21:23](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1283s)** For the final superpower, I like to concentrate on moving to production. Uh, application devel- deployment does not mean the job is done for an engineer. On the contrary, it's the start of a new journey.

**[21:35](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1295s)** It's a developer's responsibility to continuously monitor the application to ensure the application always runs as expected, and the developer needs to look at, uh, both the details for each individual request and also the overall telemetry for the whole system.

**[21:54](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1314s)** And Prompt flow, uh, tracing sends OpenTelemetry spans and events which can be collected by multiple tools, including Azure Application Insights. We deployed the chatbot app and started to collect traces in our Application Insights resource and built a dashboard.

**[22:13](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1333s)** Here is the dashboard. Oops, sorry. Okay.

**[22:28](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1348s)** Um, you can see there are performance metrics, usage metrics, and failure metrics on this dashboard. And there's so many interesting insights we can draw from here. I'll just highlight a couple.

**[22:39](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1359s)** Uh, for example, the model duration is, like, basically the speed of the model, right? And GPT-4 Turbo has the highest number compared to other models, which aligns with the evaluation result we were looking at earlier.

**[22:53](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1373s)** And for the token usage, we can see majority of the tokens are actually used for the prompt, uh, and only a few are for the completion. So if we are concerned about the cost, then maybe we need to, uh, short the prompt templates a little bit.

**[23:10](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1390s)** And the failure tells me, like, how many of the calls failed, and some of the spikes may come from, um, some of the rehearsal I did earlier this week.

**[23:19](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1399s)** Uh, and if something really went wrong, we can also, like, dig into a specific trace to look at the same trace view and the stack trace.

**[23:28](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1408s)** Okay. And final slide. Uh, this is just a glimpse of what's possible with Azure AI Studio and the Prompt flow. My team at Azure AI is dedicated to provide an end-to-end suite of tools to make AI application building easy and efficient.

**[23:49](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1429s)** At the same time, we also always have responsible AI in mind and provide enterprise-grade, uh, scalability and security. I can't wait to see what you do with Azure AI Studio and Prompt flow.

**[24:01](https://www.youtube.com/watch?v=NjNEdjDvKu8&t=1441s)** Thank you all. [outro music]
