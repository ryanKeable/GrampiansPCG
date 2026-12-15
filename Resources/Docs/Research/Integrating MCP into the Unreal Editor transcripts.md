All right. Hello everyone and uh welcome to From Words to Worlds. We really
0:07
appreciate you being here today. I'm Nathan. I'm JS. And I'm Quentyn.
0:13
And today we're are going to talk to you about the work that our teams did to enable an MCP server in the Unreal
0:20
Engine. And um hopefully all of you are here because you know we announced yesterday that we've launched official
0:26
MCP support in Unreal with the 5.8 date release. Uh it's open, it's free, and
0:32
we're releasing not just a server, but support out of the box for two dozen different uh engine and editor systems.
0:40
It's something just shy of a thousand different uh APIs that are all ready to go. And like we showed in the state of
0:46
Unreal, you can do a lot with those tool sets out of the box. Things like materials, blueprints, PCG, uh the
0:54
works. And our goal today is going to be to dig down, go under the hood, talk
0:59
about uh what we did to enable that and then how you can extend the MCP for your own games and experiences.
1:06
So before I do that though, I want to talk a bit about the philosophy that we have and we've tried to embody in
1:11
building this technology, which is what we want out of an LLM is that we believe it should be an assistant and not a
1:18
magic bullet. um this isn't just a statement of principle, it's a statement of like what we believe the technology
1:23
is good at today. And so in order to make sure that we were following this vision, we had three principles that we
1:29
thought about a lot during development. And the first was that we wanted to make sure that we were working with LMS in a
1:34
way that was directable where the AI or the model is there to amplify your
1:40
creative intent, not to replace it. The second principle is that everything
1:45
should be editable. that AI, the LLM, it shouldn't get special access, special
1:50
permissions, special formats. That everything that an LLM does, should be inspectable by you while it's doing it.
1:57
And the results of that work should be indistinguishable from anything any human did with the asset so that when
2:04
the model is done, you can edit it, change it, review it, etc. And then
2:09
finally, we wanted to make sure that we weren't building like a closed system or a black box. Unreal has always been a
2:15
tool that you can take and customize and extend and we wanted to make sure that our MCP and LLM work embodied that and
2:22
there's a very very clear path for customization by all of you and then finally we wanted to do all of this not
2:29
in the context of like a cheap demo or a toy example but a scenario that would be
2:34
really challenging for a large language model something like world building and uh to tell you more about that I'll
2:40
welcome JS thank [applause]
2:47
Thank you, Na. So, I'd say roughly about a year ago, we wanted to explore our world building
2:54
with benefit from LLM's reasoning and while staying true to our vision. How
2:59
would it end something really complex like building a city procedurally?
3:05
But we had a core challenge to deal with spatial operations. As you may know, LLMs typically struggle
3:11
with those. They're really, really good with words, but they're not naturally built for 3D environment creation or
3:18
low-level spatial operations. So, how do we go from the text on the left to the
3:23
city on the right? We felt like we had a solution, or at least a part of it. Unreal Engine excels
3:30
at this, especially with its built-in procedural content generation framework or PCG. So the idea became really really
3:38
simple. We have a great tool for spatial world building Unreal and a powerful new
3:43
tool for reasoning and automation the LLM. What if they became friends?
3:50
To achieve this we combine four key elements together. First tool sets
3:55
followed by primitives examples and skills or in short documentation.
4:00
Let's dig into each of those to better understand the foundation of our approach.
4:06
You could think of an LLM as a brain in a jar. So the first prerequisite for any
4:12
of this to work is to give the LLM the ability to interact with Unreal. And it
4:18
happens to be that tool sets do exactly that. They are APIs for LLMs. In our
4:23
case, we use and combine multiple, but the most important one for this particular challenge is the PCG tool set
4:31
and its set of dedicated functions. mainly everything to do with creating,
4:37
editing, reading, and executing graphs. Nathan will cover uh later in this talk how you
4:44
two can extend the collection of tool sets that we provide. Now that the LLM
4:49
is able to interact with Unreal, we need to give it the best context possible for it to succeed.
4:56
It started with providing its vocabulary, which we call PCG primitives. It allows the LLM to build
5:03
environments faster and more reliably without having to reason about every single step. PCG can be seen as a chain
5:11
of functions to build worlds. But unlike Python, which LMS are way more familiar
5:17
with, PCG is much less represented in their training data. So they mainly rely
5:23
on the documentation and what they can extrapolate from it, which is not great.
5:30
So we went on and created a library of over 80 plugandplay uh primitive spatial
5:35
operations. It's a mini framework using PCG subgraphs on top of all the native
5:41
operations available. Simply put, they're streamlined byte-size functions
5:46
that the LMS can string together as words to build environments in our as
5:51
you can see in this video. These functions are being added to the graph uh by asking it to create shapes,
5:58
compose them, applying transforms or simply sampling, filtering and spawning.
6:04
These subgraphs are fully parameterized and documented. They don't need LLMs to
6:09
work at all. But on the other hand, LLMs are much more capable with them.
6:15
Keep those in mind because everything we'll show next is using these small operations combined together. Our
6:24
next step was to build a lot of examples. These are complete PCG graph built out of the primitives ranging from
6:32
use case agnostic basics to concrete environments of different types. If the
6:37
primitives functions where it's vocabulary then the example would be these simple uh sentences, paragraphs,
6:45
chapters and sometimes even entire books. As you can see here, the LLM can consult them at any point in time to
6:52
build something similar or reproduce it. But it can also learn from u useful
6:58
patterns that they can apply in different situations. Since this is all datadriven, you can
7:04
extend the system quite easily by providing project specific primitives and examples, but you can also use the
7:11
LLM to build them if you want, which we actually did once we had the everything set up.
7:18
The final essential component is skills. They contain the information that the LLM needs but doesn't have to succeed at
7:25
a given task. But they also help generalizing beyond the examples. To stick with the language metaphor, skills
7:32
are the principles of good storytelling. And these guideline these guidelines extend way beyond the PCG framework. We
7:40
can create and combine skills for anything in the engine. Uh including actor and asset manipulation, materials,
7:47
lighting, Niagara, name it.
7:52
With these four key elements, tool sets, primitives, examples, and skills, we're now ready to do world building. And
7:58
that's what we're going to showcase. Let's look at a small scale example
8:03
first as an illustrative for illustrative purpose.
8:10
On the left here we have Unreal Engine and on the right is a terminal. The key prompts are summarized on the lower left
8:16
corner. In this single session, we load the required tool sets and skills. Then
8:21
define the context. We want to furnish this modern apartment living room. The next step is to provide a
8:29
description such as its dimension and whereabouts in the level. Then we want to place props. First a sofa with a rug.
8:38
then a wrong coffee table which are all retrieved by the LM using semantic search. We keep adding more and more to
8:45
the scene and adjusting as we go. At any point in time, you can add an asset
8:50
manually to the level and refer to it in your session context.
8:55
Spatial relationships are important even in such a small space.
9:00
Now you'll have to expect to adjust things because it will definitely fail, especially with pivots, overlaps, and
9:07
orientations. A standardized library with good information and instructions about transforms for your project will
9:14
go a very long way. Once we have our basic layout, we can start using prompts
9:19
that have a much larger impact. We use it here to give a story to the scene or try a complete rearrangement. At this
9:27
scale, the gain is obviously not in the individual asset placement, but in those broader, more impactful changes for
9:34
faster iteration. So now, let's move to city scale where things truly starts to shed.
9:48
So from the very beginning we wanted to challenge the new PCG system plus the
9:53
LLM resining we've connected to it with something ambitious and uh larger um
10:00
something like an entire city and if you remember we had made a city in the past for the Matrix Awaken
10:07
and this city was a really hard one. It was a very complex system and it was
10:13
generated outside of Unreal and overall was fairly rigid to set up and to
10:19
interact with and we figured that using this would be a perfect playground for
10:24
the PCG primitive plus the example workflow that we've established.
10:30
Now what we are going to show is uh how we managed to create this entire procedural generation of the city sample
10:37
through PCG and prompting. This is its procedural story prompt by
10:44
prompt and through manual interaction in the viewport. We reshape the city layout starting with splines that define the
10:50
city boundaries, the main roads that create districts, lots, roads and
10:55
buildings through a chain of complex relationship and operation. And as you
11:00
can see in the lower right on the PCG graph, the primitive we talked about earlier becomes the spatial vocabularies
11:07
who which the LM do the CT building process. It will write brick by brick
11:12
the logic of how we build a city. [snorts] We are establishing the rules
11:17
like the highway supersedes building footprints or the terrain hills conforms
11:22
to the road and highways. Which building style should be used on for this or that
11:29
category of districts? And then the same applies to the forest that will uh build itself around the the
11:36
city with its own PCG graph. A little later we ask to sparse
11:43
to scatter sparsely uh building districts to make the city skyline. And finally the city rule book is written
11:53
and the result is a fully parametric city entirely generated with PCG and
11:59
prompts in Unreal Engine. This didn't take weeks like it used to. It took a
12:05
day. This is not a black box. This is real data that you can open, inspect,
12:11
edit, extend, and that could be shipped in a game today. Built from a complex and in network of
12:18
interdependent PCG graph, every part of the city can be adjusted, regenerated procedurally in a few minutes. You can
12:26
ask to swap an entire district to be a park, reserve block to be a parking. The LM understands how the graph are
12:32
organized and what needs to be updated.
12:37
And looking a bit closer, we can demonstrate the procedural procedural nature of the system. Here you can see
12:43
the buildings rebuilding around the highway. Or you can ask for a specific
12:48
building to be pro more prominent in the scene and DLM will scan through the city
12:53
and assess what this means. While the system makes the building still
12:59
editable, it's not a locked in actor.
13:05
And this worked for an inquir uh for an entire team. Here another artist Jess uh
13:12
recreated Central Park in a separate session and we dropped it directly in the in the city. And because it's
13:18
procedural, you can see that it rebuilds itself around it. And one convenient feature of using the LM is that we can
13:26
refer to real world data. So for this park we simply ask uh for the actual size and layout of central park and how
13:33
to reproduce its key feature at the correct scale.
13:39
And so as we progressed we realized that we we don't always need to create PCG
13:44
graph for small operation and we came up with what we called uh instance. It's a fire and forget function call. It's
13:51
executing a pre-made PCG graph without leaving a trace in the level. And that means that we can benefit from the
13:58
entire framework without forcing the user into a graph. Again, this is all data driven. You can
14:04
extend those as you want and all the the example you see in the video are
14:10
currently using the PCG primitives. So we create a spline uh using selected
14:16
actors. In between that spline, we scatter assets. We shuffled everything.
14:21
Then after a few manual operation, we can save everything as an assembly and
14:26
spawn it back in the level as an optimized actor. And keep in mind that this is not using any PCG graph that
14:33
will stay in the level. This is just called on the fly.
14:39
So while the L&M can actually make a forest uh with the primitive and the example we've provided, we wanted to
14:46
tackle something a bit more complex which is a biome core. And for for those who have never heard of it, biomeco is a
14:53
powerful PCG datadriven biome creation tool. It's highly complex and kind of
14:58
requires pretty advanced knowledge. And here we created a skill to guide the L&M
15:03
on how to use biome core. And so now it's aware of all the data structure and
15:08
how to create it from the ground up. So it's a lot more convenient to use. It's can it's like prompting to ask for it.
15:17
That's a great example where the L the LLM can help you use a system that already exists and that has been proven
15:24
to work. It's valuable approach alongside what we've shown before.
15:32
Another great example of skill use was for the lighting. When we started to uh
15:38
experiment with lighting and we asked the LLM to adjust the default lighting setup, we quickly realized that just
15:45
based on the list of parameters and the documentation that he knows about um the
15:50
LLM wasn't able to do too much of a good job. And also something else to think
15:56
about is that he can modify parameters on the fly, but it doesn't actually visual feedback. So he doesn't know if what he has done actually worked.
16:04
So as we tried in on this not only we provided feedback to what it's doing and we try to capture all that feedback into
16:11
a skill but we also gave it the ability to to take screenshot and iterate on it. So
16:19
now with the skill it knows the subtle detail of the default lighting setup of Unreal, which asset are composing it,
16:25
how they work between between each other. And we gave it some fundamental lighting skills like starting from the
16:31
ground up with the light position and the intensity. So he has like the overall color and mood, the correlation
16:38
between the direct and field lights or something like not overcompensating everything in the postprocess to try to
16:45
desperately give a look. And I think most importantly as I mentioned is like now it can take screenshots. So it will
16:52
go on a cycle of changing parameters taking a screenshot evaluate and try to
16:59
converge toward the look. And that's what we're going to see here. So let's say for example we ask for a
17:05
purple desk. Not only will we'll adjust the sun position which is kind of expected but it will modify all the
17:10
parameters at once and make it more compelling. He will touch the cloud, the sky tint, the postp process dominant
17:16
values, everything together while taking screenshots. Now for the overcast actually an
17:21
interesting attempt where he actually got it wrong. He modified the cloud material in the wrong way and then he
17:27
was taking a screenshot and assessing that it was good but it was actually because it was fully blown white
17:32
[snorts] but then you know you can chat chat your way back to correctness like you would do with any chatbot because at
17:39
the end it's conversation as I mentioned before like for central park you can refer to special to real world place so
17:45
it finds the information that matches that kind of like color temperature climate um and coordinates And because
17:54
we can provide images now, we can also ask it to hit a precise visual target
17:59
and it will cycle through the screenshot and parameters to try to you know converge and achieve that look.
18:08
So from all of those experimentation exploration we we have a few insights
18:13
that we would like to share. We are quite happy how PCG uh fit naturally to
18:19
be the spatial language for the LM and that works out pretty well. But something that we realize is that
18:26
the take as the technical artist is the key and that's something that should not be underestimated. This takes a lot of
18:34
time and experience to use it to its foot full potential and that's not going to be a one prompt that's going to give
18:41
you result. You need to know what you're doing and you need to use it to assist you.
18:47
looking at what we've done and the exploration we've done is a good place to start because we've already ironed
18:53
out the initial kinks of the of this system. You should know that all the
18:58
primitives and example can be used with or without the LLM. It's not a closed
19:05
system. And what the LLM helps you create with PCG doesn't have to be used
19:11
with LLM. it will always produce deterministic results because this is PCG and I think
19:17
most importantly you can extend it to your proper use cases and that's exactly
19:23
what we are going to cover next with Nathan. Nathan please show them how it's done.
19:29
[applause] Cool. So our final section is on how you
19:37
can extend uh the Unreal MCP in a way that's particular for your gamer experience. Um as a little bit of
19:44
context, right, the big picture is that we've talked about the MCP server, which is the bridge or the gateway between,
19:50
you know, you and your agent and the world of Unreal. JS and Quinton, right,
19:56
just talked about many of the things that we've done uh inside the existing engine systems and what we've learned
20:01
along the way. And now I'm going to talk about how you can take some of these principles and technologies and extend
20:06
them yourself. We're going to talk about three types of extension. Tool sets,
20:12
skills, and examples. And uh we'll start with tool sets. So uh in case you've
20:17
forgotten 15 minutes ago, tool sets, what are they? Uh they are really APIs
20:22
for LLMs. And why APIs? It's really about efficiency. If you want to have um
20:28
an LLM interact with an application, doing it programmatically is, you know, much more token efficient and lower
20:34
latency than trying to, you know, move the mouse and click around. And there's just one problem, which is that like one
20:41
of the L's in LLM stands for language. And so LLMs and the MCP standard speak
20:46
JSON. Uh but as game developers, we work with blueprints, C++, Python. Um, and we
20:54
don't really want to worry about JSON conversion and the standards behind it. Um, and this is particularly important
20:59
because we're gonna expose like entire domains, right? Not just one or two functions, but like the PCG tool set you
21:06
can see is many functions. There are many domains in Unreal. So, we're going to add a lot of tools. And our team, one
21:13
of our goals was to make it as easy as possible to add new domains and add new tools without worrying about, you know,
21:20
tons of boilerplate logic. So the way we've tackled that is leveraging Unreal's reflection system. Um Unreal,
21:27
you know, going back a long time has had a great reflection system with, you know, uruct and frropy and all of that.
21:33
And we're going to leverage that to automatically create the JSON that we need. And for MCP, we actually need two
21:39
flavors of JSON. One is called JSON schema and the other is called JSON data. And if you're not familiar with
21:45
this, JSON schema is basically the type definition. So you know if you say I have a function and that function has an
21:52
argument and that argument is an integer well the schema is what tells you you know things like the name and type of
21:58
that argument but then of course whenever you invoke a function or set a property you need its value and that's
22:05
that's JSON data and these two things you know go together and you need um both of them working to have an MCP
22:11
integration. Uh the thing is like integer you know looks pretty simple but of course in Unreal you know we need to
22:17
think about supporting enums and then there's also strcts maybe more than a few strrus uh and ultimately we have to
22:24
support like all of the things all the types including you know pointer like types like u object and u class and then
22:31
they can be nested so you have containers of arrays of strrus you know it goes on and on um but we've done that
22:38
work for you uh the 58 has very very robust JSON schema and JSON data
22:44
conversion. So hopefully this is a detail that you'll think about now and never again maybe uh I hope so with that
22:52
uh it makes it really really easy for you to build APIs where that conversion is handled automatically. And so uh in
22:59
58 if you want to make uh a new tool set it's very simple you just derive from U tool set definition and then when you
23:07
want to add tools to that they're just static U functions just like anything else you would write in Unreal same
23:14
types same signature same metadata same tool tips um excuse [clears throat] me because of that everything is fully type
23:21
safe and you don't really need to learn anything new you just write your tools exactly the way you would write an API
23:27
for anyone else in your game. Uh, also because we're leveraging Unreal's reflection, all of this stuff works in
23:34
Python as well. I actually started my career as a technical artist. I love Python. It's a great language. And we
23:40
wanted to make sure that exposing, you know, editor features wasn't something that only, you know, engine programmers
23:46
could do, but technical artists, technical designers, software test engineers could all do that um in, you
23:52
know, C++ or in Python. uh and because of that basically your
23:57
signature is the schema and we can automatically take that C++ or that
24:03
Python we'll create the JSON schema for you handle the JSON data bindings uh
24:08
we'll also pick up things like metadata so tool tips become documentation mins and maxes all of that stuff is
24:14
automatically bundled up for you and so basically what happens is that when the LLM now wants to invoke one of your
24:21
tools it will send some JSON data over the wire and something like Oh, this is the name of the function I want to
24:27
invoke and this is the JSON data of the arguments into that function. We convert
24:32
that transparently and then we call your function and to you it just looks like your code ran. Um the parameters you
24:39
know uh are called in the U function is invoked and then when you're done you return whatever you want just like you
24:46
normally would in Unreal and we convert that from the Unreal types to JSON data
24:51
and send that back over the wire. Super simple. uh really really fun to work with. There's a couple other things that
24:58
we've considered that are worth thinking about. Um very often LLMs you'll ask it to do something and then it invokes a
25:04
long running operation and you know ideally you don't want to block the editor for seconds, minutes, anything
25:10
like that. You want to be able to happen in the background. So we've actually built the tool set internals are all
25:17
inherently asynchronous but u functions are not right functions are just fire and forget. So we've built um a little
25:24
bridge which is a class that's designed for returning asynchronous results. Um
25:29
the base class is called U tool call async result. There's a bunch of the subasses for different types like if you
25:36
want to return a string asynchronously or an image. Those are all built in. You can extend it with your own types. Super
25:43
easy. And then you can make your own asynchronous functions that kind of do whatever they want. use whatever async
25:49
framework uh is best for your game and then return that uh result over the wire through the tool call async result.
25:57
So in doing all of these you know couple of dozen tool sets we've learned a few things sometimes painfully and we wanted
26:04
to share some highle learnings and best practices with you. So one of the first things when you're building a tool set
26:10
is you want to like make the API clean. Take the time to give functions and
26:15
arguments, you know, good names, write tool tips, think a bit about the types,
26:20
right? You want to design your API kind of like you're designing it for like a junior programmer. You know, somebody
26:26
who's really smart but maybe isn't an expert in your domain. And so kind of clarity of API design really helps that
26:32
junior programmer, which is roughly what LLMs are in this domain today. You want your APIs to be complete. And so you
26:40
want to do kind of a CRUD type approach where you know if there's a setter there should be a getter but often there might
26:46
also be a list function. Um if you look at a lot of cases we say oh well I as a human I know what the properties are but
26:53
the LLM doesn't. And so you want you know not just get property and set property but list properties so that the
26:59
LLM even knows what it could get or what it could set. Uh composability is really
27:04
really important. LLMs have a lot of knowledge. They're really really good at kind of putting building blocks
27:10
together. So you want to build your APIs not to be kind of like monolithic or on rails, but to be modular and flexible so
27:17
the LLM can say, "Okay, you gave me this job. I'll put the APIs together in this way. Oh, a different job, different
27:22
APIs." Um, and so using kind of like types that are combinable, clear makes
27:28
for uh composable and usable APIs. And finally, you really want to be in a
27:33
sense communicative. Um, modern LLMs are really trained to be good problem
27:38
solvers, but that's predicated on feedback. And obviously your APIs can include positive feedback like, oh, it
27:44
succeeded or it failed or here's the actors that were selected. But very often LLMs will make mistakes. They'll
27:51
invoke tools with invalid arguments. A system won't be available. and you want
27:56
to not silently fail, but actually return a useful error that tells the LLM like what went wrong and why and maybe
28:03
even how it might fix itself. And we actually have a standard error path in tool sets where in Python and in C++ you
28:10
can return informative errors and they'll automatically get sent over and because that way you don't have to say
28:15
well let's make sure the LLM never makes a mistake like it's going to make a mistake but you can make sure that it's
28:20
able to fix the mistakes when they happen. So the second thing we want to talk about are skills. As JS mentioned,
28:28
skills are really a distilled information that the LLM needs but
28:34
doesn't have. You know, the LLM has kind of like a fuzzy recollection, right, of all of the text on the internet. It's
28:39
got whatever is in the context window. Um, but I really liked uh Quinton's example of the lighting skill where like
28:46
in Unreal when you're doing lighting, you really want to set the sun before the sky, right? And that's a kind of
28:53
important gotcha um that the LLM may not get right much of the time, may not
28:58
know. That's kind of like technical artist knowledge. But when you write it down in a skill, it allows the LLM to
29:04
perform that task more reliably. So we've added a native kind of skill to
29:09
Unreal. It's a new class called U agent skill, and it's based on an open standard called agent skills. uh if
29:16
you've ever worked with like clawed code the uh skill definition is the same one
29:22
and we've basically just taken the same semantics and spirit and tried to make it uh Unreal native. So because this is
29:28
a new U class, making a new skill is just a matter of deriving from U agent
29:33
skill. You can do that in C++ uh Python or in blueprints. And the blueprints
29:39
part is kind of neat because it's becomes a U asset. And so if you want to say like have a skill and check it in
29:45
and share it with other people on your project, you just add it to your project like anything else and check it in like anything else. And now it's sharable.
29:53
One of the other cool things though is you can see the base of a skill is just like a big bucket of text and that's
29:58
great but um because we're in the world of you know U objects we actually allow
30:04
for programmatic skill text construction. So if you want there's a function that you can override that
30:10
whenever we read the skill text out we invoke the function and that way you can modify edit append to your skill
30:17
basically programmatically getting some extra context you know out of your project before the LM sees the final
30:23
skill text. So again best practices things that we found work best. The first is that you
30:30
really want to focus on skills that are novel that are adding information that the LM can't get anywhere else. So if a
30:37
tool already returns that info, don't put it in the skill. If it's a million times over on the internet, don't put it
30:44
in a skill. Focus on the things that are proprietary, novel, surprising. Right?
30:50
Secondly, you want your information, your skill to be written in a kind of collegial form. Often when people
30:56
encounter skills for the first time, they think of it as like I'm going to I'm going to script the LLM and be very didactic and pedagogical and write a lot
31:04
of text and this do this and not that. But LLMs again, they're pretty smart and tokens are precious. So you want to
31:11
actually write them like it doesn't need to be that elaborate like the same way you would talk to a colleague. Hey, when
31:17
you're lighting the sun or when you're doing outdoor lighting, set the sun before the sky and then maybe look at the clouds. Right? Literally, that's the
31:24
kind of text that works well in skills. Um, you want skills to be durable. And
31:30
so, another gotcha is that you want to be careful about embedding things like names of properties or names of
31:36
functions that could easily change out from underneath the skill. And because skills are at the end of the day pure
31:41
text, it's hard to programmatically verify things like, oh, I renamed this property, but I didn't update the skill
31:48
and now the skill is kind of a lie. Um so again and being novel and collegial
31:54
actually helps you avoid writing things uh that are that specific. And then finally uh you want to be parsimmonious,
32:01
right? Context is precious. Every token counts. So take the time to like write a
32:06
shorter letter and really focus on those previous best practices which will result in like just the information you
32:12
need and no more. Finally, I want to talk briefly about examples. We had lots of good
32:18
demonstration of that earlier. So the thing I'll touch on here is how do you find examples or how do you help the LLM
32:24
find them? And there's two models we've seen work well. One are what we call static examples. And these are like
32:29
templates where you decide up front, hey for effects, you know, maybe it's like an explosion, maybe it's like a spell,
32:36
maybe it's like a tracer, and you decide great there's, you know, these are my effects, these are my templates, go for
32:42
it. that works well in some domains, but there are other domains that like say gameplay programming where the best
32:49
example for a weapon might be different than a powerup and might be different than an NPC even though they're kind of
32:55
all blueprints. And so you in those cases uh dynamic examples work really
33:00
well where essentially you want to make sure that your tool set is able to you know inspect and read your assets and
33:06
then the skill will tell the LM hey actually you know if you're doing this go find an example and read it and maybe
33:13
here's the rules for what good examples look like or where you might find them. Again it's the way you would talk to a
33:18
new colleague and the dynamic example discovery helps the LLM work in more complex and kind of funible domains.
33:26
So hopefully that gave you an understanding of how we extend tool sets, skills and examples. And to bring
33:32
us home going back to JS. [applause]
33:40
All right, in conclusion, uh let's wrap this up. Here are some more of our key
33:46
takeaways. The LLM and tech inside Unreal such as PCG can be used in ways
33:53
that are really complimentary. they can truly be friends after all.
33:58
We're already seeing benefits in our own internal productions. But this is still
34:03
experimental interaction, reliability, speed, cost. There's a lot of work still
34:09
to go and you can follow the work on GitHub. Uh it's quite like
34:15
self-contained so you can expect to be able to integrate in your projects or cherrypick whatever you want. We also
34:22
generally like to think that if it's useful for users, it will be for LLMs
34:29
and vice versa with or without using LLMs. In the end, features get developed
34:36
and improved for all use cases. As example for 5.8 eight in this world
34:41
building exploration context we worked on the primitive library manual exits
34:49
performance and stability across the board. So these are all crucial for all Unreal Engine users uh and PCG users. If
34:57
you recall our vision was to build an extensible system that was uh directable
35:04
and that would produce editable output just like everything else in Unreal. And
35:09
we're exactly here today. The LLM assists you, but true art skills are
35:14
required to make the most out of it. But once you do, you can start iterating
35:20
faster. This is what is actually available for you. the MCP server tool sets and skills
35:26
that we've talked about including uh example implementation of a semantic search the PCG primitives plugin with
35:34
all of its spatial operations examples and the instant fire and forget function calls
35:40
on Unreal Engine skills for clothe code plugin and we're planning on releasing
35:45
the CD sample PCG plug-in as of later this year uh we're targeting end of
35:51
summer so you can load and explore everything. It might contain a few more primitives in that exact city that we've
35:58
showed today. To get going, you can use and uh scan
36:03
this QR code. Uh it should get you to the official documentation where there's more detailed guidelines, but you can
36:08
also search for MCP in Unreal Editor on our official docs page.
36:15
But before we open the discussion in this Q&A session, I would like to say a very big thank you to everyone who's
36:22
working on this with us and thank you for coming to this [applause]

All

From Unreal Engine

Related

For yo