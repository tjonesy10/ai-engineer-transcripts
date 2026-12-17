---
title: "Data is Your Differentiator: Building Secure and Tailored AI Systems — Mani Khanuja, AWS"
video_id: "ROfHHJmumcc"
url: "https://www.youtube.com/watch?v=ROfHHJmumcc"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "20:10"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3356
---

# Data is Your Differentiator: Building Secure and Tailored AI Systems — Mani Khanuja, AWS

[Watch on YouTube](https://www.youtube.com/watch?v=ROfHHJmumcc) · uploaded 2025-06-27 · 20:10 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/ROfHHJmumcc-data-is-your-differentiator-building-secure))

## Transcript

**[00:00](https://www.youtube.com/watch?v=ROfHHJmumcc&t=0s)** [on-hold electronic music] So today we are going to talk about data as your differentiator or maybe about coconuts.

**[00:22](https://www.youtube.com/watch?v=ROfHHJmumcc&t=22s)** Let's see. Right. So that's why I was like, I'm confident that I'll, uh, wake you up a little bit. And by the way, these coconuts dance also. [laughs] Courtesy of Amazon Nova models.

**[00:33](https://www.youtube.com/watch?v=ROfHHJmumcc&t=33s)** Okay. Enough about coconuts, and, um, we'll connect the dots and revisit our coconuts because they're dancing, and I love dancing coconuts, right? Remind us of the beach and the, you know, vacation and everything.

**[00:48](https://www.youtube.com/watch?v=ROfHHJmumcc&t=48s)** But let's come back from vacation now. Serious work to do. Okay. So we have been talking about generative AI, and, um, we all know that generative AI adds a lot of business value if done right.

**[01:04](https://www.youtube.com/watch?v=ROfHHJmumcc&t=64s)** Right? That's a, that's a big if. And, um, it can take your business to the highest level, as you can see in this image, right? But however, when you are building something that big that can change how your users interact with your applications, then think about the foundation, right?

**[01:24](https://www.youtube.com/watch?v=ROfHHJmumcc&t=84s)** The foundation has to be even deeper. And what is that foundation? That's your data. Because your data is representing your company, your brand, your organization. So you have to get the data together.

**[01:40](https://www.youtube.com/watch?v=ROfHHJmumcc&t=100s)** And we all know this since the very beginning of machine learning world, and you would say, "Mani, what is new that you are, that you are, that you are, you know, presenting over here?"

**[01:50](https://www.youtube.com/watch?v=ROfHHJmumcc&t=110s)** So the new thing is that the data requirements for building generative AI applications are different. Generative AI is different, and so there are special treatment that you need to give to the data based on your, uh, application and the business requirements.

**[02:07](https://www.youtube.com/watch?v=ROfHHJmumcc&t=127s)** So that is exactly what we are going to talk about today. And data is not just about, okay, I have to transform my data, I have to load my data, I have to parse it, I have to load it, you know, all that stuff.

**[02:19](https://www.youtube.com/watch?v=ROfHHJmumcc&t=139s)** That is still there and very important. But the most important thing is how is your data interacting with the technology? How is it interacting with your people? How... Do you still have data silos?

**[02:32](https://www.youtube.com/watch?v=ROfHHJmumcc&t=152s)** If yes, then what about your applications? Because these models can take up lots and lots of data, right? So how are we doing with all those interactions? Because no longer we can afford to be in a silo.

**[02:44](https://www.youtube.com/watch?v=ROfHHJmumcc&t=164s)** And that's what... That's the exact reason why we have to get our foundation right, and our foundation is data. So let's see.

**[02:54](https://www.youtube.com/watch?v=ROfHHJmumcc&t=174s)** Now, there are certain common applications. Let's take an example. And there are so many ap- uh, applications, the possibilities are infinite, right? However, let's, you know, break it down and see with these three applications how your, uh, data requirements may differ.

**[03:11](https://www.youtube.com/watch?v=ROfHHJmumcc&t=191s)** The first example is the travel agent. So if you're building a travel agent, what kind of data would you need? First, with that travel agent, it's going to interact with your end users, so it needs to know about your customer profile, right?

**[03:27](https://www.youtube.com/watch?v=ROfHHJmumcc&t=207s)** Because if it doesn't know about your customer profile, it's literally like, um, remembering somebody's name when they have left the room. How weird that would be, right? Because you want to give personalized experience, and personalized experience require personalized data, and it also brings up a lot of responsibility because you can no longer afford to have PII information

**[03:50](https://www.youtube.com/watch?v=ROfHHJmumcc&t=230s)** disclosed. You have to be responsible. You have to maintain your brand image. In addition to that, you also need company data. For example, your travel policies. If somebody asks for a refund, whether that person qualifies for the refund of the ticket or not, it will be defined by your travel policies, which airline, so on and so forth.

**[04:10](https://www.youtube.com/watch?v=ROfHHJmumcc&t=250s)** Right? So a lot goes into when you are building like a virtual agent, for example, a travel agent in that scenario. However, if you're building a conversational, uh, contextual chatbot for improving the employee productivity for common questions, what do you really need?

**[04:25](https://www.youtube.com/watch?v=ROfHHJmumcc&t=265s)** You need data about your company, absolutely. You need to make sure that that employee has access to that data, and you are not, by mistake, giving additional access more than that is required.

**[04:38](https://www.youtube.com/watch?v=ROfHHJmumcc&t=278s)** So super important. And then you need other integrations like how this conversational, uh, chatbot will be, you know, presented, whether it's a Slack integration. It can be anything, maybe a custom application, so on and so forth, and the data can reside in different data sources.

**[04:54](https://www.youtube.com/watch?v=ROfHHJmumcc&t=294s)** So that's another thing. The third use case talks about the marketing. If you're building it for a brand, so obviously those requirements, data requirements, will be different. So now that we have established that our data requirements will be different for different use cases.

**[05:10](https://www.youtube.com/watch?v=ROfHHJmumcc&t=310s)** So now let's take a deeper dive and double-click on the travel agent. Let's say I have a travel agent. What do I need? First, we all know about the prompting.

**[05:20](https://www.youtube.com/watch?v=ROfHHJmumcc&t=320s)** I'm not going to repeat that in this session. So you need a prompt. You need a system prompt, plus your user queries, and your user queries will become part of your prompt, right?

**[05:30](https://www.youtube.com/watch?v=ROfHHJmumcc&t=330s)** So the query will be passed into. That's again, your data. The instructions is your data. And, uh, sometimes you can have like a prompt, uh, catalog or a template based on different requirements.

**[05:42](https://www.youtube.com/watch?v=ROfHHJmumcc&t=342s)** Your agent might choose to pick up a specific prompt, you know. Who knows? The way you design or the way, uh, your business requirements are will derive how the design will look like.

**[05:52](https://www.youtube.com/watch?v=ROfHHJmumcc&t=352s)** Then the second third is context. Now, this context is no longer static. It's coming from your data again, right? And the data can be different data services, data sources.

**[06:03](https://www.youtube.com/watch?v=ROfHHJmumcc&t=363s)** And then the model that you are using, maybe you're using out-of-the-box model, but maybe you have fine-tuned the model. Again, you need data for training your model representing your company.

**[06:13](https://www.youtube.com/watch?v=ROfHHJmumcc&t=373s)** So you need data in every step before you can get meaningful output. Now, one thing that is not mentioned over here is the responsible AI part, which I'm not losing sight of, and I'm going to talk about it, but just in a moment.

**[06:28](https://www.youtube.com/watch?v=ROfHHJmumcc&t=388s)** So now we have established what we need, but you will be like, "Okay, we all know what we need. We have talked enough. How will we solve this problem?"

**[06:37](https://www.youtube.com/watch?v=ROfHHJmumcc&t=397s)** So that's where we have Amazon Bedrock. So Amazon Bedrock not just provides you with the choice of the models, but it also provides you with some of the amazing features, such as Bedrock Data Automation, using which you can build your custom data pipelines, uh, transform your data, and we'll talk about that.

**[06:56](https://www.youtube.com/watch?v=ROfHHJmumcc&t=416s)** Or if you want to fine-tune the model, you have model customizations, you can evaluate the models, you have model evaluation. If you want to build a RAG application very quickly, rather than writing the code from scratch, you can use, uh, Bedrock knowledge bases, uh, to do that for you and reduce your time to go to market.

**[07:14](https://www.youtube.com/watch?v=ROfHHJmumcc&t=434s)** And again, I'm not forgetting responsible AI, and we have Amazon Bedrock Guardrails which can help you with that. So we have to do whatever we are doing, whether we are building an agentic RAG application or we are building a, let's say, summarization application or a classification application or detecting a fraud, or it's our same contextual, uh, chatbot.

**[07:36](https://www.youtube.com/watch?v=ROfHHJmumcc&t=456s)** We all h- we have to do all of this in a very secure and in a private m- uh, manner with safety guardrails in place, so that's what we are going to do.

**[07:47](https://www.youtube.com/watch?v=ROfHHJmumcc&t=467s)** So now bear with me and t- let's take another example of a simple RAG application for building a contextual chatbot. Let's simplify a bit so that we can go deeper, right?

**[07:58](https://www.youtube.com/watch?v=ROfHHJmumcc&t=478s)** So let's say you want to build a chat application. What would you need? Data. Now, with data, we have Amazon Bedrock Data Automation, using which you can build your custom data pipelines just with a single API, right?

**[08:12](https://www.youtube.com/watch?v=ROfHHJmumcc&t=492s)** That's amazing. Maybe you have data which is, uh, in the form of the videos or text, uh, or images. You need to comprehend those images because they have information.

**[08:25](https://www.youtube.com/watch?v=ROfHHJmumcc&t=505s)** When I say images, I'm not talking about describing a portrait over here. I'm talking about you might have financial documents which have charts, which have line graphs, and you need to make business sense out of it.

**[08:37](https://www.youtube.com/watch?v=ROfHHJmumcc&t=517s)** How would you do that, right? So you need some mechanism to do it. Of course, you can do everything on your own, but how we can make it faster, right?

**[08:46](https://www.youtube.com/watch?v=ROfHHJmumcc&t=526s)** That's where Bedrock Data Automation comes into play. Then next, we have Amazon Bedrock Knowledge Bases. Now, you would say that, "Yeah, I can build, you know, a contextual-based chatbot, a RAG application," and there are so many tools out there.

**[09:00](https://www.youtube.com/watch?v=ROfHHJmumcc&t=540s)** But let's talk about how Knowledge Bases can help you. One way is, what do you really need when you are building a application? We have talked about data processing, and Bedrock Knowledge Bases have native support for Bedrock Data Automation.

**[09:13](https://www.youtube.com/watch?v=ROfHHJmumcc&t=553s)** Then we need to define a chunking strategy. Do you want to build a logic for your own chunking strategy, or you want to just leverage some of the things which are out of the box?

**[09:22](https://www.youtube.com/watch?v=ROfHHJmumcc&t=562s)** Such as if you have complex tables and stuff, you can use, uh, hierarchical chunking, semantic chunking. But then you would say, "Yeah, that's good, Mani, but sometimes we need the custom logic for chunking," so you can actually do that.

**[09:36](https://www.youtube.com/watch?v=ROfHHJmumcc&t=576s)** And then you can augment the prompt. You would need to vectorize it. You can select a particular foundation, uh, model, uh, embeddings model for, um, creating the embeddings, and we provide you the choice of using which vector store to store your embeddings.

**[09:51](https://www.youtube.com/watch?v=ROfHHJmumcc&t=591s)** Once all that has been set up, the data ingestion is set up, the incremental updates to the data is set up, because that's what Knowledge Base brings out of the box.

**[09:58](https://www.youtube.com/watch?v=ROfHHJmumcc&t=598s)** You don't have to write that custom logic, right? Once that is all set up, what do you need? You need APIs to retrieve the information, right? So when, when I say retrieve, there is actually a Retrieve API, using which you can retrieve, uh, the similar content.

**[10:14](https://www.youtube.com/watch?v=ROfHHJmumcc&t=614s)** And then when you are saying, "I'm doing the search," um, yeah, semantic search is good, but how do I optimize on search? So there is hybrid search. So we provide you those options, and you can pass it as parameters rather than implementing it on your own, right?

**[10:29](https://www.youtube.com/watch?v=ROfHHJmumcc&t=629s)** And now that we have established on how this Retrieve API works, you can augment it with a model and then, uh, get the response back. But there are so many different techniques like reranking, post-processing, uh, query decomposition.

**[10:43](https://www.youtube.com/watch?v=ROfHHJmumcc&t=643s)** So we have, uh, another API which we call RetrieveAndGenerate, which can do everything out of the box, as the name suggests, and also provide you with controls such as, oh, I want reranking, I want, uh, query decomposition.

**[10:56](https://www.youtube.com/watch?v=ROfHHJmumcc&t=656s)** So all you have to do is pass in the par- right parameters. If you have complex queries, it can handle that. Okay. So now we have the RAG application.

**[11:05](https://www.youtube.com/watch?v=ROfHHJmumcc&t=665s)** We have processed our data. We have the RAG application. But remember, I talked about the guardrails, right? We need to generate responses responsibly, right? So that's where Amazon Bedrock Guardrails provides you with so many features.

**[11:22](https://www.youtube.com/watch?v=ROfHHJmumcc&t=682s)** And, uh, with this limited time, I cannot go into each and every feature, but think of it. We are taking example of a contextual-based chatbot, right? I want the users or the information that is being presented to my end user to be, to not have the PII, right?

**[11:41](https://www.youtube.com/watch?v=ROfHHJmumcc&t=701s)** Or maybe not have any, um, keywords which are not good, because sometimes models can say stuff that they are not supposed to, right? [chuckles]

**[11:52](https://www.youtube.com/watch?v=ROfHHJmumcc&t=712s)** Uh, in a casual coffee chat, that's okay, but not in a formal setting when you are being recorded, right? [laughs] So that holds the same for our models as well.

**[12:01](https://www.youtube.com/watch?v=ROfHHJmumcc&t=721s)** So that's where Amazon Bedrock Guardrails comes into play. You can create, like, your own policy. You can define, uh, your own custom guardrails, uh, give examples of what is not to be shared, even ground your responses, reduce hallucinations, and then figure out how your users are interacting when they are triggered, because everything is logged.

**[12:22](https://www.youtube.com/watch?v=ROfHHJmumcc&t=742s)** And you can identify your user patterns as well with that, right? So now we have this chatbot, right? Bear with me, just visualize it. Uh, you have established, uh, the data processing using BDA, you have established a RAG application using Amazon Bedrock Knowledge Bases, and you have created guardrails, and you have integrated that with, uh, with your

**[12:44](https://www.youtube.com/watch?v=ROfHHJmumcc&t=764s)** knowledge bases because there is a native integration. So you would think that, "Yeah, I'm all set," right? Of course, you're all set. But how about the coconuts that we talked about, right?

**[12:55](https://www.youtube.com/watch?v=ROfHHJmumcc&t=775s)** They have to come into play because we mentioned that. So we will talk about coconuts. Uh, but before that, uh, I was supposed to actually transition it when I say your application [chuckles] is ready.

**[13:06](https://www.youtube.com/watch?v=ROfHHJmumcc&t=786s)** So now let's say your application is ready, and then you have images, and it's able to give you the responses and search, uh, back in the form of the images, right?

**[13:16](https://www.youtube.com/watch?v=ROfHHJmumcc&t=796s)** You have ingested the documents, so everything is ready. You're getting the responses back. But yes, now let me come back to the coconuts.

**[13:24](https://www.youtube.com/watch?v=ROfHHJmumcc&t=804s)** So yeah, the dance. I like, I like the dancing coconuts, but let's derive meaning out of it. So far, we have been talking about data processing, how data is important, how...

**[13:36](https://www.youtube.com/watch?v=ROfHHJmumcc&t=816s)** which Bedrock features can help. And now coconuts? Yes, because that is one thing that I want you to remember when you get out of this room, because coconuts are super important, and you will see how, right? [laughs]

**[13:53](https://www.youtube.com/watch?v=ROfHHJmumcc&t=833s)** So actually, what happens is a lot of, uh, people have talked with me about, um, the best practices of building RAG applications, and these are not just for the RAG applications, actually.

**[14:07](https://www.youtube.com/watch?v=ROfHHJmumcc&t=847s)** They... Some of these concept or most of these concepts can be extended to other generative AI applications as well, right? So we'll talk about that. So I want to, you know, have some time for...

**[14:20](https://www.youtube.com/watch?v=ROfHHJmumcc&t=860s)** to go into this because this is important. So now you have this RAG application, but remember, we started with the data, and we talked about how chunking strategy is so important, right?

**[14:33](https://www.youtube.com/watch?v=ROfHHJmumcc&t=873s)** And having the right strategy will make the difference in the accuracy of the generated responses. So this is an important step, right? But this is only a step. The second part is optimization.

**[14:48](https://www.youtube.com/watch?v=ROfHHJmumcc&t=888s)** I talked about reranking, I talked about parsing, hybrid search, but there are so many other techniques like query reformulation, decomposition. You need to understand how to optimize my application.

**[15:01](https://www.youtube.com/watch?v=ROfHHJmumcc&t=901s)** But tell me one thing. Can you optimize without knowing what is wrong with your app, with your application? Can you do that? Any raise of hands? No. Right. I can see people nodding heads, so I'll take no.

**[15:13](https://www.youtube.com/watch?v=ROfHHJmumcc&t=913s)** So we cannot because we need to evaluate our application. So we will come to evaluation because before evaluation is we have to see what's going on. And also, when we are talking about optimization, one is the optimizing the accuracy.

**[15:30](https://www.youtube.com/watch?v=ROfHHJmumcc&t=930s)** The second is optimizing the cost, right? And also the latency. How do we do that? Because these are the three pillars of any generative application: performance, latency, cost. Right.

**[15:43](https://www.youtube.com/watch?v=ROfHHJmumcc&t=943s)** So how do we do that? One way of doing that is caching your results. So you can use semantic cache, which is caching... Why, why semantic? Because in the generative AI world, we don't have always the exact deterministic questions, neither the deterministic...

**[16:02](https://www.youtube.com/watch?v=ROfHHJmumcc&t=962s)** deterministic responses up to a certain extent, but not in the exact wordings. So if we have to do it, what we are looking in our cache is not the exact question, but if similar questions have been asked, I don't need to go and invoke my foundation model.

**[16:17](https://www.youtube.com/watch?v=ROfHHJmumcc&t=977s)** That will charge me money, right? And that's number one. Second, that will also re- because it will take time for the model to synthesize, it will add latency, right?

**[16:29](https://www.youtube.com/watch?v=ROfHHJmumcc&t=989s)** So we need to take care of both those things. That's why semantic caching. Similar questions quickly retrieve if th- if, if this has been asked before at all. So now we have got three things.

**[16:41](https://www.youtube.com/watch?v=ROfHHJmumcc&t=1001s)** The second is observability. We need to see what's going on, right? That's where you need to log everything, user queries, retrieval hits, model responses, 'cause that's your only way how you can monitor your, um, application to improve it, to, you know, refine it.

**[16:58](https://www.youtube.com/watch?v=ROfHHJmumcc&t=1018s)** So that's what we are doing with observability. So earlier when my, um, you know, customers used to ask me about, um, observability or best practices, I would say, "You know, observability is the crit- critical component."

**[17:13](https://www.youtube.com/watch?v=ROfHHJmumcc&t=1033s)** But now I say, "Please don't go into production or even do a pilot without observability." How will you troubleshoot? How will you improve? How will you figure out what's going on in the application if somebody complains, right?

**[17:27](https://www.youtube.com/watch?v=ROfHHJmumcc&t=1047s)** So you need observability. But now when we are talking about observability, now we know we have this additional data. What are we going to do with it? We have to do something with it.

**[17:40](https://www.youtube.com/watch?v=ROfHHJmumcc&t=1060s)** We need to evaluate it, right? We need to figure out based on my application, like for RAG application, we have context relevance, because if my context is not relevant, my search results are not good, doesn't make sense for me to put them in front of the model and pay, uh, the money and, you know, because everything has

**[17:59](https://www.youtube.com/watch?v=ROfHHJmumcc&t=1079s)** a cost associated with that, just to get a bad response. Why would I do that? I would first evaluate my search results. If my search results are good, then only I'm going to augment my, my prompt and give it to the model, right?

**[18:13](https://www.youtube.com/watch?v=ROfHHJmumcc&t=1093s)** So those are the common things that we sometimes, because we are, you know, we are quickly doing everything, we forget about it. So we have to rethink and evaluate our thinking as well as our application. [chuckles]

**[18:26](https://www.youtube.com/watch?v=ROfHHJmumcc&t=1106s)** So that's super important. But if you have a summarization use case, you can have metrics related to summarization, right? So that's why I was saying, like, these coconut is actually...

**[18:35](https://www.youtube.com/watch?v=ROfHHJmumcc&t=1115s)** coconuts are good. They're good for other applications as well.

**[18:39](https://www.youtube.com/watch?v=ROfHHJmumcc&t=1119s)** And then never go blind. Uh, so we have talked about that. But what are we going to do? Let's say in our evaluation something happened, we figured it out.

**[18:48](https://www.youtube.com/watch?v=ROfHHJmumcc&t=1128s)** We need to update. We need to update what? Sometimes our data, because if our data is stale, our answers are stale. Sometimes we have to update our strategy. So again, coming back to optimization, right?

**[19:03](https://www.youtube.com/watch?v=ROfHHJmumcc&t=1143s)** And once you have done the updates, please don't, uh, feel that you are done and you have updated, it's all good. You need to test again. So one is you are evaluating your application, you have updated it, but then you also need to have a test suite, because whenever you are doing this update, these evaluations have to

**[19:23](https://www.youtube.com/watch?v=ROfHHJmumcc&t=1163s)** be automatic. And if you have a defined path on how you are creating this test suite, the chances of you going wrong in your production application reduces, and the chances that you have a high-quality application out there in production increases by manyfold.

**[19:42](https://www.youtube.com/watch?v=ROfHHJmumcc&t=1182s)** So test. And once you have tested and tested and tested your application, you're ready to crack your coconut, and that's how you will scale. So not just the coconut, we need coconuts.

**[19:55](https://www.youtube.com/watch?v=ROfHHJmumcc&t=1195s)** And once you have cracked your coconuts, you can decorate it, and you can have your application into production and bear the fruits of success. [laughs] [outro music]
