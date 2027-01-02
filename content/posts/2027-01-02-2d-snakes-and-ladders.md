---
layout: post
title: 2D Snakes and Ladders, and what AI takes from us
date: '2027-01-02T00:36:00Z'
author: Chris Oates
tags:
- python
- over-thinking
- snakes and ladders
- random
- programming
- problem solving
- hypothetical question
- maths
- modelling
- AI
modified_time: '2027-01-02T01:15:00.000+00:00'
---

I was watching the first episode of season 3 of "[Rings of Power](https://www.imdb.com/title/tt7631058)", and Durin the dwarf was playing some board game that looks kind of like chess, but on a board that looks like a mountain. 

And also there's dice involved?

[I'm sure the books go into great details about what this game is and how it's played.]

But it got me thinking about a board game where you roll two dice, and one moves you horizontally, the other vertically. I was imagining a board of concentric rings like what was shown in the show. But with that setup, as you move closer to the centre, you'd have less horizontal leeway.

Then I thought, well, what about just [Snakes and Ladders](https://en.wikipedia.org/wiki/Snakes_and_ladders)?

# New Rules

The basic idea is this - you roll two dice, one moves you horizontally (left-to-right), the other vertically (bottom-to-top). If you reach the edge of the board, you wrap around - e.g. if you're on square 9 and you roll 3 horizontal, you move 9→10→1→2

Otherwise, the usual rules apply: the goal is to land on square 100 (exactly), and if you land on a snake or a ladder you follow it up or down like normal.

In the original variation, I decided that the first dice roll is always the horizontal move and the second the vertical. In that case, winning the game is [largely down to luck](https://github.com/oatzy/question-nobody-asked/tree/main/snakes-and-ladders-2d#results) (like [regular snakes and ladders](https://en.wikipedia.org/wiki/Snakes_and_ladders#Mathematics_of_the_game) is). 

The average number of turns to win is 100.6, which is much higher than the 35.8 for the normal game.

The way this was worked out was with a [Monte Carlo simulation](https://en.wikipedia.org/wiki/Monte_Carlo_method) - same as I did in post from [16 years ago](/2011/01/29/snakes-and-ladders.html) (only this time, Claude wrote [the code](https://github.com/oatzy/question-nobody-asked/blob/main/snakes-and-ladders-2d/distribution.py)).

# Strategy

So let's add some strategy.

There are two things you can control:

1. which dice represents horizontal and which vertical [[ref](https://en.wikipedia.org/wiki/Monte_Carlo_method)]
2. the direction of movement; e.g. left-to-right or right-to-left [[ref](https://github.com/oatzy/question-nobody-asked/tree/main/snakes-and-ladders-2d#variant-choose-direction-too)]

I challenged Claude to come up with an optimal strategy, and what it came up with was the “[launch zone rule](https://github.com/oatzy/question-nobody-asked/tree/main/snakes-and-ladders-2d#the-launch-zone-rule)”. 

Basically, the ‘launch zone’ is the area around square 100, where one roll can end the game. The strategy is to pick the rolls that will either win or land you in the launch zone. Outside of that, it doesn’t matter what you pick.

Applying the strategy, the [expected number of rolls](https://github.com/oatzy/question-nobody-asked/tree/main/snakes-and-ladders-2d#variant-choose-direction-too) to win is 37.7 with just (1), 21.7 with just (2), and 10.8 with both.

In a [two player](https://github.com/oatzy/question-nobody-asked/tree/main/snakes-and-ladders-2d#two-players) game, player 1 has a 52.7% chance of winning, which is slightly higher than the 50.9% for standard snakes and ladders.

The code is available [here](https://github.com/oatzy/question-nobody-asked/tree/main/snakes-and-ladders-2d). The [README](https://github.com/oatzy/question-nobody-asked/blob/main/snakes-and-ladders-2d/README.md) gives the full details and results; it's essentially what this post would look like [if Claude wrote it](/about/#ai-disclosure). [Make of that what you will.]

# But At What Cost?

A decade ago, I could spent days thinking about and idea like this, and tinkering about with code before I got an answer. Maybe I would have learned some new stuff along the way. 

With Claude, I burned through the idea in about 20 minutes.

Is that good?

But also consider that Claude did its thing in 20 mins, then it took me over a month to find the time to write this blog about it; never mind if I’d written all the code myself, as well. Maybe without AI, the whole idea would have been dropped as not worth the time/effort.

Because the thing about this 2D snakes and ladders question (and a lot of questions on this blog) is that the result isn't really useful. And if I’m being honest, it's barely that interesting. Maybe enough to inspire a passing 'huh'.

I'm not sure how I feel about all this.

It’s also interesting to compare my own snakes and ladders [code from 16 years ago](https://github.com/oatzy/question-nobody-asked/blob/main/snakes-and-ladders/Snakes-and-Ladders.py) to what [Claude generated](https://github.com/oatzy/question-nobody-asked/blob/main/snakes-and-ladders-2d/snakes_ladders_2d.py). Claude’s is unambiguously better. And it raises the question - if I’d had AI back then, would my coding have ever gotten better? And would it have mattered, if AI ends up writing all the code anyway?

Chris.

[*”Oh, hey, how’s that existential crisis going?”*]