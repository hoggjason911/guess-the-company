# Guess the company

An experiment: how do daily games like Wordle and Krillion work, and can I build one?

You get a clue and four names. Pick the famous brand before 30 seconds run out. There are five brands a day, a score out of 500, and a result to copy for friends.

![Guess the company, with a chihuahua in a red collar](link-picture.png)

## Play it

[Play it in your browser](https://hoggjason911.github.io/guess-the-company/). There's nothing to install.

## How it copies the daily games

| What they do | How it works here |
|---|---|
| Everyone gets the same puzzle each day | The page counts the days since 24 December 2026 and uses that number to choose the five brands |
| A new puzzle at midnight | The date comes from the player's own device, so nothing has to run overnight |
| One go a day | The day's score is kept in the player's browser |
| A result to share | The score copies as a row of coloured squares, with no answers in it |
| No server | The whole game is one web page, so it costs nothing to run |

## What changed along the way

1. The first version showed a company's share price as a line with no name. It looked interesting, but it didn't help anyone guess.
2. The second used sharemarket companies and typed answers. It was too hard.
3. This one uses brands people know, clues about things they've seen or used, and four names to pick from.
4. The look went from plain black and white, to a yellow page with a box character, to a dog.

## What it can't do yet

- There are 20 brands, so the same five come round every four days.
- There's no world leaderboard. That would need a small database.
- It has been tested with simulated rounds, not yet with lots of real players.

## Add more brands

Add them to `companies.py` in fives, because each five is one day. Then run `python3 build.py`, which rebuilds `index.html`. It stops if a clue contains one of the names, or if a brand is missing clues.

Clues are written from each brand's Wikipedia page, which the game links to. None of the brands has anything to do with this game. Built with Claude.

## The dog

The dog is Bella. The [picture](https://commons.wikimedia.org/wiki/File:Chihuahua_dog_for_a_collage.png) is by Lui839247 on Wikimedia Commons, under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.en). I cropped it and added a white edge, so `dog.webp`, `dog-head.webp`, `dog-icon.png` and `link-picture.png` are shared under the same licence.
