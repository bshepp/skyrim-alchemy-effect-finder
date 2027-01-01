# Nexus mod page copy

Prepared 2026-08-26 for the Skyrim Special Edition → Utilities category,
posted from the `ohnomomo` account. Revised 2026-09-10 for 1.2.0 (four
packs, new SHA-256, release link as the always-available download). The summary is the short form; the
description is the long form in Nexus BBCode. Checksum and release link
updated 2027-01-01 for 1.2.1, to go live with that upload. Update the SHA-256 whenever
the exe is rebuilt.

If the upload form asks about AI-generated content, answer honestly: yes -
AI-assisted code and AI-drawn icon art, human-directed and verified (also
disclosed in the description's Credits and the repo README).

Screenshots: upload in the numbered order in `docs/screenshots/` -
Discovery Plan leads (it becomes the page thumbnail), then Best Potions,
Discovery Tracker, Effect Finder, and the header strip.

## Name

Alembic - Skyrim Alchemy Effect Finder

## Summary (short form)

The live field has a 250-character cap; this version fits (~225).

Reads your save and shows what to brew: every combo for any effect,
undiscovered ingredient effects, the fewest brews to learn them all, and
your most valuable potions. Auto-detects CACO. Runs locally, never touches
your save.

## Description (BBCode)

History: a dated status block sat at the top of the live description from
2026-09-02 (file review pending, GitHub as mirror, CACO verified on the
mod-packs branch) until 2026-09-03, when the review cleared (approved by
Nexus support, ticket 261429) and v1.1.0 shipped. The block is retired;
mod support is now a regular description section below.

```
[size=4][b]Your alchemy table already knows what you should brew. Now you can too.[/b][/size]

Pick a save, click Load, and the app reads your ingredient inventory and - the part nothing else does - [b]which of each ingredient's four effects you have already discovered in your game[/b], straight from the save file. No spreadsheets, no manual ticking, no wiki tab.

[size=3][b]What you get[/b][/size]

[list]
[*][b]Effect Finder[/b] - pick any effect (Paralysis, Fortify Enchanting, whatever you're farming) and see every 2- or 3-ingredient combination that produces it, filtered to what you're actually carrying if you want.
[*][b]Discovery Tracker[/b] - every ingredient in your game (180 vanilla + DLC + free Creations + Plague of the Dead's Mort Flesh, or your mod's full set when a dataset pack is active), showing exactly which effect slots you've discovered and which are still ???. Editable by hand if you want to plan ahead.
[*][b]Discovery Plan[/b] - the clever one: the [i]fewest brews[/i] that will discover [i]every effect[/i] reachable from the ingredients in your bag. Brew down the list at any alchemy table and watch the ??? disappear.
[*][b]Best Potions[/b] - every potion you can craft right now, ranked by how many effects it merges. More merged effects = more gold and more alchemy XP. This is the "what do I brew to level up and get rich" button.
[/list]

[size=3][b]Mod support[/b][/size]

The app reads your save's load order and switches its ingredient dataset to match, automatically. Four packs ship in the box, every one verified by loading a real save and checking every ingredient round-trips through the parser:

[list]
[*][b]Complete Alchemy and Cooking Overhaul (CACO)[/b] - full support for the rebuilt ingredient table: 358 ingredients with CACO's own effects, extracted from CACO 3.0.1's plugin files and verified live against a real 240-plugin load order.
[*][b]Beyond Skyrim: Bruma[/b] - new in 1.2: 125 Cyrodiil ingredients (the shared Beyond Skyrim library plus Bruma's local flora) with 21 effects new to Skyrim alchemy. Vanilla and CACO behaviour unchanged.
[*][b]Apothecary - An Alchemy Overhaul[/b] - new in 1.2: 71 vanilla ingredients take Apothecary's remapped effects, plus 5 new effects (Become Ethereal, Fortify Alchemy, Fortify Speed, Muffle, Water Walking) and the extra Salt Pile the mod adds. Takes precedence over vanilla whenever Apothecary.esp is loaded.
[*][b]The Cause[/b] - Bloodgrass, Harrada, and Spiddal Stick from beyond the Oblivion gates.
[/list]

Nothing to configure - load a save with the mod's plugin active and the pack switches on (a note next to the mode badge shows what's active). Playing vanilla? Nothing changes. Both 1.2 packs were requested right here in the comments - ingredient mods you'd like supported next are exactly what this section is for.

[size=3][b]How to use it[/b][/size]

Download the zip, unzip it anywhere, and run [b]SkyrimAlchemyEffectFinder.exe[/b] inside the Alembic folder - it opens in your browser (it's a tiny local web app). Your newest save is pre-selected - click Load and go. When you've played more, hit Reload for fresh numbers.

[size=3][b]Safe by construction[/b][/size]

[list]
[*][b]Read-only.[/b] It opens your save, reads it, and never writes a byte. It cannot corrupt a save - it doesn't have the code to write one. That's checkable, not marketing: the source contains exactly one call that touches a save file (a read), and the app's only file-write is its own settings file in its own folder.
[*][b]Local-only.[/b] Serves only your own machine (127.0.0.1). No internet, no accounts, no telemetry - nothing leaves your PC.
[*][b]Open source (MIT).[/b] Full source at [url=https://github.com/bshepp/skyrim-alchemy-effect-finder]github.com/bshepp/skyrim-alchemy-effect-finder[/url] - read it, build it yourself with one script, or grab the identical zip from the [url=https://github.com/bshepp/skyrim-alchemy-effect-finder/releases/tag/v1.2.1]GitHub release[/url] (the same file, always available even while the Nexus copy is in review).
[*]SHA-256 of the download (Alembic-1.2.1.zip): [code]7b785a863f31f85fd555c2eee17d10b9ec48db0017b615eb2a17c97815346446[/code]
[/list]

[b]About antivirus warnings:[/b] since 1.0.1 the app ships as a plain folder rather than a single self-extracting exe, specifically because self-extracting Python apps are what antivirus heuristics flag (Windows Defender scans the folder build clean). If your scanner still complains: the source is public, the build script is in the repo, and the checksum above lets you verify the download. Or run it from source with Python - the README shows how.

[size=3][b]Requirements and limits[/b][/size]

[list]
[*]Skyrim Special Edition, current Steam release (save format 12). Covers vanilla + Dawnguard, Hearthfire, Dragonborn + the free Creations (Fishing, Survival Mode, Saints & Seducers, Rare Curios) + Plague of the Dead's Mort Flesh.
[*]Mod ingredients via dataset packs - CACO, Beyond Skyrim: Bruma, Apothecary and The Cause ship in the box (see Mod support above). Mods without a pack yet (and other paid Creations) show up in an "unknown ingredients" notice instead of breaking anything.
[*]Not supported yet: Legendary Edition, VR, GOG. If a save can't be read at all, the app tells you why and drops to manual mode - every feature still works, you just enter counts yourself.
[*]No plugin, no SKSE, no load order impact - it's a separate program, not a mod in your game.
[/list]

[size=3][b]Credits[/b][/size]

Inspired by cguebert's SkyrimAlchemyHelper, which served this niche for years before the game outgrew it - Alembic is an independent tool, written from scratch, sharing no code with it. Ingredient data built from UESP's documentation. Bug reports are welcome in the comments, but [url=https://github.com/bshepp/skyrim-alchemy-effect-finder/issues]GitHub Issues[/url] get seen fastest - a save file that fails to parse is the most useful bug report of all.

Built in collaboration with Claude (Anthropic's AI assistant) under human direction, stated openly: the AI wrote most of the code and drew the icon; the human set the requirements, verified the save parsing against real saves and the in-game alchemy menu, and tested everything you see in the screenshots. The commit history carries co-author trailers.
```

## File upload form - v1.1.0

File name: Alembic 1.1.0. File version: 1.1.0. Description field (as drafted; the 255-char limit forced the shorter
text below, which is what went live and which the 1.2.0 upload inherited
until corrected 2026-09-16):

```
Unzip anywhere, run SkyrimAlchemyEffectFinder.exe - opens in your browser. Read-only, no plugins. New in 1.1.0: auto mod support (CACO's full 358 ingredients + The Cause) and save-parser fixes. Checksum and source on GitHub - see description.
```

Drafted version:

```
Dataset packs: the app now reads your save's load order and activates mod support automatically - Complete Alchemy and Cooking Overhaul (full 358-ingredient table, verified live against CACO 3.0.1) and The Cause ship in the box. Save parsing got three real fixes: saves where the character has arrows lodged in their body, saves carrying an item with many properties at once (worn + hotkeyed + tempered + renamed + player-enchanted gear), and one undocumented data entry - all found by soak-testing a 546-save archive, which now parses 546/546. Also new: a brew counter on the Discovery Plan tab, and plan lines group their newly-discovered effects by ingredient. Vanilla saves behave exactly as before.
```

## Credits field

The form turned out to be plain text (no BBCode/URLs); the version actually
posted is the plain rendering of the below, names only - findable by anyone
who cares to look them up.

### As drafted (BBCode)

```
[b]Inspiration[/b] - alchemy helpers are a Skyrim tradition. Alembic is an independent tool, written entirely from scratch (MIT, open source); it contains no code, assets, or data from any project below. They are credited as inspiration, nothing more:

[list]
[*][url=https://www.nexusmods.com/skyrim/mods/70171]Skyrim Alchemy Helper[/url] by cguebert - the tool that inspired this one: it read discovered effects straight from the save file years before anything else did.
[*]The wider family of ideas across fifteen years: [url=https://www.nexusmods.com/skyrim/mods/76]Alchemy Assistant[/url], [url=https://www.nexusmods.com/skyrim/mods/710]Alchemy Helper[/url], [url=https://www.nexusmods.com/skyrim/mods/59711]Alchemy Ingredient Helper[/url], [url=https://www.nexusmods.com/skyrimspecialedition/mods/11498]ReAlchemy[/url], and [url=https://www.nexusmods.com/skyrimspecialedition/mods/115779]Alchemy helper[/url]. Every one of them proved people want this.
[/list]

[b]References[/b]

[list]
[*][url=https://en.uesp.net/wiki/Skyrim:Ingredients]UESP[/url] - the ingredient, effect, and save-format documentation this tool is built on. The quiet backbone of everything Elder Scrolls.
[*][url=https://github.com/mdfairch/FallrimTools]FallrimTools / ReSaver[/url] (Apache-2.0) - read as a save-format reference while writing the parser. No code copied from it or from any project above; Alembic is written fresh and MIT-licensed.
[/list]

[b]AI[/b] - built in collaboration with Claude (Anthropic's AI assistant) under human direction: Claude wrote most of the code (test-first) and drew the flask icon; the human set the requirements, supplied and verified the in-game ground truth against real saves, and tested everything. Stated here because it should be.
```
