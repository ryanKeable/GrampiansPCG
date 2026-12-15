Project Prales is a procedural wilderness generator and first-person exploration demo. Every number gives a different 4 x 4 km world, generated at runtime in Unreal Engine 5 (C++). The look is inspired by the Bohemian forests of Kingdom Come: Deliverance 2, but here nothing is placed by hand: every hill, river and forest is generated from the seed.

- Terrain: river-first heightfield (the valleys are carved where the drainage wants to go), plus hills, ridges, cliffs and tors

- Hydrology on the whole world: drainage, flow accumulation, rivers that always run downhill, lakes, springs, marshes

- Climate and biomes from elevation, moisture and exposure; forests, meadows and wetlands follow slope, water and soil

- Vegetation placed from that ecology (no random scatter layers), plus rocks, deadwood and ground cover

- Day and night, dynamic weather, two isolated forest huts and dirt tracks

- Fully deterministic: the same seed gives the same world (tested by world hashes)

The "world builds itself" sequence in the video draws the real generated data (contours, rivers, forest, trails) over the rendered terrain of seed 100001.

The game runs in real time; the trailer itself was rendered offline from the game, frame by frame at 4K60.

FULL TRAILER: https://www.youtube.com/watch?v=dy4c_mUn9m4

Happy to answer questions about the hydrology or the vegetation placement.


Upvote
165

Downvote

21
Go to comments

Repost

Share
u/adobe avatar
adobe
•
Ad

Create with depth. Move with speed. Dig into every detail and stay in flow with AI in Photoshop.
Subscribe
adobe.com
Clickable image which will reveal the video player: Create with depth. Move with speed. Dig into every detail and stay in flow with AI in Photoshop.
Collapse video player

0:00 / 0:00




Join the conversation

Sort by:

Top

Search Comments
Expand comment search
Comments Section
u/PossibleAnteater4062 avatar
PossibleAnteater4062
•
3d ago
Looks insane hopefully we get to play around with it too


Upvote
3

Downvote

Reply

Award

Share

u/haithegreat avatar
haithegreat
OP
•
3d ago
Thanks! It’s a personal project for now, so there’s no public build yet, but I’ll keep posting progress. Seasons (with snowy winters) are next.


Upvote
1

Downvote

Reply

Award

Share

u/jferments avatar
jferments
•
3d ago
Can you talk about the plant generation algorithms you used? The vegetation looks great!


Upvote
1

Downvote

Reply

Award

Share

u/haithegreat avatar
haithegreat
OP
•
3d ago
Glad you like it! Honest answer first: the plant models aren’t generated. The trees are Quixel Megaplants (free on Fab). What’s procedural is where things grow. The seed builds terrain and rivers, a climate pass works out sunlight, temperature and moisture, and that decides the biomes and forest types: beech on the middle slopes, spruce higher up, pine on dry rocky ground, alder along streams.

Open land needs a reason, like marsh on wet flats or dry grass on sunny slopes. Trees are scattered with coordinate-hashed randomness, plus canopy gaps, edge shrubs and deadwood from windthrow. Same seed, same forest. Happy to go deeper if you’re curious :)


Upvote
3

Downvote

Reply

Award

Share

u/BTSeagull avatar
BTSeagull
•
3d ago
A digital frontier


Upvote
1

Downvote

Reply

Award

Share

u/haithegreat avatar
haithegreat
OP
•
3d ago
Ha, with a lot more pine trees than the Grid 😄 Thanks!


Upvote
2

Downvote

Reply

Award

Share

DrunkMonk686
•
3d ago
What about you PC specs? And how many fps you get?


Upvote
1

Downvote

Reply

Award

Share

u/haithegreat avatar
haithegreat
OP
•
3d ago
Thanks for asking! I'm currently getting around 60 FPS on Epic, 90 FPS on High and 120 FPS on Medium at 1080p, using a Ryzen 5 7600 and RX 6900 XT.

The trailer was rendered offline at 4K, though, so it's not representative of actual gameplay. Still got plenty of optimization work ahead of me! 😄


