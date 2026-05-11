# Post-Nuclear Oregon Trail

A post-apocalyptic text adventure inspired by the classic Oregon Trail, set in the year 2030. Nuclear war has devastated civilization, and a deadly radiation front is slowly sweeping across the continent. You and your party must reach **Roseburg, Oregon**, a location rumored to be safe from the radiation winds.  Race against time, survive the trail, endure hardships and overcome mutants, raiders and other Weird Things in the wasteland.

---

## About

You load up a station wagon, hire some companions, stock up at Matt's General Store, and head west from Independence, Missouri. Along the way you'll ford irradiated rivers, survive ambushes by raiders and mutants, nurse your party through typhoid and dysentery, and make hard decisions about pace, rations, and who gets the last medikit.

The radiation is always behind you. It doesn't stop.

---

## Features

- Mechanically similar to the classic Oregon Trail game, using the same locations and distances and themes as the original
- Dynamic weather
- River crossings with multiple options for traversal (ford, caulk the wagon, find a bridge, hire a ferry, etc.)
- Hunting for food (extremely simplified; somewhat limited by the scope of the Python script)
- Random events: sickness, accidents, kidnappings, ambushes, breakdowns
- A full journal system that logs events as they happen
- Disc golf!
- Pogs (with gambling)!
- Cat ownership!
- Homemade ASCII animations!

---

## Vocations

At the start of the game you choose a vocation, which shapes your playstyle:

| Vocation | Playstyle |
|---|---|
| **Pogkeeper** | Starts with a full pog collection and slammer; advantage in pog gambling |
| **Farmer** | Better food management and rationing efficiency |
| **Mechanic** | Reduced breakdown frequency; better at wagon repairs |
| **Scavenger** | Finds more supplies during random events |
| **Raider** | Starts with weapons and ammo; *Raider's Ethos* passive ability |

---

## The Trail

```
        Independence, MO
                |
            (102 miles)
                |
        Kansas River Crossing
                |
            (83 miles)
                |
        Big Blue River Crossing
                |
            (119 miles)
                |
          Fort Kearney
                |
            (250 miles)
                |
          Chimney Rock
                |
            (86 miles)
                |
            Fort Laramie
                |
            (190 miles)
                |
         Independence Rock
                |
            (102 miles)
                |
            South Pass
            /       \
    (57 miles)  (125 miles)
        |            |
    Green River  Fort Bridger
        |            |
    (144 miles) (162 miles)
           \       /
          Soda Springs
              |
          (57 miles)
              |
          Fort Hall
              |
          (182 miles)
              |
     Snake River Crossing
              |
          (114 miles)
              |
          Fort Boise
              |
          (160 miles)
              |
          Blue Mountains
           /          \
    (55 miles)         /
        |        (125 miles)
Fort Walla Walla     /
        |           /
    (120 miles)    /
         \        /
         The Dalles
        /          \
    (100 miles) Columbia River
Barlow Trail Road (86 miles)
        |            |
        |         Portland
    (100 miles)     /
         \    (50 miles)
          \      /
    Willamette Valley
            |
        (250 miles)
            |
         Roseburg
```

---

## Setup

Requires Python 3.x. No external dependencies.

```bash
python main.py
```

Run it in a terminal that supports ANSI color codes. Windows users may need to use Windows Terminal rather than the legacy Command Prompt.

---

## Party & Death

You lead a party of five: yourself and four companions. Your companions can die, get sick, get lost, or be kidnapped. Once all four companions are gone, *you* are at risk, and certain fates (kidnapping, getting lost) mean an immediate game over.

---

## Status

The core trail loop, river crossings, hunting, sickness, and random events are mostly functional. Trading, some vocation bonuses, and the endgame (the battle for Roseburg) are still being built out.  Requires a lot of playtesting to balance out the threat of the radiation winds and many other aspects.
