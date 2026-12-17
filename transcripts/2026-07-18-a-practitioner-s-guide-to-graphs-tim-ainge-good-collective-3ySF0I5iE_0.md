---
title: "A Practitioner's Guide to Graphs - Tim Ainge, Good Collective"
video_id: "3ySF0I5iE_0"
url: "https://www.youtube.com/watch?v=3ySF0I5iE_0"
upload_date: "2026-07-18"
date_precision: "exact"
duration: "14:18"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2271
---

# A Practitioner's Guide to Graphs - Tim Ainge, Good Collective

[Watch on YouTube](https://www.youtube.com/watch?v=3ySF0I5iE_0) · uploaded 2026-07-18 · 14:18 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/3ySF0I5iE_0-practitioners-guide-graphs))

## Transcript

**[00:01](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=1s)** Hi, I'm Tim Ainge from The Good Collective, and welcome to AI Engineers presentation, A Practitioner's Guide to Graphs: How to Make Your AI Applications Smarter, Cheaper and More Reliable.

**[00:14](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=14s)** Graphs have always been a powerful foundation of computer science, and they look beautiful. But sometimes they're genuinely not the right tool for the job. We've all felt the wonder of a mesmerizing data science graph or ogled the graph view of our Obsidian vault.

**[00:31](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=31s)** It can be tempting to rush into something like GraphRAG or rebuilding our e-commerce shop with a graph database. But often we don't see the instant payoff we might have expected.

**[00:42](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=42s)** In frustration, many journeys end here in the dust at the bottom of the valley of despair and disillusion. What's on the other side of the valley and how do we get there?

**[00:53](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=53s)** That's exactly the question that sparked the idea for this talk. Have I nailed all of the answers? Definitely not. But what I'm finding is that the more I learn about the fundamentals of graph data structures and algorithms, the more interesting opportunities seem to present themselves.

**[01:10](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=70s)** Many of these graph-native use cases or good fits for graphs are also a lovely complement to many of the search, pattern recognition, retrieval, or knowledge-based problems that are ripe for solving in the AI age.

**[01:24](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=84s)** Now, just a quick disclaimer. This talk isn't going to go into GraphRAG or agent memory graphs. Not because I'm throwing shade on those patterns and products, but partly because there'll be many other talks covering each of those single topics.

**[01:37](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=97s)** But more importantly, this talk is for AI builders, and I'd like to focus on the underlying patterns which may just help you come up with your next big graph-powered AI application.

**[01:47](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=107s)** Today, we're going to speedrun the basics of graphs. Then we'll walk through some tips and tricks for building better graphs to get better results. And then we'll look at graph-native algorithms that leverage a graph and the benefits that they deliver.

**[02:01](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=121s)** At each step of the way, we'll open with a principle, look at an easy example and some code, and then finally, we'll reference some real-world examples with real-world benefits.

**[02:14](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=134s)** All right, let's speedrun the basics. What's a graph?

**[02:18](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=138s)** A graph is something that has nodes, also called vertices, and edges, which I sometimes call relationships, that connect the nodes together. That's it. That is the most basic definition of a graph.

**[02:30](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=150s)** We can have different types of nodes and edges which convey more meaning. Uh, we can also put labels on edges or nodes that have properties, and of course, edges can have direction.

**[02:44](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=164s)** Now that we've speedrun that, a really, really important part of getting good value out of graphs is how we build good graphs. Today, we're going to focus on extracting graphs from unstructured text, because that's a pretty common use case and a pretty popular one at the moment.

**[03:01](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=181s)** So in this example, we've defined a very basic data structure for our graph, a triple that has a subject, a predicate, and an object, or a node that somehow relates to another node.

**[03:16](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=196s)** And we say to our agent, "Hey, go and pull the key information out of this thing as subject-predicate-and-object triples.

**[03:26](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=206s)** You figure it out." And when we give it a pancake recipe, it's done an all right job. We've got a graph. But we wouldn't get very far with this graph.

**[03:38](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=218s)** It's got some problems, and we'll talk through that next.

**[03:42](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=222s)** One of the key principles about building better graphs is giving the extractor a schema to fill. In this case, if we say, "Instead of using triples, use a recipe, and a recipe has ingredients, and ingredients have a quantity," if we give this to an agent with structured outputs, what we get back is instantly way more meaningful than

**[04:05](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=245s)** the graph we had before, and a lot tidier.

**[04:10](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=250s)** So the benefit here is that with consistent node and edge types, relationships become meaningful and something that we can interrogate or query.

**[04:19](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=259s)** Let's take this a little bit further to say that a recipe has ingredients, but it also has steps, and each step is the application of a cooking technique. Now we've got a graph with structure that's starting to look a bit interesting.

**[04:34](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=274s)** Now that we have a well-defined schema and a nicely structured graph, we need to add detail to our ontology. The ontology describes how to extract information into our graph or precisely what to put into that structure.

**[04:50](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=290s)** In our case, we want to provide instructions to our agent to standardize the formatting of ingredient names and to standardize units on the metric system to make matching and conversion easier.

**[05:04](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=304s)** These extra instructions are just as important to the data model as the schema is. And boom, there we go. We've got lowercase ingredients and metric units.

**[05:17](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=317s)** We know that the best prompt in the world isn't bulletproof, though, so we'll look next how to make sure we really do standardize our units.

**[05:24](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=324s)** Here's an example where we have a couple of ingredients that probably shouldn't be represented by multiple nodes. We've got garlic cloves and minced garlic, cumin and cumin seeds, vegetable oil and oil.

**[05:38](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=338s)** We've also got plain old garlic down there as well.

**[05:43](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=343s)** So in our first attempt at solving the potato, potato problem, we can see that by taking a naive approach to mapping these, we can eliminate the duplication which unifies the nodes.

**[05:54](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=354s)** But it also strengthens the relationships between the different recipes that have common ingredient. We'll explain why this is helpful later.

**[06:02](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=362s)** The problem with this naive approach is that we've applied it retrospectively, and for this to work well, we'd have to know all of the ingredients ahead of time. Of course, these days we have embedding models which take the pain out of this sort of problem, and by using an embedding model here, we have not only more flexible

**[06:22](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=382s)** matching, but we also have the ability to match on terms that we don't need to know in advance. This is a good example of where graph techniques and AI techniques working in hybrid give us the best result.

**[06:37](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=397s)** So now that we have a well-structured graph, we have nicely curated information put into that graph, and we've done extra work to make sure that the nodes are matched or the entities are matched before we create new nodes.

**[06:49](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=409s)** Let's start talking about what we can do with our graph.

**[06:53](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=413s)** The very first thing we're gonna do is just do a simple query to see which recipes contain the ingredient garlic. We've got the Cypher or graph database query on top and the relational SQL query below just for comparison.

**[07:09](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=429s)** Here we can see all the recipes that have garlic and their ingredients, which we pruned so that they'd fit on the slide. I think if you look at this example, you can see how out of hand the SQL query might get if we wanted to traverse five, 10, 20 edges to find the nodes that we're looking for.

**[07:27](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=447s)** In a graph query, not only is it a little bit easier and more natural to write, but traversing relationships like that is where the graph data structures start to inherently excel.

**[07:40](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=460s)** Stepping things up a notch, the next graph algorithm we've got is the personalized PageRank algorithm.

**[07:48](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=468s)** This is a variant on vanilla PageRank, which was made famous by a certain Brin and Page back in 1998.

**[07:55](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=475s)** It works by having a little dude run around the graph, and he marks each node as he passes. After a certain amount of hops around the graph, he'll teleport back to the starting node, and that's the bit that makes it personalized.

**[08:09](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=489s)** It's personalized to our starting node. By repeating this process until he's completely worn out, some nodes will emerge with more marks on them than others. These are the nodes that have a stronger relationship with the starting node than those around them.

**[08:24](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=504s)** A really common and popular reference point for personalized PageRank is the Pinterest Pixie Paper. How's that for some alliteration? Um, that showed how PPR could be used for Pinterest recommendations.

**[08:38](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=518s)** But an even more contemporary one is HippoRAG, uh, which uses some other cool graph techniques as well to link memories to questions and answers. In the presentation pack, you'll find links and references to different variants and how they can be used.

**[09:01](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=541s)** So it looked a bit obvious in that last example,

**[09:04](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=544s)** but algorithms like this really shine when we have dense clusters of nodes and relationships, and it isn't that easy to infer which ones are the most important.

**[09:15](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=555s)** Another real-world example is taking a real-world US Supreme Court case and being able to find the authoritative landmark cases upon which it relies.

**[09:25](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=565s)** In this example, Miranda v. Arizona is not cited in the Kansas v. Cheever case. Uh, it's purely through the relationships in the citation graph that we are able to find it, not only to find it, but to be able to return a string of citations that show how it is related to this existing case through another.

**[09:46](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=586s)** Shortest path algorithm is another good way to look at the relationships between two nodes in a graph. In this case, where we know both nodes in advance and we don't understand the relationships, we can look at the most direct route between them.

**[09:59](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=599s)** In this case, if we say the checkout code broke after we changed the basket constructor, but I have no idea why, we can traverse the edges between those two nodes in the code graph and return either the symbols or the text or a summary as context.

**[10:17](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=617s)** In this case, the shortest path is highly useful, but we might want the k shortest paths or the shortest path that passes through a particular node or the cheapest path if the edges are weighted.

**[10:29](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=629s)** So there are multiple variants, and they're all very useful at telling us what nodes and edges might help explain the relationship between two other nodes on the graph. One of the benefits of this, being able to retrieve a subgraph as context, is that we wouldn't have found these intermediate nodes by doing vector search or even by doing

**[10:47](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=647s)** individual symbol and reference lookups, and the process of figuring that out for ourselves would have been slow. In one particular evaluation where we used this technique on a .NET code base, we saw a 40% reduction in tool calls for code search where we used techniques like this to identify the context we needed to give the agent.

**[11:10](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=670s)** This is another eShop example, and one thing I like about this particular example is that instead of starting with a node or a set of nodes and navigating our way through the graph, we're querying entirely on relationships.

**[11:23](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=683s)** We could specify a node type or a node ID in this query, and it would still be a subgraph match. However, in this case, we're searching for code in a certain shape, not knowing anything specific about the code we're looking for or any symbols up front.

**[11:41](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=701s)** We'll search for a decorator pattern in the eShop example, which is commonly used to enhance an existing class. So what we're looking for is a class that wraps its target class or consumes methods from its target class where both the wrapper and the target class implement the same interface.

**[12:01](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=721s)** Boom. There we go. In our eShop code base, we found a catalog view model service and a cached version that calls the same class and implements the same API.

**[12:14](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=734s)** If we knew we were looking for caching classes, we could have searched on that. But if we're looking for a specific pattern or if we were looking for an anti-pattern or a particular type of security issue, a malicious transaction pattern, or legal arguments in a big corpus, sometimes it's really important to be able to look for the

**[12:35](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=755s)** shape of something without knowing the specific instance or node details themselves. The benefits of subgraph matching where you have the opportunity to use it, I think are, are quite unique.

**[12:46](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=766s)** It's not so much an optimization problem as, like, a big enabling algorithm. It's something that's just not easy to do, uh, with other tools.

**[12:58](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=778s)** All right, so we've covered a lot of ground. Thanks for bearing with me. We've looked at navigating paths, at ranking how important things are, and finding patterns. We've skipped over some of the traditional flow and cost and search algorithms that you might find often used in modeling dependencies or networks, and there's heaps of use cases of those,

**[13:19](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=799s)** but I think probably a little bit more run-of-the-mill. In the presentation pack, we'll also include some notes about some of the things that we couldn't get to today, like prediction, similarity, and clustering.

**[13:32](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=812s)** These are now edging into some of the GraphRAG building dynamic graphs, uh, or schemaless graph kind of territory that we deliberately didn't want to go into today. But it is also where things get super interesting as well.

**[13:46](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=826s)** We'll have some references and some pointers in the presentation pack. Otherwise, you can go and explore some of those things on your own. So I hope that some of these concepts will have given you some insight or inspired you, and that you can take them and either use graph native algorithms or hybrid algorithms to help make smarter,

**[14:03](https://www.youtube.com/watch?v=3ySF0I5iE_0&t=843s)** cheaper, and more reliable AI applications. Thank you.