Upvote
0

Downvote

Reply

Award

Share

prois99
•
3d ago
Amazing job. Was this vibe coded (it is ok if yes, I just wonder about AI limits in the area)? If not, what are some core concepts you would recommend for me to study, to move in a similar direction?


Upvote
1

Downvote

Reply

Award

Share

u/haithegreat avatar
haithegreat
OP
•
3d ago
Thanks for your thoughts, Claude Code helped me quite a bit throughout development (: It was especially useful for implementing systems and working through bugs and glitches.

I’d recommend starting with procedural terrain generation and hydraulic erosion. There’s a lot to learn by experimenting with these!


Upvote
1

Downvote

Reply

Award

Share

almostsweet
•
2d ago
I could tell, because early on in the video there are plants floating above the ground (right there 14 secs in). For whatever reason claude makes this mistake a lot. Astra doesn't. You can fix it by telling claude to go back and make sure plants are grounded, though.


Upvote
1

Downvote

Reply

Award

Share

u/haithegreat avatar
haithegreat
OP
•
2d ago
Good catch, you're right. Around 0:14 there are a few loose grass blades hanging in the air right in front of the camera. It's on my fix list now, thanks for pointing it out friend!


Upvote
1

Downvote

Reply

Award

Share

almostsweet
•
2d ago
np


Upvote
1

Downvote

Reply

Award

Share

Lollerstakes
•
2d ago
Which MCP are you using?


Upvote
1

Downvote

Reply

Award

Share

u/haithegreat avatar
haithegreat
OP
•
2d ago
Thanks! It’s built with Claude Code. UE 5.8 has an experimental built-in MCP server and I have it set up, but most of the work runs headless: C++, builds, editor Python scripts and automated game runs with screenshots.


Upvote
1

Downvote

Reply

Award

Share

u/airbnb avatar
u/airbnb
•
Ad

Hosting is the new hustling. Easily list your home on Airbnb and start thinking about what to do with the extra cash.
Sign Up
airbnb.com.au
Thumbnail image: Hosting is the new hustling. Easily list your home on Airbnb and start thinking about what to do with the extra cash.
u/troido avatar
troido
•
3d ago
Awesome!

Could you explain how the terrain and hydrology works? How do you determine where the drainage want to go? Is the elevation based on the distance from the rivers or on more factors? How did you do the cliffs?

Are you subdividing the world in nodes? Or simulating everything per square meter? If it's nodes, how are they ordered?


Upvote
1

Downvote

Reply

Award

Share

u/haithegreat avatar
haithegreat
OP
•
3d ago
Thanks so much! Terrain is generated using large-scale elevation patterns, while hydrology uses elevation and drainage flow to determine river paths. Smaller streams merge into larger rivers.

Cliffs are created through steep elevation transitions and terrain shaping. The world uses a grid-based node system for terrain data rather than simulating every square meter.


Upvote
2

Downvote

Reply

Award

Share

teppicymon
•
3d ago
I would love to take a walk through this - sign me up!


Upvote
1

Downvote

Reply

Award

Share

u/haithegreat avatar
haithegreat
OP
•
3d ago
Haha, would love to have you explore it 🙃 Hopefully I’ll have something playable to share soon.


Upvote
1

Downvote

Reply

Award

Share

u/Mightdestroyer avatar
Mightdestroyer
•
2d ago
Looks great! How did you tackle the transitions from one biome to another - say forest and meadows? I've been building something similar and can build nice biomes themselves, but struggle with transitioning smoothly.


Upvote
1

Downvote

Reply

Award

Share

u/haithegreat avatar
haithegreat
OP
•
2d ago
Thanks! I don’t use biome borders at all. Forest cover is a continuous 0–1 field (open land needs a cause: wetness, dry slopes, ridges), and trees are spawned with probability = cover, so density fades out gradually.

What sold it most was giving the edge its own layers: tall herbs, a shrub mantle and young pioneer trees where cover is around 0.5.