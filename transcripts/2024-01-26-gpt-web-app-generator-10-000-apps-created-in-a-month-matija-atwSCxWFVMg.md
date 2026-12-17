---
title: "GPT Web App Generator - 10,000 apps created in a month: Matija Sosic"
video_id: "atwSCxWFVMg"
url: "https://www.youtube.com/watch?v=atwSCxWFVMg"
upload_date: "2024-01-26"
date_precision: "exact"
duration: "9:23"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1600
---

# GPT Web App Generator - 10,000 apps created in a month: Matija Sosic

[Watch on YouTube](https://www.youtube.com/watch?v=atwSCxWFVMg) · uploaded 2024-01-26 · 9:23 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/atwSCxWFVMg-gpt-web-app-generator-10-000-apps))

## Transcript

**[00:00](https://www.youtube.com/watch?v=atwSCxWFVMg&t=0s)** [upbeat music] Hey, I'm Matija, and I will show you how we created a GPT-powered full-stack web app generator and how it was used to create over ten thousand

**[00:24](https://www.youtube.com/watch?v=atwSCxWFVMg&t=24s)** applications in one month. So first, we will see what it is, and then secondly, we will check out how it works under the hood. So let's get started. So everything happens on this web page, and it's super simple.

**[00:37](https://www.youtube.com/watch?v=atwSCxWFVMg&t=37s)** First, we have to enter the name of our application. Let's say we are building a simple to-do app. Second part is describe how it works in a couple of sentences.

**[00:46](https://www.youtube.com/watch?v=atwSCxWFVMg&t=46s)** So we have a simple to-do app with one main page, uh, listing all the tasks. User can create tasks, change them, toggle them, edit them. Creativity level corresponds to GPT temperature, so we can go on the safe side and get less features, or we can go a little bit crazy, but also have more mistakes.

**[01:03](https://www.youtube.com/watch?v=atwSCxWFVMg&t=63s)** So I will stick with this balanced one. And the last thing left to do is just to hit this Generate button. Bam. Here we can see the result of the generation.

**[01:13](https://www.youtube.com/watch?v=atwSCxWFVMg&t=73s)** So we got a full-stack app in React, Node.js, Prisma, and it's all glued together with a full-stack framework, Wasp. So the secret of Wasp is that it relies on this single configuration file which describes your app in a high-level declarative manner.

**[01:29](https://www.youtube.com/watch?v=atwSCxWFVMg&t=89s)** So here, for example, we can see our auth in just a couple of lines, our routes, pages, our data model. So everything is here. And still here we can see our client code.

**[01:39](https://www.youtube.com/watch?v=atwSCxWFVMg&t=99s)** For example, here is our React, and here we have our Node.js functions which are being executed on the back end. So the last thing to do is just to download this app locally and run it with Wasp.

**[01:52](https://www.youtube.com/watch?v=atwSCxWFVMg&t=112s)** So let's do that. So I downloaded the app locally, and now we just have to run it via wasp start,

**[02:00](https://www.youtube.com/watch?v=atwSCxWFVMg&t=120s)** and there we have it. We can log in with username and password.

**[02:04](https://www.youtube.com/watch?v=atwSCxWFVMg&t=124s)** Now let's create a couple of tasks with Mage. Become an AI engineer. Mark it as done. And now let's check it out in the database. So we have a database inspector that also comes with Wasp.

**[02:21](https://www.youtube.com/watch?v=atwSCxWFVMg&t=141s)** And here we can see two rows, one for each task, and both are completed. isDone is true. So let's try adding another task. Have fun. And let's check it out in the database again.

**[02:33](https://www.youtube.com/watch?v=atwSCxWFVMg&t=153s)** We see it's not completed. isDone is false. But if we complete it, we can see now it's true. So there it is. We got a fully working full-stack web app in React and Node.js and Wasp.

**[02:48](https://www.youtube.com/watch?v=atwSCxWFVMg&t=168s)** You can also now deploy this app with a single CLI command.

**[02:52](https://www.youtube.com/watch?v=atwSCxWFVMg&t=172s)** It's a regular React and Node.js app, so you can deploy it virtually anywhere. But we have a CLI helper in Wasp that makes it super easy to deploy to Fly.io, and more providers are coming soon.

**[03:03](https://www.youtube.com/watch?v=atwSCxWFVMg&t=183s)** This is one of my favorite features. When we got Mage out, it was hardly the first AI coding agent, but it was among the first ones that could generate a full-stack web app with almost no errors.

**[03:14](https://www.youtube.com/watch?v=atwSCxWFVMg&t=194s)** When we released this and people started using it, we were getting two main questions: how come this works so well, and secondly, how can you offer it for free?

**[03:23](https://www.youtube.com/watch?v=atwSCxWFVMg&t=203s)** Is it that cheap? So let's answer them one by one.

**[03:28](https://www.youtube.com/watch?v=atwSCxWFVMg&t=208s)** There are three main reasons for Mage's performance. First, it is specialized only for full-stack web apps and nothing else, only React, Node.js, and Wasp. That allows us to assume a lot up front and makes everything easier and faster.

**[03:43](https://www.youtube.com/watch?v=atwSCxWFVMg&t=223s)** Second, it makes use of a high-level web framework, Wasp. That takes away a ton of boilerplate and makes it much easier for GPT to do its job. And lastly, Mage fixes the errors before it gives you the final result.

**[03:57](https://www.youtube.com/watch?v=atwSCxWFVMg&t=237s)** Again, because of the two points I mentioned previously, this is also a simpler problem than for the general AI coding agents. Let's dive a bit deeper. Let's go back to our generated app.

**[04:08](https://www.youtube.com/watch?v=atwSCxWFVMg&t=248s)** Since Mage knows we are building a full-stack web app and it's using Wasp for it, we can produce a lot of code up front without even touching the OpenAI's API and asking GPT any questions.

**[04:20](https://www.youtube.com/watch?v=atwSCxWFVMg&t=260s)** For example, some of the config files, then also some of the authentication logic, which we can see right here, and global CSS and similar. So we call this step zero.

**[04:32](https://www.youtube.com/watch?v=atwSCxWFVMg&t=272s)** Only then the code agent takes over. The code agent's work consists of three main phases: planning, generating the code, and fixing the errors. So let's expand the generation log and explore each of the phases.

**[04:46](https://www.youtube.com/watch?v=atwSCxWFVMg&t=286s)** Here, following the step zero, we can see the planning phase. Given our app description, Mage decides it needs to generate the following queries and actions, entities or data models, and one page.

**[04:58](https://www.youtube.com/watch?v=atwSCxWFVMg&t=298s)** After that, the generation step happens. Mage is actually implementing everything it planned for above. And finally, here comes the error-fixing phase. Mage can detect some of the common errors and fix it for itself.

**[05:11](https://www.youtube.com/watch?v=atwSCxWFVMg&t=311s)** Here, it failed to fix, so it had to try again. And final- finally, when it cannot detect any more errors, we are done. We can also see that all this took about twenty-seven thousand tokens.

**[05:22](https://www.youtube.com/watch?v=atwSCxWFVMg&t=322s)** The cool thing is that while developing Mage, we identified the most common errors it consistently kept making, like mixing up the default and named imports. Some of them we even ended up fixing with a simple heuristic without involving GPT.

**[05:36](https://www.youtube.com/watch?v=atwSCxWFVMg&t=336s)** That took care of ninety percent of all errors. Again, Wasp framework with its high-level configuration was of great help here since it removed a ton of code and reduced the space for errors significantly.

**[05:48](https://www.youtube.com/watch?v=atwSCxWFVMg&t=348s)** Now let's take a look at an- another question we had. How much does it all cost? Typical app we created with Mage took about two to three minutes and twenty-five to sixty thousand tokens, which comes to about ten to twenty cents.

**[06:02](https://www.youtube.com/watch?v=atwSCxWFVMg&t=362s)** But there is one trick we used. We used GPT-3.5 and GPT-4 interchangeably for different stages, and that reduced the bill a lot. If we used only GPT-4 for everything, the cost would have been 10X more, so one to two dollars per app.

**[06:21](https://www.youtube.com/watch?v=atwSCxWFVMg&t=381s)** What we did is we used GPT-4 only for the planning stage, which is the most complex step and one that requires the most creativity. For the actual implementation, we could comfortably use GPT-3.5, which is both faster and cheaper, and that worked great.

**[06:36](https://www.youtube.com/watch?v=atwSCxWFVMg&t=396s)** Again, the key here is that we provided a highly guided environment for the coding agent, given Wasp's web abstractions, and that's why this approach worked. This is also the main difference between Mage and the other coding agents.

**[06:50](https://www.youtube.com/watch?v=atwSCxWFVMg&t=410s)** We tried another popular agent that uses the more free approach and relies more on the GPT itself, and the cost to make a similar app as we did with Mage was between 80 cents and $10.

**[07:03](https://www.youtube.com/watch?v=atwSCxWFVMg&t=423s)** So what should you use Mage for, and what should you expect? Is it going to magically produce any app you imagine, or do you still have to put some work in?

**[07:12](https://www.youtube.com/watch?v=atwSCxWFVMg&t=432s)** At current stage, Mage serves as a really good and highly customized CRUD starter for full-stack web apps. At that level, it can operate with almost no or very little errors that you can easily detect and fix.

**[07:24](https://www.youtube.com/watch?v=atwSCxWFVMg&t=444s)** Most of people that tried it found it as a super easy way to get their app kick-started with the mainstream pieces of stack such as React, Node, and Tailwind, and that's how Mage got its popularity.

**[07:34](https://www.youtube.com/watch?v=atwSCxWFVMg&t=454s)** I personally believe this is what the future of SaaS starters look like- looks like, tailored to your app instead of starting out with a generic boilerplate. As you would expect, the more you push it, more errors it starts making.

**[07:47](https://www.youtube.com/watch?v=atwSCxWFVMg&t=467s)** On the other hand, not giving enough information and just saying something like, "Make Facebook, but yellow," can also be countereffective.

**[07:56](https://www.youtube.com/watch?v=atwSCxWFVMg&t=476s)** So what comes next? We created Mage as an experiment to see how well it can produce full-stack web apps with Wasp, and it worked surprisingly well. The current main limitation of Mage comes from its simplicity and the fact there is no interaction with the user beyond the initial prompt.

**[08:13](https://www.youtube.com/watch?v=atwSCxWFVMg&t=493s)** So that's something we are looking to add next, a live debugging mode where you can, while still on the web page, interact with the agent and request changes and error fixes.

**[08:23](https://www.youtube.com/watch?v=atwSCxWFVMg&t=503s)** Another thing that would be interesting to explore would be using an LLM that is fine-tuned for Wasp and web development, although that would also make it more expensive. Also, since Wasp has such simple and human-readable syntax, it's hard to predict how much benefit would fine-tuning bring.

**[08:38](https://www.youtube.com/watch?v=atwSCxWFVMg&t=518s)** Still, it would be a cool thing to try out. And that's it. We saw what Mage was, how it works, and what is the secret sauce that made it both fast and affordable to create web apps.

**[08:50](https://www.youtube.com/watch?v=atwSCxWFVMg&t=530s)** So thanks so much for watching. I had a lot of fun making this video with my helper, and I hope you also found it interesting. Please give Mage a try and let us know how it went.

**[09:00](https://www.youtube.com/watch?v=atwSCxWFVMg&t=540s)** We are the same team that created Wasp, which is a fully open source web framework that makes it super easy to develop with React and Node.js. Also, check out our repo and join our Discord for any questions and comments. [outro music]
