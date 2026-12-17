---
title: "Backlog.md: Terminal Kanban Board for Managing Tasks with AI Agents — Alex Gavrilescu, Funstage"
video_id: "zMXKhhwiCIc"
url: "https://www.youtube.com/watch?v=zMXKhhwiCIc"
upload_date: "2025-11-24"
date_precision: "exact"
duration: "14:19"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2065
---

# Backlog.md: Terminal Kanban Board for Managing Tasks with AI Agents — Alex Gavrilescu, Funstage

[Watch on YouTube](https://www.youtube.com/watch?v=zMXKhhwiCIc) · uploaded 2025-11-24 · 14:19 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/zMXKhhwiCIc-backlog-md-terminal-kanban-board-managing-tasks))

## Transcript

**[00:00](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=0s)** Have you ever had your agent working for almost one hour only to understand that he went in the wrong direction? Or in the middle of something very important, he ran out of context window?

**[00:13](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=13s)** Me too. That's why in the last months, I developed a workflow that consists in dividing a big feature into smaller Markdown tasks.

**[00:23](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=23s)** Hi, I'm Alex Gavrilescu, and I'm going to present Backlog.md, a tool for project management for AI agents and humans.

**[00:33](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=33s)** Okay, let's start. So have you ever seen a terminal Kanban board? Well, when I started working on Backlog.md, I couldn't find any, so I had to build it myself.

**[00:45](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=45s)** We have a full Kanban board directly in your terminal, and here we can see our tasks for the current project, and we can actually see the details of the task directly in our terminal.

**[00:58](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=58s)** We can see the description and acceptance criterias of tasks that are still to be, uh, developed. We have the In Progress and the Done columns as well, where we, we can see what has been implemented.

**[01:12](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=72s)** In this case, we can see the acceptance criterias were implemented and someone left some implementation notes. But one of the features I always wanted to have in Backlog.md is the ability to move tasks between status columns and to reorder tasks within the same column.

**[01:29](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=89s)** So let's build it with Claude Code. Before we can build it with Claude Code, we need to have clear requirements. This is important for humans, but also for AI agents.

**[01:42](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=102s)** So first thing to do is to... we want to press M to toggle the move mode. Then the current task will be highlighted, and we know which task is going to be moved.

**[01:53](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=113s)** We can use the arrow keys up and down to move the task within the same column and change the, its order. Or we can go left and right, and this will change the status of the task.

**[02:05](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=125s)** If we press M or Enter, we will commit this move. And if we want to cancel, we will press Esc. And the user should be informed, uh, how this functionality works by showing the button in the footer.

**[02:20](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=140s)** So let's have Claude actually implement the task, uh, uh, the task. But first, the task has to be created. So we tell Claude, "Given these requirements, to create a task."

**[02:34](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=154s)** Now, Claude, the first thing that it will do is gonna search for existing tasks. Actually, the first thing that he does, he needs to understand how Backlog works and what is Backlog because Claude acts as a developer that has been re...

**[02:49](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=169s)** uh, just onboarded on our project and needs to understand how our project works. So he first reads about Backlog, and then he reads about how to create tasks correctly.

**[03:01](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=181s)** Afterwards, he creates the task. We can see here the task has been completed. And now let's check, uh, what we, what is there. So this is how it looks.

**[03:13](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=193s)** Uh, Backlog.md tasks are stored as Markdown files in your repository. We have a front matter section with meta... task metadata such as task ID, title, labels, and other metadata fields.

**[03:27](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=207s)** We have the description, and let's read if Claude, uh, actually understood why, what is the purpose of this task.

**[03:35](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=215s)** Add the move mode feature in the TUI Kanban board that allows users to interactively reorder tasks within columns and move tasks between status columns using keyboard navigation. This provides a more intuitive way to reorganize tasks without needing to use CLI commands or edit files directly.

**[03:57](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=237s)** So we can confirm that Claude really understand why, uh, we want to build this feature. The next section of Backlog tasks is the acceptance criteria. And here we can have really clear, uh, acceptance criteria that define how the task, the feature should behave, and they should be testable and easily, uh,

**[04:22](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=262s)** verifiable. This is v-- Uh, this is the first review point. This is the moment where you can actually understand if the AI agent has understood your intent and will do a good task.

**[04:38](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=278s)** The next step is the implementation plan. So we want the AI agent to come up with an implementation plan because he must understand really well the description and the acceptance criteria.

**[04:53](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=293s)** It can, uh, check the documentation and internet and search also the existing code base to understand where to put this feature.

**[05:04](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=304s)** And then at the end, it will write an implementation plan. So let's have this done actually by Claude.

**[05:11](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=311s)** So we give him the instruction to create an implementation plan according to Backlog.md workflow for the task that he just... it just created. So we wait a bit. Uh, this will take some time.

**[05:24](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=324s)** Of course, he has to really, uh, find what files have to be edited, maybe look up on the internet for some documentation and existing documentation in our project. In the meantime, let's explain how this works under the hood.

**[05:40](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=340s)** So Backlog.md uses, uh, an MCP server to expose information, instructions for the m... for the AI agents, but also tools. The most important part is the resources. So this is a special feature of MCP that Backlog.md uses to instruct the agents how to use Backlog.md The first resource is the workflow overview.

**[06:05](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=365s)** Here, uh, we're telling the agents what is Backlog and what can be used for.

**[06:11](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=371s)** And also, this overview will present the next resources that are available, which are the task creation guide, letting the AI agents know how to create tasks and what fields are required and which ones are optional.

**[06:25](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=385s)** The task execution guide, when an AI agents want to implement a task, what should be done at this point, such as putting the task into in progress, uh, status and assigning the tasks to themself.

**[06:38](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=398s)** And the last guide is about completing a task and, uh, checking the acceptance criterias if they are all actually implemented correctly, and checking all of the other requirements for the definition of done that we specified.

**[06:54](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=414s)** And then how can agents use Backlog? Well, via MCP tools. So Backlog.md server will expose certain tools for the agents so that they can run Backlog commands directly and natively.

**[07:09](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=429s)** For example, one of them is searching tasks. Before creating a new task, AI agents should search if, uh, that task already exists.

**[07:19](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=439s)** It should-- They should be able to view the details of these tasks, they should be able to create tasks, and update tasks, and update their acceptance criteria, and put them into done.

**[07:31](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=451s)** Okay, let's continue. Now, uh, hopefully, Claude finished creating the implementation plan. So let's check what we have.

**[07:41](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=461s)** So we have an architecture overview, we have implementation steps, and then he actually starts enumerating which files should be t-uh, touched and modified and the how. And here we have the, the second and most important review step.

**[08:00](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=480s)** This is the moment where a senior software engineer can really understand if the agent is going is the-- in the right direction. So it is very important at this point to double-check if everything is all right.

**[08:12](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=492s)** So now, uh, for the purpose of this presentation, let's go directly to the implementation pl- part.

**[08:21](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=501s)** So for the execution, we want to have the agent write the code for us. So Claude Code or Gemini or Cursor, they can all work with Backlog.md, and they should learn about the task, the description, the acceptance criteria, and the plan.

**[08:40](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=520s)** And what does develop the feature means? Means implement all of the acceptance criterias and putting the task into done when the definition of done is fulfilled.

**[08:51](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=531s)** So let's have Claude actually implement it. This is gonna take a while, so we're gonna pause this video and come back when Claude has finished. And we're done. Uh, before checking, um, what Claude has implemented, let's have a quick review of the Backlog workflow.

**[09:13](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=553s)** So as a human, I want to create tasks. I want to d-develop features in my project. So normally I could create tasks directly using Backlog CLI commands. But it is more convenient if we ask our AI agent to do it for us.

**[09:29](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=569s)** So we can have a human description about what we want to implement, and the AI agent will run the Backlog commands to create the task and to fill the, the sections that are needed.

**[09:42](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=582s)** And when the task is created, we can tell an agent something as simple as, "Hey, Claude, can you please implement task three hundred sixteen?" And he will do it.

**[09:54](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=594s)** So let's see what Claude has implemented. So we have our terminal here with, uh, our new Kanban board, and we can immediately spot a new command, m to move.

**[10:07](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=607s)** So let's, uh, press this button. You can see the task has been highlighted, and I can go up and down, and the task is being moved. And we can also hopefully, yes, go to the new status column.

**[10:24](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=624s)** So we can commit or we can cancel. Let's cancel because we don't want to move this task. But, for example, let's try, uh, the task that has been just implemented.

**[10:36](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=636s)** So this is the task three hundred sixteen.

**[10:40](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=640s)** Let's say there was a problem and not everything has been implemented correctly. Let's move it back in progress.

**[10:51](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=651s)** And it works. It has been successfully moved to In Progress column. So this is an example of how you can use Backlog.md with your favorite AI agent, and you can have a task implemented correctly according to your specs in few minutes.

**[11:09](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=669s)** But why does this work so well? Having Markdown d-tasks stored in your repo allows you to do a sort of context engineering, which means you can define how much an AI agent should implement within a single task so that he doesn't run out of the context window, and you know exactly what will be implemented, and they don't

**[11:31](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=691s)** implement extra features that are not wanted. And since you're-- we are using s-smaller atomic tasks, if something goes wrong, um, with each of these ta-- with any of these tasks, you can roll back, change the specs, the acceptance criteria, the description, and ask the AI agent to start again from the implementation plan.

**[11:54](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=714s)** The scope is well defined, so you can really define with... using the acceptance criteria what should be part of this feature and what should be not part of this feature.

**[12:05](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=725s)** And the tests Um, if you run unit tests, they should also, uh, check if the acceptance criteria are s- are met.

**[12:15](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=735s)** And it will allow this three re- review, uh, process that I just showed to you. The first review checkpoint is after the task is created. You can check the description and the acceptance criteria if the agent understood your intent.

**[12:29](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=749s)** Then you can review the implementation plan. You can see if the agent is going into the right direction, and at the end, you will review the code.

**[12:41](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=761s)** You can also work on multiple tasks in parallel using Git worktrees,

**[12:46](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=766s)** given that there are no dependencies. So what is Backlog? It's an open source MIT CLI tool. It has a terminal user interface, but also web interface.

**[13:00](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=780s)** AI agents can interact via CLI commands or via MCP. MCP is the preferred native way, but we also support CLI commands for legacy AI agents.

**[13:14](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=794s)** It is cross-platform. It works on most famous operating systems,

**[13:20](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=800s)** and you don't need any extra APIs or tools or databases or accounts. As long as you, uh, host all of the tasks on your Git repository, you can share them with your team, and all of the tasks are in sync, which means that Backlog checks the status of a task, even if this task has been updated on

**[13:38](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=818s)** another branch. And most important part, Backlog code has been written ninety-nine percent by AI agents. The only co- only part of the project that I written myself were the instructions and the first three tasks.

**[13:57](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=837s)** Thank you very much for your attention. If you want to know more about Backlog.md or experiment with it, you can visit Backlog.md in your browser. If you have any comments, please reach out to me, and I will be happy to help you onboard, uh, with Backlog.md.

**[14:16](https://www.youtube.com/watch?v=zMXKhhwiCIc&t=856s)** Bye.
