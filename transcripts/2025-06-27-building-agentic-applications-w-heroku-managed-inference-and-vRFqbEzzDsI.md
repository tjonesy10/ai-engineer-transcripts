---
title: "Building Agentic Applications w/ Heroku Managed Inference and Agents — Julián Duque & Anush Dsouza"
video_id: "vRFqbEzzDsI"
url: "https://www.youtube.com/watch?v=vRFqbEzzDsI"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "52:35"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 7946
---

# Building Agentic Applications w/ Heroku Managed Inference and Agents — Julián Duque & Anush Dsouza

[Watch on YouTube](https://www.youtube.com/watch?v=vRFqbEzzDsI) · uploaded 2025-06-27 · 52:35 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/vRFqbEzzDsI-building-agentic-applications-heroku-managed))

## Transcript

**[00:00](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=0s)** [upbeat music] Welcome, welcome you all to this Lunch & Learn.

**[00:18](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=18s)** I hope you are enjoying lunch right now that the conference brought you. Um, we are going to be talking about our recent, uh, product that we announced at Heroku, which is Heroku Managed Inference and Agents or part of the Heroku AI offering.

**[00:35](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=35s)** And we will be talking about the fundamentals of building agentic applications with this service. This is not a session, this is a workshop, so if you wanna follow along, just bring your laptop.

**[00:47](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=47s)** You only need a browser. You are not going to install anything in your computer. I swear that it's going to be, uh, easy to follow along. Also, this content is going to be available for you if you wanna continue learning at home and, um, having access to the Heroku platform during the event and the weekend.

**[01:09](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=69s)** So initially, uh, we are going to do the setup while you get ready by signing up to an Heroku account, or if you already have an Heroku account, you can just get access into the platform.

**[01:22](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=82s)** I will give you a link for you to follow. Then my friend here is going to give you an overview of what we release, and then we will go and do the hands-on.

**[01:32](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=92s)** My name is Julián Duque. I'm a principal developer advocate for Heroku. I'm here, I am with Anush.

**[01:37](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=97s)** Yeah. Hi, my name is Anush. I work as a product manager for Heroku AI. Uh, thank you everyone for joining us. Very excited to talk to you guys as well as walk you through how simple Heroku is.

**[01:48](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=108s)** Of course. And let's get, uh, started. You can join the, uh, Workshop Heroku AI channel in the AI Engineer Slack, uh, workspace. There I share the slides and some links.

**[02:02](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=122s)** Also, this is the QR code that is going to take you to the workshop site. So in the workshop site you are going to find a link that has the content and a form when you enter your Heroku account email.

**[02:18](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=138s)** If you already have an Heroku account, just enter your email that you used to sign up to Heroku. If you don't have an Heroku account, go ahead, sign up for one.

**[02:28](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=148s)** You don't need to put, like, any credit card information. And with that form you are going to get access to Heroku. You will be able to deploy applications, use our services during the duration of this week.

**[02:42](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=162s)** If you have any problems with the sign-up process, let us know. We are here to help. And this is a follow-along workshop. What are we going to do is deploy a Jupyter Notebook to Heroku, and then we are going to load all of the workshop contents into this Jupyter Notebook, and from there I will take you, uh,

**[03:03](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=183s)** with the workshop material. So let's take a picture of this. Also make sure you join the Slack channel. There is the information in there. And while you are doing the setup, my friend Anush here is going to giving...

**[03:16](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=196s)** give you an overview of Heroku AI and what we release.

**[03:21](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=201s)** Okay. Um, thank you for joining us, friends. Uh, how many of you are familiar with Heroku? Have you used Heroku before? Show of hands. Oh, nice. So, um, to set the stage,

**[03:36](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=216s)** this is the most exciting time to be building right now, and especially building with AI.

**[03:42](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=222s)** And this point has come before, right? There have been inflection points with technology that have fundamentally changed the way we build things. There was the internet, there was the cloud, there were web apps, and now there's AI.

**[03:54](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=234s)** Previously when Heroku started, we took a similar challenge. People wanted to build and deploy their apps, especially with Ruby on Rails, but it was hard. It was hard to operate it, it was hard to deploy it, it was hard to scale it.

**[04:06](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=246s)** Heroku made that super simple with git push heroku main, and a whole new host of developers could easily build, push, and scale their apps. We are doing a similar thing right now where we have taken on the challenge with AI.

**[04:19](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=259s)** We have seen that people wanna build with AI. They wanna build agentic applications. They wanna build agents that scale and operate in a way that is very simple. We wanna make sure that every software engineer right now is an AI engineer, and it is simple as attaching agents and AI to your apps.

**[04:37](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=277s)** So how are we doing that? Currently a lot of solutions are only for the day one problems. But what happens on day two? How do you operate it? How do you scale it?

**[04:47](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=287s)** There are so many models out there. How do you know this is the right model for your problem? How do you know your tools are running safely? Heroku has taken a very opinionated and curated set of models that we believe work best for our customers and developers will enjoy.

**[05:04](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=304s)** We have expanded that further by deeply entrenching these models in an agentic control loop that runs on Heroku that has access to tools like code execution, access to your data, all under the trust layer of Heroku.

**[05:16](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=316s)** And for these extension of agents, we are using the Model Context Protocol.

**[05:22](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=322s)** You might have seen online that people keep asking that who's gonna build the Heroku of AI or who... uh, this is the Heroku of X. So the question for who's building the Heroku of AI, it's Heroku of course.

**[05:34](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=334s)** Why wouldn't we? Okay. So what are the challenges right now people are facing? One of the things that I can see is that how do you, how do you figure out that this model works best for you?

**[05:47](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=347s)** How do you know that it's evaluated and traced and has the right technologies to make sure that it is performing the way you want it to perform? So these are the challenges that we're taking on.

**[05:57](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=357s)** We are curating these things such that whenever you work with the agentic applications you don't feel like it's a bunch of knobs and bells and whistles like a plane, but it's actually s- pretty simple.

**[06:07](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=367s)** By taking on, uh, the opinionated approach of having those defaults for you, you can get started with as simple as one CLI command. You, you just do He-Heroku AI models create, and that attaches AI to your app as a resource.

**[06:21](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=381s)** Uh, moving on to the next slide.

**[06:23](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=383s)** Of course.

**[06:24](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=384s)** Okay. So we have three major things that work great for our AI application or building agentic applications. One is we offer primitives like inference, where you can curate and take a set of models and access this in your apps.

**[06:38](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=398s)** We also have Model Context Protocol to extend your apps. You can build remote MCP servers on Heroku simplified way, and you can also build stdio MCP servers that run in Heroku's trusted compute.

**[06:50](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=410s)** And they'll... They can also scale to zero so that you do not pay for things that you're not using. And we also have had pgvector, which is a great vector database for embeddings.

**[07:00](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=420s)** So all, all these together give you all the primitives that you need to build agentic applications.

**[07:08](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=428s)** So how do we do this? Heroku has a trusted compute layer called dynos, and the-these compute is w- the one that runs tools for you. So ex-example, we f- we provide first-party tools, like code execution, that run on Heroku's compute, and these can run on the compute and stream the data back to you and solve your problems.

**[07:32](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=452s)** We plan to offer our additional, uh, first-party tools, such as web search for grounding. Uh, memory. Memory is really important right now, so in the future we'll probably offer memory and other compute tools that can run on Heroku's compute and provide to you.

**[07:46](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=466s)** You can bring your own tools as well using MCP that can run on our compute and stream things back to agents.

**[07:53](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=473s)** Okay. With that, I'll hand over to Julián for a more hands-on workshop, and you can build all the things I spoke about within the next 30 minutes.

**[08:02](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=482s)** Okay, let's go back to this last, uh, picture for the folks that just joined so you get access to the workshop content. And remember, we have the Slack channel in the ai.engineer workspace where I already shared these slides and the link so you can follow along.

**[08:19](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=499s)** You can follow along with me right now, or you can follow along at home with more time.

**[08:25](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=505s)** So what are we going to do is the following, so let me show you. That link is going to take you to this page. In this page, you have access to the workshop resources.

**[08:36](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=516s)** This is a website that has the instructions step by step of what you are going to be doing today. I'm going to be following these same steps right here, right now.

**[08:45](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=525s)** And second, we have a way for you to get access to Heroku. If you already have an Heroku account, just put your email, the email that you use to log into Heroku.

**[08:57](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=537s)** If you don't have one, go and sign up first. You can sign up for Heroku. You don't need to enter your credit card information. With just this invitation, you are going to get access to the workshop.

**[09:09](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=549s)** These services are going to be enabled until, uh, the seventh, like this weekend, and I can extend it if you like the content we have for you. This is going to send you an invitation to a team.

**[09:21](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=561s)** The, the, the team is called AI Engineer World's Fair. Go accept that invitation, and then you have access to this dashboard. So from the Heroku dashboard, you go to dashboard.heroku.com, you log in, and you should get access to this view.

**[09:39](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=579s)** We already have, like, some pre-deployed applications here. The workshop that I will be showing you, the Jupyter Notebook, the Brave Search MCP. We are going to use a preexisting MCP to give you an example of how to call that MCP from the Managed Inference and Agents endpoint.

**[09:59](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=599s)** And I also have another application here, which is the ai-engineer-data that has an Heroku PostgreSQL database, and we are going to see how can we build agents that has access to this database as well.

**[10:11](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=611s)** But we start the workshop first by deploying an Heroku application. So we have this Heroku Jupyter template that you can deploy to Heroku. Go to the repository.

**[10:26](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=626s)** After you have the account and logged into Heroku, just click to deploy. Click to deploy it.

**[10:37](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=637s)** You are getting this, uh, page that will ask you for an application name. Make sure that this application name is unique.

**[10:47](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=647s)** And the internet situation is a little bit slow. Let's hope it gets better

**[10:54](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=654s)** to show you the things working live. Otherwise, I, I need to start getting access somewhere.

**[11:02](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=662s)** If you join this link, please go to Slack channel. It's called workshop Heroku.

**[11:07](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=667s)** Heroku-

**[11:07](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=667s)** Yeah, AI. Yeah

**[11:08](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=668s)** ... Heroku AI workshop. And in the AI Engineer Slack channel, you can find the how to get started instructions. If you guys are stuck somewhere or you don't know how to get started, please raise your hands and I can come help you out.

**[11:20](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=680s)** Beautiful. This is the deployment page. We are going to create a new application. Remember to have a, like, a unique name. Let's do... This is [REDACTED:username]. This is going to be my Jupyter.

**[11:32](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=692s)** It is not unique. So if it is not unique, you are going to get an error. So let's do workshop to get a, a unique. And for the app owner, if you want this workshop to work without you paying anything, make sure to select the AI Engineer World's Fair, which is the team we have invited you to.

**[11:55](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=715s)** These, uh, Jupyter Notebooks are password-protected, so there is an environment variable here for you to define the password to this workshop. I'm going to use a super secure password, lab, and then click to deploy.

**[12:10](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=730s)** So this is going to deploy the application with a, a dyno where the Jupyter Notebook is going to run. The dyno is pretty much the- Container unit where your application runs, like the virtual machine on Heroku.

**[12:25](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=745s)** And it also has Heroku Postgres, so all the work that you are going to do in the Jupyter Notebook is going to get persisted into this database. And this is going to take a little bit of time to, to install.

**[12:38](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=758s)** This is pretty much, uh, fetching all the source code of this Jupyter Notebook, uh, template to Heroku, building that application and all of the dependencies, and then you have this available for you to use.

**[12:52](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=772s)** So basically you are going to get something like this. I already have this deployed, but you don't have any workshop here. So we are going to be loading that notebook.

**[13:03](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=783s)** And to load that notebook, you go and keep following the instructions. Oh, the third step that I miss is how can we provision Managed Inference main- mainly how can we provis- provision an AI model to an Heroku application?

**[13:22](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=802s)** So Managed Inference is a service that let you run AI models within the same infrastructure where your application is running. So the data is not going to third parties.

**[13:33](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=813s)** If you are using, let's say, like, OpenAI or Anthropic APIs, the data is going outside your application. This is keeping, uh, everything running inside the same network that your application is running.

**[13:47](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=827s)** And to provision this you can use the Heroku CLI, but we are going to make things easy. Once the application is deployed... This is taking, uh, time to deploy, so let's go to something that is already deployed.

**[14:00](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=840s)** Let's say this one that I, I already, uh, created before. You go to your application in the dashboard, you click to, uh, the management page, then you go to Resources.

**[14:14](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=854s)** And in Resources is where you can provision add-ons. Add-ons like Heroku Postgres, or the Key-Value Store, or a- any other third party add-on that we support on our marketplace.

**[14:25](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=865s)** The one that we are going to provision is called Heroku Managed Inference and Agents. This is our AI offering. So you are going to click on this add-on, and then you will select the model that you want to use in your application.

**[14:40](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=880s)** We support text-to-text- models from Anthropic, Claude 3.5, 3.7, and 4. We support Cohere Embed for embeddings, and we support, uh, Stable Image Ultra for image generation. We are going to be working mostly with text-to-text with inference models, so let's do Claude 4.

**[15:01](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=901s)** We submit, and that's it. Now my application can access AI services. That's the only thing that you need to do. And how this works, this is going to enable your application to have access to environment variables that contain the API URL, the API key, and the model ID.

**[15:22](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=922s)** And with those three things you can use, like, an existing SDK that supports the OpenAI specification or the OpenAI API, or you can perform, like, an HTTP request or build your own solution to, uh, run these applications.

**[15:41](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=941s)** So now we provision AI into our app.

**[15:45](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=945s)** Now our another app is deployed, so we can do the same with that, so I'm going to keep following. Then let's go and load the workshop. So I'm going to be copying this URL.

**[15:57](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=957s)** That's the Jupyter Notebook we are going to load on our Jupyter template that we deploy. And here you go to File, Open from URL. You paste that URL, click on Open, and voila.

**[16:13](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=973s)** We have our, uh, notebook ready to start.

**[16:19](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=979s)** So remember that we provision the Managed Inference and Agents service into our application. That is going to give us three environment variables. If I go here to Settings,

**[16:33](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=993s)** Reveal config vars, we see the environment variables there. The INFERENCE_KEY, the INFERENCE_MODEL_ID, and the INFERENCE_URL, the API key that we will use to call the service.

**[16:47](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1007s)** So obviously the first step that we will do is to load those environment variables on our Jupyter environment. So we will do this workshop in four parts. The first one is set up the environment.

**[17:01](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1021s)** We are going to just load those environment variables so we can continue doing our activities. Second, we are performing managed inference. This is your basic chat completions endpoint. And we will see two examples, one doing, like, basic chat completions, and the other one doing a streaming version of those chat completions endpoint.

**[17:24](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1044s)** The third, which is one of my favorite ones, is the Heroku tools or the agents part. We have another endpoint that lets you run agents that we support natively.

**[17:36](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1056s)** We have code execution agents, we have database access agents, document conversion, uh, execute commands on a dyno, and we are going to continue adding more to those. And this is just an endpoint that performs the execution of the agent in the Heroku infrastructure in our dynos, and it is just an one-off dyno.

**[17:58](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1078s)** What is a one-off dyno? It just spins up, runs the code, and it scales back to zero. So you are not paying for an application that is constantly running.

**[18:07](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1087s)** You are just paying for the amount of compute that that tool took to execute. And that endpoint also supports MCPs. MCPs that you can deploy to Heroku

**[18:19](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1099s)** And then attach them to your, uh, inference agent endpoint. And last but not least, we are going to take a look at that MCP support that we have. How can you deploy an MCP to Heroku, attach that MCP to the agent's endpoint, and also use those MCPs externally, remotely through the MCP gateway or MCP toolkits that we

**[18:43](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1123s)** have? I know it sounds like a lot, but it's going to be easy. I have a couple of exercises for you if you wanna write some code. But basically, what I will be doing here is just, like, running the code that I already have implemented here.

**[18:58](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1138s)** My good friend, thank you for coming. Okay, so first thing I told you, we need to load these three environment variables, INFERENCE_URL, INFERENCE_KEY, and INFERENCE_MODEL_ID.

**[19:08](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1148s)** And there is a fourth one that we will use for certain, uh, tool execution on Heroku, which is the target application name. So what are going to put you here in target application name, the name of the application you deploy, the name of the application, the Hero- the, the Heroku Jupyter application that you deploy.

**[19:33](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1173s)** In this case, my worsh- my Jupyter Notebook is called ai-engineer-workshop. This is the one that I'm going to use here. I am giving permission to my tool to run commands and perform compute operations on this dyno, on this application.

**[19:51](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1191s)** So here you just replace to the name of your application so you can do those examples. And later, I will show you also how can you give access to the application that has the database to run the other examples that we have for you.

**[20:07](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1207s)** So let's, uh, load the environment variables. Now the environment variables are ready, so I can continue with the examples.

**[20:18](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1218s)** Then let's go with Managed Inference. I mentioned that for Managed Inference we have the basic chat completions endpoint. This is an endpoint that you will find on services like OpenAI or Claude Anthropic.

**[20:31](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1231s)** Basically, you ask a question, you send a message or an array of messages, and you are going to get a response. This endpoint also supports custom tool execution, but this tool execution is something that is happening on your code.

**[20:47](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1247s)** So you'll need to specify the function and capture, like, the information to execute those. Or if you are using an agent framework like ADK or LangChain, it also has, like, custom tool execution internally.

**[21:01](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1261s)** But for the example, we are going to perform a basic inference. To perform the basic inference, we are, we are going to do a basic HTTP request. So we have the inference key, the model ID on the payload, so we are going to use Claude 4, which is the model that I provisioned here on my app.

**[21:19](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1279s)** And the message that I'm going to send as an user is, "Explain the conte- the concept of Managed Inference in one sentence." You can adjust the parameters that the OpenAI API supports like temperature, maximum tokens, uh, top_p, et cetera.

**[21:36](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1296s)** You can take a look at the documentation by clicking on the, uh, path endpoint, and it will take you to the documentation of that endpoint and all of the parameters we support.

**[21:50](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1310s)** And then after performing the HTTP request, we get the response as JSON, and let's run this.

**[21:58](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1318s)** And let's see how this work. So we get a response like any other AI endpoint works. So we have a chat completions object with the different choices, like the amount of messages that it returns.

**[22:11](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1331s)** Basically, we have just one message here as an assistant, and the response is Managed Inference is a cloud service that handles the deployment, scaling, and maintenance of machine learning models for real-time predictions, et cetera.

**[22:25](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1345s)** So that's a basic example. So this is something that you can do everywhere, getting inference. It became a commodity. And also to show that we also support the streaming.

**[22:37](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1357s)** Of course, we wanna have, like, a better experience, uh, while building our applications. We need to support streaming, meaning that it's not going to return the whole answer as just one JSON object.

**[22:49](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1369s)** It's going to start giving you chunks so you can get that real-time feedback when getting the response from the inference service. So here I'm just consuming chunks and printing out those chunks on the s- uh, on the screen.

**[23:05](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1385s)** The first ex-sample is going just to show you the raw version of this request. So this is using a server-sent event approach. It's sending you message events. Every message events has data, and each data is a piece of that completion object.

**[23:25](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1405s)** But in this case, you are getting like a, like a delta, like a version of that message. So you see here in the content we get nothing, then streaming is crucial for this, and then it continues giving me the response.

**[23:42](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1422s)** We get a bunch of different responses, but let's take a look how that looks like on an application when you are rendering the chunks. This is just the pure objects to understand how the API works.

**[23:54](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1434s)** Here I have another example where I am doing some parsing of that information, extracting the delta content of each response, and then at the end rendering everything as a beautiful markdown.

**[24:07](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1447s)** When I execute this, the inference service is going to start responding on real time, chunk by chunk, all the messages that I'm getting from the service. As you can see, it is a markdown response.

**[24:19](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1459s)** So at the end when we finish, we use the markdown, uh, display object here in Jupyter to get the beautiful answer here. Sometimes it will give you like a, a code example depending on what the inference, uh, service is giving you, and that's how this works and how...

**[24:39](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1479s)** This is how you can build an application to consume these real-time streams.

**[24:46](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1486s)** But now let's talk about the good part, which is the agents. Who has built an agent before, like an application that executes a tool or run, run some code?

**[24:57](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1497s)** Perfect. We have like couple hands there. Amazing. So the tools that we support today, and Anush here as product manager can tell us what we are going to be supporting in the future, are, uh, dyno run command.

**[25:10](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1510s)** Dyno run command allows you to execute a command on a dyno, like a Unix command or a script that you are, you, you already have pre-deployed on your application.

**[25:21](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1521s)** It will execute that and give you the response. So this is pretty good to run trusted code, code that you have written, that you know that it works, that it has a predictive, um, uh, predictive result, and you can just have that code running on your dyno and execute it through this, uh, this agent, this tool.

**[25:43](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1543s)** We have query databases. We have two tools here. One is Postgres get schema, and the other one is Postgres run query. Postgres get schema, mean, the LLMs doesn't know the shape of your database.

**[25:56](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1556s)** If you ask for data, it will hallucinate an SQL query, or if you have some sort of retrieval augmented generation, or if you are grounding the prompt with the shape of your database, it will generate something that is close to the shape of the data of your, uh, database.

**[26:17](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1577s)** But with this tool, it will get exactly what you have on the, on the database, and then we can pass that schema to the next tool, which is run query.

**[26:26](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1586s)** It will generate a query that will run on your database, get the result, and make inference over those, uh, data. Then we have a couple other tools for document transformation, HTML to markdown, PDF to markdown.

**[26:43](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1603s)** You pass an URL, like a website or a URL of a PDF that is hosted somewhere, and it will give you the m-markdown response so the inference can work over that text content.

**[26:55](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1615s)** It's going to perform that text extraction for you. And my favorites are the code execution one. We support for today Python, Node, Ruby, and Go. So the LLM will generate code that will run on Heroku on a one-off dyno, and it will return that response back to the inference service.

**[27:15](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1635s)** And these also support dependency installation. So the input parameter has like a, a packages array parameter where the LLM automatically say, "Okay, my Python script is going to use, uh, Pandas or NumPy.

**[27:32](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1652s)** Let's install it before I attempt to execute the tool." And all of these are just MCPs that we natively support. But you can also extend this agent endpoint by deploying your own, your own MCPs.

**[27:48](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1668s)** So now let's take a look. The agent's endpoint is different to the chat completions. It works similarly with, uh, some minor differences. For example, all of the responses are a stream, so it doesn't support like the synchronous call where it waits to give you like the full response because code execution, access to database, and these tool execution

**[28:10](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1690s)** take time. So we prefer to have it like a stream. And, um, depending on the tool you are using, you might need to give access to the tool to your database or to an application, for example, to execute a command.

**[28:27](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1707s)** So let's try that first one. Let's ru- run a demo to run a command on an Heroku dyno.

**[28:36](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1716s)** So here we are setting up the payload similar to chat completions. We have the model ID. We have the message. We are asking,

**[28:46](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1726s)** "What is the current date and time on, on the server?" LLMs doesn't know anything about like the real time. They need to use tools to be able to have context about what's going on right now.

**[28:58](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1738s)** I have asked the LLM about like information, and it gives me like information from twenty twenty-four because that's the date when they stop training that model. But with this, it knows exactly what time is 'cause it's running this command on the server.

**[29:12](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1752s)** So the tool is an Heroku tool, so I'm specifying the type to run this on Heroku. The tool that I'm executing is the dyno run command, and then the parameters for this tool are, okay, the target app name.

**[29:28](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1768s)** Remember I told you use the name of the application you deploy. And then the command to run is date and a description of pretty much what's going on with the, with the output of this, uh, command.

**[29:46](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1786s)** And I'm calling it. I'm just calling the agent's, uh, Heroku endpoint. I'm passing that payload that has the tool. This is also a, a stream endpoint, so I am having the, the stream output here.

**[29:58](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1798s)** And I'm just extracting the tool calls, and this is a standard also shape, like API shape that other, uh, API support for tool calling. But this is specifically running the tools on Heroku.

**[30:13](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1813s)** So let's execute and see the example. And I'm hoping you can execute this tool in your, in your Jupyter Notebook. So it is running this on my ai-engineer-workshop application.

**[30:26](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1826s)** It's going to execute the dyno run command. So now it is waiting until it runs the command on my app. We get the, the date and time, and then the inference response.

**[30:39](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1839s)** Cool. I mean, it's a basic example but powerful. Instead of running date, imagine if you deploy your own script that does your data extraction or connects to external services, you can just call it, call it from here from this endpoint as well.

**[30:56](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1856s)** The other one, code execution. Uh, with code execution, I am asking the inference service to perform a operation, and I am passing that code execution tool. So now that it has that tool enabled, it will try to generate code in that language, run it on Heroku, and give you the response back.

**[31:18](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1878s)** For this example, I will invite you to change Node to Python, Ruby, or Go to see different, uh, responses. I'm a Node developer, even though I have a bunch of Python here.

**[31:31](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1891s)** Some of you might recognize this is LLM generated. So sorry, not sorry. That's what tools are for. And I'm going to be executing that, uh, CodeExec Node to perform this operation.

**[31:44](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1904s)** What is the 13th Fibonacci number? This is a basic algorithm. I just wanted to do something, uh, easy. I will invite you to change this to perform a different operation and see what you can do, like break this thing.

**[31:58](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1918s)** And then for the execution, I am just parsing the response so I get like beautiful, uh, markdown code highlighting and everything. So let's perform the operation.

**[32:11](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1931s)** And, um, it will generate, uh, the algorithm.

**[32:18](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1938s)** Let's see. Okay, I will execute CodeExec Node. This is the code that I'm passing as the input. This is the beautiful markdown syn- syntax highlight code that it will execute.

**[32:29](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1949s)** That's JavaScript. Yes, that's JavaScript. And at the end, it's going to execute that code on Heroku, and then I am getting the response back. The Fibonacci number is two, three, three.

**[32:41](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1961s)** But I want to do that in Go, so just change

**[32:45](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1965s)** from Node to Go. Execute this, and it will do the same but now the code that we are going to see here is a, is a Go code, and it will do the same.

**[32:57](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1977s)** Get this Go code on an Heroku dyno, compile it, run it, and get you the response back. That looks like a Go code to me. I am not a, not a Go developer, but that definitely looks like Go.

**[33:09](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1989s)** And it execute the response, and it gave me the same thing, and an explanation, like the inference operation over that tool execution.

**[33:19](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=1999s)** But that's cool. So far we have just called one tool. The good thing about agents is that we can, uh, chain calls together, mix and match. We, we have like different agents acting together.

**[33:31](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2011s)** So now let's complicate things a little bit more, and we are going to use two tools. One is the HTML to markdown. So go to a website, do something, and then get that result and use it on this other agent.

**[33:46](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2026s)** For that, we are going to use two tools, HTML to markdown and code execution Python. So the prompt here is use the Python snippet from the Wikipedia page for Euclidean algorithm to calculate the common divisor of two hundred and, uh, two hundred and fifty-two and one hundred and five.

**[34:10](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2050s)** So it doesn't know the algorithm. I am telling directly, "Go fetch the exact one that is on Wikipedia, then run this code on Heroku and give me the response."

**[34:22](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2062s)** I'm enabling those two tools, HTML to markdown and code execution Python,

**[34:28](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2068s)** and let's run this. And now we are going to see multiple tool calling. Getting the page in markdown. So now it recognize that the Euclidean algorithm page is this one.

**[34:39](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2079s)** Now it is reading the whole content of that page in markdown, attempting to get the algorithm from there, then it's going to generate the code, then it's going to run the code, and at the end I'm going to get the response.

**[34:52](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2092s)** This execution takes a little bit more time because it is performing multiple, uh, tool runs at the same time.

**[35:01](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2101s)** Any questions so far? Is anybody doing it? If not, you have access to the workshop. You can do it, uh, at home with more time.

**[35:09](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2109s)** Yeah.

**[35:09](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2109s)** Modify the code, analyze it, and make sure, uh, the concept is understood. So it got the algorithm here,

**[35:19](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2119s)** and it execute the thing on Heroku. Now I'm just waiting for the last inference step, and that execution is done. There you go. I found the Python implementation from Wikipedia.

**[35:33](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2133s)** I calculate that number that you asked me. This is the Python snippet from Wikipedia, and then it implemented in this code, and this is how I did it. These are the explanation.

**[35:46](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2146s)** Beautiful. It works. Now, before I get into Postgres execution, we need to have access to the database, and right now the application that you have doesn't have access to that database.

**[36:00](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2160s)** If you wanna give it a try, you are going to go to

**[36:07](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2167s)** the Heroku dashboard. Where is the Heroku dashboard? Here.

**[36:14](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2174s)** To the AI Engineer World's Fair. Click on ai-engineer-data.

**[36:26](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2186s)** Go to Resources. And we have one thing here. The Postgres database tools only work on followers. Followers on Heroku are read-only. For security reasons, we don't wanna give an LLM tool write access to your database because, of course, uh, LLMs are not

**[36:51](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2211s)** trusted for that. If you want to give write access to your production database to an agent, I will invite you to deploy an MCP that does that, like the PostgreSQL MCP, give the access under your own risk.

**[37:05](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2225s)** The ones we maintain, we wanna make sure we don't, like, break production. So we have two different databases here. The master one or the main one is database. Don't touch that one.

**[37:18](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2238s)** The other one that has attachments is the follower. So you are going to expand these, manage attachments, and add your application,

**[37:30](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2250s)** like Julián Jupyter, and that's it. Now I gave my application access to the database. Second, you will need to get the name of that database.

**[37:45](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2265s)** So go to your application. In this case it's, uh, Julián Jupyter.

**[37:54](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2274s)** Go to Resources, and this database here, ai-engineer-data,

**[38:07](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2287s)** in my application is called DATABASE, so that's the name I'm going to use in code.

**[38:15](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2295s)** Since I am working on AI, um, ai-engineer-workshop, the name is different, so I'm going to show you so you can rec- recognize the differences in names. This is just the name of the environment variable on Heroku that has the connection string.

**[38:33](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2313s)** So here I have access to that database. On this application, my database is called HEROKU_POSTGRESQL_AQUA, so that's the name you are going to give and change it in your code.

**[38:47](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2327s)** HEROKU_POSTGRESQL_AQUA. So now I have access to that specific database on my app. I cannot access databases from other applications. This is for security reasons, so this is why I have to do the attachment first to be able to give permissions to my database.

**[39:05](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2345s)** If the database lives in your application, you don't need to do, to do this because your application already has access to it. That's the only thing that we need to do here to, to set up.

**[39:16](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2356s)** Uh, then we are going to enable two tools, Postgres Get Schema and Postgres Run Query. These are going to run on my application, remember the target app name, and these are going to access that specific database.

**[39:34](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2374s)** So I'm giving permission to go to those two, uh, places. So the database that we have here is a database for a solar energy company. It contains a table full of metrics with, uh, energy consumed and energy produced every hour in kilowatts per hour, and we have metrics for maybe two months.

**[39:58](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2398s)** So now what type of applications can we build with this? Like asking questions like how much energy has been saved in the last thirty days?

**[40:09](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2409s)** It's going to understand the shape of the database. It will see that it has a metrics table with these columns, then it will go and generate an SQL query to be able to get this information, and then run that query and give you the response.

**[40:27](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2427s)** And let's execute that to see how it works.

**[40:34](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2434s)** So first step is, "I don't understand your database. Let me get the schema."

**[40:41](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2441s)** So to get the schema, it executes the tool, and then you are going to see the full schema being printed here on the screen in a moment. So now we have the schema of my database.

**[40:53](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2453s)** It see the different tables, metrics with the fields, uh, products, systems, users, et cetera. So I have the information that I need here.

**[41:05](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2465s)** Beautiful. Now it will run the, the query. So it already generated the query that it is a hundred percent sure will run on my database because it knows the shape.

**[41:18](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2478s)** This is the response. It got the data. And now that after it got the data, it's going to perform the inference. It's going to extract the answer from that data, and at the end it's going to tell me the information.

**[41:31](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2491s)** It wanted to run more queries to get a breakdown of the energy by system. I have three different systems, one system that performs well, the other one that doesn't perform pretty good, the other one that it's totally horrible.

**[41:46](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2506s)** So it is also trying to get more information. Just from one, one question it is doing inference on my data, and I just enabled two tools. I didn't need to do anything else.

**[41:58](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2518s)** And there we go, the report. These are the key metrics. This is how much you have saved, and this is the breakdown per system, the best performer, good performer, and the energy deficit.

**[42:11](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2531s)** And this is ga- getting access to your data and acting over your data. We can add a third tool. Let's say Code Execution Python. I want to generate a graphic.

**[42:23](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2543s)** So it will now do a Matplotlib, uh, graphic with that data, and you can keep adding more, more things. But also the more agents and tools that you add, it will take more time to perform the whole operation.

**[42:38](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2558s)** But that's an example how can you mix and match these tools that we have here and, uh, how can you give access to agents to your data. I have a couple of exercises.

**[42:50](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2570s)** Just try to come up with an example to use a PDF and extract something from that PDF and run code. And you can do this on your own time.

**[42:58](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2578s)** We are running low on time. I want to show you now how can we

**[43:04](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2584s)** deploy and run MCPs with the same endpoint. So those are the tools we maintain, but what about the tools you are building and the tools that already exist on the MCP ecosystem?

**[43:20](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2600s)** So with Manage, Managed Inference and Agents, uh, let's say you go to the dashboard, to the configuration page, and here

**[43:31](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2611s)** you get access to the, um, model configuration, and here it has the toolkit integration and the MCP server list. So basically, this MCP Brave that I have here, the Brave Search MCP, and you might have already have access to this, so you can attach it to your own Jupyter Notebook.

**[43:54](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2634s)** Pretty much to attach an MCP, you click on Manage MCP Servers. You attach it as an application similar to what we did with the database. It's just another local application.

**[44:05](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2645s)** And there you go. We have an MCP server here that is exposing two tools, web search and local search. So now we can use these tools on the agent's endpoint.

**[44:19](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2659s)** So let me go and take a look at that. So these are the instructions, step-by-step, how can you enable an MCP. Then

**[44:27](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2667s)** it's just another tool. This time it is not a Heroku tool, it is just an MCP, and this is the name of the tool that I will execute. MCP Brave

**[44:42](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2682s)** is the name of the namespace. You can have multiple MCPs here, so this is kind of like a na- like a namespace for your MCPs. And I am going to execute Brave Web Search.

**[44:57](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2697s)** This requires an API key, and I already have the API key on my application. If you want, you can go ahead and take it. I'm going to, like, remove that API key in a moment.

**[45:08](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2708s)** Don't perform like, uh, two thousand queries, otherwise I, I'm going to get, uh, charged. But now I have access to it and the security to also enable those, those keys to your MCPs, and I will execute it as another tool.

**[45:24](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2724s)** And the prompt that I'm sending is, what is the most recent news about AI agents? Let's execute this tool.

**[45:32](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2732s)** And this MCP is running on Heroku the same thing as code execution or the Postgres, uh, tools. It will spin up a dyno, run the MCP as a standard input and output, and scale back to zero, so you are not paying for something that is constantly running.

**[45:51](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2751s)** And there we go. That's the search from the Brave Web Search. So this is the response from the tool, and now it's going to, uh, render that after the inference, uh, operation.

**[46:07](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2767s)** So I'm running MCPs on Heroku. A quick example how can you deploy an MCP.

**[46:14](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2774s)** I have, uh, an exercise here. Deploy an MCP to Heroku. I have a Perplexity Ask MCP that I just forked. This is the official Perplexity MCP. I fork it to my repository to just do one thing.

**[46:32](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2792s)** To make it Heroku-compatible, you use the Procfile, which is the file on Heroku that defines how an application is executed,

**[46:43](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2803s)** and I added the entry point as an MCP. So this is a new process type we support. Everything that starts with MCP is going to be recognized as an MCP on Heroku.

**[46:54](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2814s)** It will execute this standard input and out- and output code. It also requires an API key that I don't have,

**[47:02](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2822s)** but you can deploy it. To deploy to Heroku, I added a button to make it super easy. Click to deploy. I deploy this, uh, MCP to my space, and then I attach it to my application.

**[47:15](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2835s)** This is my Perplexity MCP. Let's add available to the space.

**[47:27](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2847s)** I don't have one. I deploy. There are certain MCPs, if you don't have an API key, it fails when you run them, so this is why I'm specifying something.

**[47:38](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2858s)** It doesn't need to be valid. And this is now a Node.js application. It will just deploy this, build this, and keep it available on Heroku, and you will be able to attach it to your, to your app.

**[47:49](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2869s)** So this is an exercise you can do and write the code to run that, that MCP that you just deployed.

**[47:58](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2878s)** Now we got the response from the previous, uh, Brave Search,

**[48:03](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2883s)** and this is pretty much the most recent news about AI agents. But remember that I told you that you can also use those MCPs outside of Heroku, not only for Heroku agents.

**[48:16](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2896s)** Let's say you are using Cursor or Claude Desktop, or you are writing your own agent in a different platform, but you wanna have those MCPs available remotely, you can use those too.

**[48:30](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2910s)** So here on the management dashboard, you see the Toolkit Integration page. So all of the MCPs that I deployed to my app are going to be available through this endpoint.

**[48:42](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2922s)** So this is a server-sent event endpoint, and it is, um, authenticated behind a bearer token, and we are working on OAuth support.

**[48:52](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2932s)** We're getting, we're getting-

**[48:54](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2934s)** So that you can run it securely. You can build remote MCP servers on Heroku that are accessible without a bearer tokens. We don't like bearer tokens. [laughs] Perfect. So now that the MCP is there, let's add, like, my, my Perplexity really quick.

**[49:09](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2949s)** Let's refresh. I need it. Perfect. I have it. It's available. I go to my toolkit, copy the token. It is the same, the same token that you use for inference, so I don't need to do this.

**[49:23](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2963s)** You just need the URL. And in my Jupyter code, I have a basic MCP client. I'm using...

**[49:32](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2972s)** So I need to install the dependency here. I'm using the MCP package from, uh, from Anthropic.

**[49:42](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=2982s)** And I'm creating an MCP client. That MCP client is going to my Heroku endpoint, passing that API key as a, a authorization header, and let's run it to list the tools that are available, and then execute Brave Web Search.

**[50:02](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=3002s)** So I'm executing the MCP that I deploy on Heroku outside of Heroku.

**[50:08](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=3008s)** Let's run this demo. And it connected. We have the following tools: Brave Local Search, Brave Web Search, and Perplexity Ask, the one that we just deployed and enabled with just two clicks mostly.

**[50:26](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=3026s)** And it executed the web search. I am not processing the result here. This is just a very basic example, but that's how can you deploy an MCP and use it externally.

**[50:37](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=3037s)** And I think, and I, I have also, like, a Cursor, uh, MCP gateway that I use for MCPs that I deploy. I just use the same approach to use my MCPs and cursor.

**[50:50](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=3050s)** And last but not least, uh, I told you that the, at least the chat completion endpoint is compatible with OpenAI API, 95%. We are working to bring it to 99%.

**[51:03](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=3063s)** There are, like, certain parameters that are not supported, but you can just use the SDK. So let's use the SDK to perform a basic operation. I am just using the OpenAI SDK with the API key and URL from Heroku.

**[51:20](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=3080s)** I perform an inference, and we should get a response

**[51:30](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=3090s)** in a moment. And there you go. We have the response. And that's pretty much what we had for you today. You get access to this notebook. Keep playing with it.

**[51:45](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=3105s)** I extended access to, to the Heroku platform, that team, until the weekend, 'cause right now, unfortunately, we don't have a free tier. We are working hard to bring it back.

**[51:56](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=3116s)** Uh, but you can go deploy, try it out, and if you have any questions, please, um, uh, connect with us on social.

**[52:06](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=3126s)** Uh, we have, um, the dev center docum, uh, site for documentation, the Heroku AI website. Uh, we created a Heroku community on Twitter or X. These slides are on the Slack, so you can get them from the Slack.

**[52:23](https://www.youtube.com/watch?v=vRFqbEzzDsI&t=3143s)** And thank you very much. I hope you enjoyed this workshop. [audience applauding] [upbeat music]
