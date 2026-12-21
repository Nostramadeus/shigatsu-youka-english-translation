# Shigatsu Youka (死月妖花～四月八日～) English translation

**Contact:** [afrotankrob@gmail.com](mailto:afrotankrob@gmail.com)

![Translation status](status.svg)

> [!NOTE]
> ## 🆕 Update 2026-12-17: the scroll-up log is fixed
> The Text Log could show only a few lines and then blank space, or miss the newest lines. That was our patch, not the
> game. Also: **the mouse wheel opens the original quick log again**, and the **Up arrow** opens the full Text Log.
> Letters in both logs are spaced wide, as in the original. Unzip over the old patch; saves keep working.
> Thanks to the player who reported it.

**Known Japanese leftovers (on purpose).** Some original artwork remains: the original cropped reference previews, Japanese flashing red background text, title logos, a handwritten signature, unsolved puzzle pieces of the report puzzles that carry no extra writing (their solved page is in English; the 18 sheets with a handwritten note over the page are translated), and narrow edge-on or unreadable incidental art. The previews and red backgrounds retain the original game's artwork and atmosphere; readable reference documents are translated separately. In one screen, a "Gimmick" header such as 移動 (move) also stays Japanese because the game uses that text as file names; Help explains the mechanic in English. These exceptions are not evidence that every unmodified image is textless.

**Played through in English.** Every line was checked against the Japanese by a second AI pass, and a player has finished the whole game in English, reporting bugs along the way that went into the patches. Anything that reads oddly, open an issue with a screenshot.

## Play it in English: 3 steps

1. **Get the free Japanese game** (v2.0.0.4) from the author: https://www.freem.ne.jp/win/game/19917 . Unzip it anywhere.
2. **Download the newest patch zip** from https://github.com/Nostramadeus/shigatsu-youka-english-translation/releases/latest .
   Unzip EVERYTHING in it into the game folder, next to `死月妖花～四月八日～.exe`. Overwrite when asked.
3. **Start the exe.** That is it. No game file is modified; the engine loads the loose English files.

> [!WARNING]
> ### 🛠️ Common issue: "Install the game again", a black screen, or a garbled exe name
> This happens when Windows is not set to Japanese for older programs. The game then cannot open files with
> Japanese names, and most patch files have Japanese names.
>
> **✅ Fix that worked for a player: [Locale Emulator](https://github.com/xupefei/Locale-Emulator).** Install it,
> then right-click the game exe > Locale Emulator > Run in Japanese. No restart needed.
> - **Exe name garbled after unzipping** (something like `ÄÇîÄùdë...`)? Rename it to `game.exe` first. That is fine.
> - Renaming alone is not enough: the Japanese game starts, but the patch cannot load, so you get a black screen.
> - Other option: set Windows' system locale to Japanese (Settings > Time & language > Language & region >
>   Administrative language settings > Change system locale), restart, then unzip the game again. One player said
>   this did not help them, so try Locale Emulator first.
> - **"Checksum error" while unzipping the patch?** Download the zip again. The zip on GitHub tests clean.

> [!IMPORTANT]
> ### ⚖️ Points: English gives you about twice as many as Japanese
> The game pays points for the characters you read. English needs about **2.3 times** as many characters as Japanese
> for the same scene, so you earn far more points than a Japanese player does.
>
> The author meant points to run short: the in-game guide says you will probably not be able to unlock every
> point-spending reference as you play, and suggests comparing notes with other players who unlocked different ones.
>
> I left the points as they are on purpose. A single-player game should not need other players to show you all of
> its content, and in English there are few people to compare notes with.
>
> **Nothing is locked for good.** With or without the add-on you can open every point-locked reference in the end.
> The add-on only changes when.
>
> **Want the Japanese pace?** Use the optional add-on right below.

### Optional add-on: Japanese points pace

The patch zip has a folder `OPTIONAL - Japanese points pace`. It brings the points back to about the Japanese pace,
with nothing to count or write down.

1. Copy the `データベース` folder that is inside it into the game folder (next to the exe). Choose "Replace" for `編.tsv`.
2. Start the game. From then on each arc pays about what it pays in Japanese.

- Saves keep working. Points you already have stay.
- Copy it again after every patch update: a new patch puts the normal file back. To undo, unzip the patch again.
- It changes only the 8 per-arc point multipliers in `編.tsv`. No game script is touched.

**Spoilers without the add-on: probably fine.** Letter references only appear once you reach their scene, and report
references and side tales unlock in a fixed order as you finish letters and reports, so the story still limits all of
them. With English points you can afford every letter as soon as it appears, so you reach more report references and
side tales, earlier, than a Japanese player usually would.
How much that matters: one player read every reference as soon as it unlocked, with the English patch, finished the
game and enjoyed it, and never mentioned being spoiled or learning things in the wrong order (we did not ask directly).
Our own read of the texts found that some report references touch on things the main story explains later. If you want
to be extra careful, use the add-on, or leave report references for later.

<details>
<summary><b>Spoilers (titles and arcs only): when each report reference and side tale is safe to read (click to open)</b></summary>

From our own read of each text against the main story; a cautious estimate, not the author's word. "Arc 6" means: after you finish that arc.

**Report references**

| No. | Title | Safe to read after |
|---:|---|---|
| 1 | Orders to Analyze Droga | Arc 6 (True Jusatsu) |
| 2 | Arata Settlement Survey Findings | Arc 6 (True Jusatsu) |
| 3 | Comparison of Methods of Use | Arc 6 (True Jusatsu) |
| 4 | Test Report on Droga Administration Experiments | Arc 6 (True Jusatsu) |
| 5 | Side Effects of Droga | Arc 6 (True Jusatsu) |
| 6 | Experiments in Creating Precognitives | Arc 6 (True Jusatsu) |
| 7 | Conditions for Creating Precognitives | Arc 6 (True Jusatsu) |
| 8 | Trauma in the Second Generation | Arc 6 (True Jusatsu) |
| 9 | Constituents of Droga | Arc 6 (True Jusatsu) |
| 10 | On the Native Habitat of the Arata Cherry | Arc 6 (True Jusatsu) |
| 11 | Extending the Generations | Arc 6 (True Jusatsu) |
| 12 | Change in Research Policy | Arc 6 (True Jusatsu) |
| 13 | Post-Mortem of the Third Generation | Arc 6 (True Jusatsu) |
| 14 | Old Records and the Green-Eye Curse-Killing | Arc 6 (True Jusatsu) |
| 15 | Past Events in the Arata Settlement | Arc 8 (Eden no Sakura) |
| 16 | The Arata Incident | Arc 6 (True Jusatsu) |
| 17 | The Descent of the Goddess | Arc 6 (True Jusatsu) |
| 18 | The Goddess Verde | Arc 6 (True Jusatsu) |
| 19 | Fourth Generation Experiments | Arc 6 (True Jusatsu) |
| 20 | A Study of Arata Cherry Propagation | Arc 6 (True Jusatsu) |
| 21 | Methods of Suppressing the Urge to Kill | Arc 6 (True Jusatsu) |
| 22 | Treating the Curse-Killing | Arc 6 (True Jusatsu) |
| 23 | The Role of the Spores | Arc 6 (True Jusatsu) |
| 24 | How the Eyes Turn Green | Arc 6 (True Jusatsu) |
| 25 | The Fourth Generation | Arc 6 (True Jusatsu) |
| 26 | Three Characteristics | Arc 8 (Eden no Sakura) |
| 27 | The Purpose of Falsificacao | Arc 6 (True Jusatsu) |
| 28 | External Release of the Reports | Arc 6 (True Jusatsu) |

**Side tales**

| No. | Title | Safe to read after |
|---:|---|---|
| 1 | The Life of an Accomplished Woman: The Dream | any time |
| 2 | The Life of an Accomplished Woman: The Meeting | Arc 1 (Jusatsu) |
| 3 | The Life of an Accomplished Woman: Farewell | Arc 2 (Meicho) |
| 4 | The Life of an Accomplished Woman: A Heavy Heart | Arc 2 (Meicho) |
| 5 | The Life of an Accomplished Woman: A Light Heart | Arc 2 (Meicho) |
| 6 | The Life of an Accomplished Woman: The Current | Arc 2 (Meicho) |
| 7 | The Life of an Accomplished Woman: Longing | Arc 2 (Meicho) |
| 8 | The Life of an Accomplished Woman: A Pipe Dream | Arc 2 (Meicho) |
| 9 | The Life of an Accomplished Woman: Resolve | Arc 2 (Meicho) |
| 10 | The Life of an Accomplished Woman: Her True Face | Arc 2 (Meicho) |
| 11 | The Life of an Accomplished Woman: Full-Fledged | Arc 3 (Wabigoto) |
| 12 | The Life of an Accomplished Woman: The Mission | Arc 4 (Shigatsu) |
| 13 | The Life of an Accomplished Woman: Suspicion | Arc 6 (True Jusatsu) |
| 14 | The Life of an Accomplished Woman: The Secret | Arc 6 (True Jusatsu) |
| 15 | The Life of an Accomplished Woman: The Threat | Arc 6 (True Jusatsu) |
| 16 | The Life of an Accomplished Woman: Accepting Contradiction | Arc 6 (True Jusatsu) |
| 17 | The Life of an Accomplished Woman: The Tide of the Times | Arc 6 (True Jusatsu) |
| 18 | The Life of an Accomplished Woman: The Conditions | Arc 6 (True Jusatsu) |
| 19 | The Life of an Accomplished Woman: Anxiety and Hope | Arc 6 (True Jusatsu) |
| 20 | The Life of an Accomplished Woman: 6 Years | Arc 6 (True Jusatsu) |
| 21 | The Life of an Accomplished Woman: The Truth | Arc 6 (True Jusatsu) |
| 22 | The Life of an Accomplished Woman: The Finishing Touch | Arc 8 (Eden no Sakura) |
| 23 | The Life of an Accomplished Woman: The Dream's End | Arc 8 (Eden no Sakura) |
| 24 | The Life of an Accomplished Woman: His Wish | Arc 8 (Eden no Sakura) |
| 25 | The One Who Learned Everything | Arc 9 (Eigo Kaiki) |

</details>

Good to know:
- **Boxes instead of letters?** Set Windows' system locale to Japanese (or run the exe through Locale Emulator) and add the Japanese language pack.
- **An optional timed encyclopedia screamer exists.** `README-ABOUT-JUMPSCARES.txt` explains its trigger and the game's own switch. That switch is not a promise that all later sudden pictures or loud sounds are disabled.
- **Do not use the game's own full-screen button** (second button on the toolbar). It resizes every other window. Use Magpie instead: `README-BEFORE-PLAYING.txt` in the zip explains it.
- **Reading back old lines.** Scroll the mouse wheel up: recent lines step back inside the text box, one per notch
  (the game's own quick log); scroll down past the newest line to return. For a full page, press the Up arrow key or the
  log button; at its bottom, one more notch down closes it.
- **Do not look the game up online.** Store pages and wikis spoil its length and structure in the first paragraph.
- **Updating the patch:** unzip the new one over the old. Saves keep working.
- **Japanese text left somewhere?** Screenshot it (Win+Shift+S) and open an issue here.
- **A year or a number looks wrong?** It may be in the original too. See "Not sure" right below.
- **An encyclopedia entry turns into unreadable characters?** The Japanese game does that too. See "Not sure: encyclopedia entries that turn unreadable" below.

## Not sure: numbers that do not add up in the original

In a few places the Japanese game itself prints a year or a number that does not agree with the rest of the story:
a year in the narration that differs from the date shown above the scene, and a document whose year differs from what other notes say.

We do not know whether these are slips by the author or on purpose. A mystery game may do this deliberately.
So **the English copies the Japanese exactly in these places and corrects nothing.** If a date looks off to you, check the list below before
reporting it. Anything not on the list is welcome as an issue.

<details>
<summary><b>Spoilers: the exact places (click to open)</b></summary>

| Where | What the game prints | Why it looks off |
|---|---|---|
| Wabigoto Arc [Apology], scenario "Two Years Later" (date above the scene: Shiyo 790-04-06) | The narration opens with "Shiyo 800, April" and says Eiichiro's third-year memorial is coming up. | The scene's own date is 790. A third-year memorial falls two years after a death, and the story puts that death in Shiyo 788. So 790 is expected. The Japanese prints 祀耀800年. |
| Wabigoto Arc [Apology], scenario "Seeing Off" (date above the scene: Shiyo 790-05-01) | The narration opens with "Shiyo 800, May 1". Later the same scenario says ten years pass and gives "Shiyo 800, April 7". | The first date would have to be 790. The Japanese prints 祀耀800年 both times. Patches up to 2026-11-06 printed 790 here; later patches print 800 like the original. |
| A death certificate among the reference documents | The year 790. | Other notes in the game give 788 for the same death. |

Not on this list because they are consistent: the encyclopedia entries that speak of a thirteenth-year memorial in Shiyo 800
(a thirteenth-year memorial falls twelve years after a death: 788 + 12 = 800).

</details>

## Not sure: encyclopedia entries that turn unreadable

In the Japanese game, six entries on the People tab of the encyclopedia turn into unreadable characters partway through
(one of them from the start).

We do not know for certain whether the author meant this. But the game seems to use unreadable text on purpose in other places,
and the game's own guide character says unreadable items can appear in the encyclopedia.
So **the English shows these entries exactly like the original**: the readable part in English, then the same unreadable characters.
Patch-2026-12-04 showed clean English in all six; earlier patches in four of them.
This is not a broken install. If an entry turns unreadable for you, check the list below before reporting it.
The decoded text is also in `README-UNGARBLED-ENCYCLOPEDIA-TEXT.txt` in the patch zip.

Spoilers: one fold per entry, in the order of the game's arcs. Open an entry only after you have read the scenario named on it.

<details>
<summary><b>Erina Goto: Jusatsu Arc [Killing by Curse], "Infection"</b></summary>

**Where the readable part stops:** in the middle of a name: "...slashed by someone, Natsumi Kogo" (古郡なつ); only the closing full stop is readable after it

**The whole entry, decoded into English:** When Natsumi Kogori's neck is slashed by someone, there is a description that reads as though an intuition like Natsumi Kogori's has come to her.

</details>

<details>
<summary><b>Natsumi Kogori: Jusatsu Arc [Killing by Curse], "Infection"</b></summary>

**Where the readable part stops:** after "...but, with nothing she can do" (なすすべなく)

**The whole entry, decoded into English:** On Erina Goto's advice she makes a false telephone call to Haruka Niimura. That is not because she cannot trust Haruka Niimura but because she trusts Erina Goto, and she has not thrown away her faith in Haruka Niimura. Immediately afterward, though, she senses danger from a strange figure that appears out of nowhere, and is beheaded with nothing she can do.

</details>

<details>
<summary><b>Haruka Niimura: Meicho Arc [Clear Sign], "Dream Racing to the Past" (New Route)</b></summary>

**Where the readable part stops:** in the middle of a word: "...Natsumi Kogori Dro" (古郡なつみがドロー)

**The whole entry, decoded into English:** On the night of the day Natsumi Kogori moves into the Niimura house, she is told that Natsumi Kogori has found a drug called Droga. Immediately afterward a loud sound and a caller in the middle of the night turn her fate around once again.

</details>

<details>
<summary><b>Eiichiro Niimura: Wabigoto Arc [Apology], "Cracks"</b></summary>

**Where the readable part stops:** after "...died. At that moment, from somewhere, a roar" (どこからか轟音が)

**The whole entry, decoded into English:** He climbed a tree to get the balloon Natsumi Kogori had let fly, and fell. He twisted his body because Natsumi Kogori was about to be caught beneath him, but unluckily that caused his neck to be pierced by a fence, and he died. One view also holds that at that moment a roar rang out from somewhere, which startled him and made his hand slip.

</details>

<details>
<summary><b>Sakura Niimura: Shigatsu Arc [Death Month], "I Came to See You."</b></summary>

**Where the readable part stops:** nothing is readable; the entry is unreadable from its first character. Note: The decoded text is a near-copy of her entry just before it.

**The whole entry, decoded into English:** Just before the Megasawa City affair, she met Mifuyu Niimura and was asked whether those who had bullied Haruka Niimura could be killed, but she admonished her that it was impermissible in every way and did not take it on. Yet according to Mifuyu Niimura, a few days later the items that made the Megasawa City case possible arrived from Sakura Niimura. In the end no killing happened in the Shigatsu Arc route, but Mifuyu Niimura confessed it to Erika Niimura. Mifuyu Niimura's view is that Sakura Niimura apparently overheard that confession and killed herself out of guilt.

</details>

<details>
<summary><b>Erina Goto: Shigatsu Arc [Death Month], "I Came to See You."</b></summary>

**Where the readable part stops:** after its first line: "...who should be dead, a divine messenger" (死んだはずの新村サクラが神使)

**The unreadable part:** After its readable first line, the unreadable part is a cut-off copy of the start of Sakura Niimura's unreadable entry from the same scenario. Nothing of Erina's own text is in it.

</details>

A few characters are lost in the original data; the English fills them from context.

## Bugs of the original game that the patch fixes

The Japanese game has a few small bugs of its own. Where one of them can spoil the story or hide progress, the English patch fixes it
instead of copying it. Everything else behaves exactly like the original.

<details>
<summary><b>Spoilers (arc and scenario names): what was fixed, and how to see it in the original (click to open)</b></summary>

**1. A hidden route could open too early** (fixed in patch-2026-11-18; reported in issue #8)

What the original does: the game remembers "which scenario is selected" in one place, and loading a save does not restore it.
For a normal scenario the game corrects it right after loading. For a hidden route (裏ルート) it does not. If a save made inside a
hidden route is loaded after the mouse has rested on another scenario on the map, the game finishes the route believing it belongs
to that other scenario, and marks that scenario's hidden route as "Played" (プレイ済み).

Steps in the unpatched Japanese game (Jusatsu Arc [Killing by Curse]):

1. Finish "Proof" (証明). The notice for the hidden route of "Self-Blame" (自責) appears.
2. Open the hidden route (裏ルート) of "Self-Blame" (自責).
3. Inside the hidden route, save: a quick save (クイックセーブ, right-click the save icon) or a numbered slot.
4. Use "Break off" (中断) to go back to the map.
5. Rest the mouse on "Proof" (証明) so that its summary panel (あらすじ) shows.
6. Load the save from step 3 and read the hidden route to the end.

Result: the hidden route of "Self-Blame" says "Status: Broken off" (状態：中断), and the hidden route of "Proof" says
"Status: Played" (状態：プレイ済み) and can be opened, although "Rubbing the Wrong Way" (逆撫で) in the Wabigoto Arc [Apology] has not
been read. That route gives away a twist of the arc. If the mouse rests on a scenario that has no hidden route, that scenario gets a
hidden-route button it should not have. Without step 5 nothing goes wrong.

What the patch changes: after a load, the game now finds the right scenario for a hidden route too. Nothing else is different.

Saves that already have this are not changed by the patch. Signs: a hidden route that is open although the scenario it depends on
is unread, or a hidden route you read to the end that still says "Broken off". Reading that route to the end once more sets it to "Played".

**2. Reference No.137 never showed as complete** (fixed in patch-2026-11-16)

What the original does: a typo in the script stores the progress of reference No.137 in the place that belongs to No.136. The two
entries overwrite each other, so No.137 can stay incomplete and its "complete" popup can be skipped. The patch gives No.137 its own
progress value and carries over what an older save already had.

</details>


Free LiveMaker 3 visual novel by New++ (freem game 19917, v2.0.0.4). The whole game is packed inside its 1 GB exe.
This repo holds only the translation (scripts, tables, pictures, notes), never the game.


## Text colours changed from the Japanese

Each character's spoken lines are drawn in that character's own colour. In a few lines the Japanese game uses the wrong
character's colour: for example a line of Chigaya's in Haruka's colour, in a scene where Haruka is not present. The English
patch gives these lines the colour of the person who actually speaks. This is the only change. The words are translated as usual.

Kept as in the Japanese on purpose, because the game may intend them: words quoted from another person drawn in that person's
colour, a name drawn in its owner's colour, white text, and a few short lines where the speaker is not certain.

Full list for agents and contributors: `patch/recolour.tsv` (checked by `tools/qa_check.py`). Audit of every scene:
`work/bugs-2026-12-03/colour-audit/` (local).

<details>
<summary><b>Spoilers (character names and lines): the changed lines (click to open)</b></summary>

| Line in English | Japanese colour | English colour |
|---|---|---|
| Chigaya: "Mm... Um... Which is it, I wonder..." (talking with Mifuyu in a café; Eden no Sakura Arc, "Woman to Woman") | Haruka | Chigaya |
| Mifuyu: "...why are you so worried about **your own** flaws?" (same scene; "your own" means Chigaya) | Haruka | Chigaya |
| Haruka: "Hey, Goto, this memo...!" | Chigaya | Haruka |
| Chigaya: "Mm... Haruka?" | no colour | Chigaya |
| Haruka: "I... I did meet her..." (answering Sakura) | Chigaya | Haruka |
| Haruka: "Grandma, don't tell me the one who cut off Sakura-san's head was..." | Erika | Haruka |
| Ise: "Roughly speaking, it's like a stimulant." | Eiichiro | Ise |

</details>

## Web reader (no jumpscares, nothing moves)

**https://nostramadeus.github.io/shigatsu-youka-reader/** is a rough static reader in English or Japanese, made mainly for my own use
to get the general story without the scares. **It has known mistakes**, including reported extra or mismatched scene text and
broken scenes or links. It does not faithfully reproduce every game branch, and I do not plan to fix every reader issue.
Use the English-patched game for the intended scene order, choices and presentation. The reader has no sound, timing, screen shakes
or screamer. Browser progress has export / import buttons.

![What the reader looks like](reader-explainer.svg)

## Past updates

**Story translation complete; reference repairs updated 2026-10-25.** The newest patch fixes reference documents and UI text missed in earlier builds. See the [release notes](https://github.com/Nostramadeus/shigatsu-youka-english-translation/releases/latest) for the exact scope and remaining limits.

**Counter and layout follow-up (2026-10-29).** Every scene, hidden-route and reference character total shown by the game is now English (the "6743/4301 chars (156%)" plates), the scenario synopsis boxes no longer cut off their text, and the break-off dialog fits its English captions. Checked on the compiled data and with automated tests, not by an on-screen playthrough; see the release notes.

**Side text found late, now translated (2026-11-13, second patch of that day).** About 30,000 characters of side text had been set aside early in the project and never picked up again; a bug report led us to them. They are English now, checked line by line against the Japanese by a second pass. The same patch puts the register pictures of one scene and seven more story pictures (documents and notes shown in scenes) into English, and adds a small English caption to every arc logo (the Japanese logo art stays). Layout: long reply buttons in the chat screen now take two lines where earlier patches cut them off on the right, the chat text box holds five lines so no page needs an extra click, and three interface strings that had stayed Japanese are English. Still Japanese for now: three story pictures whose text stands tilted and is mostly cut off by the picture edge (a letter, a newspaper page, a web news page); their translations exist and the pictures follow in a later patch.

## How this translation was made

Short version: an AI translated it, one human set the rules, answered its questions and spot-checked the result.

- **Who did what.** Claude (Anthropic). Opus 5.5 agents drafted and reviewed every line. A Fable 5.1 session orchestrated them, wrote the rule books from the owner's decisions, and reviewed the agents' output. The repo owner, one person, set the translation doctrine, answered the questions the AI raised, and proofread a sample by hand.
- **Reference repair audit (2026-10-25).** OpenAI Sol 6.1 workers translate and independently review the repaired reference text and images; Luna inventories the original archive. The audit compares original asset paths with the actual release ZIP instead of treating the existing image-job list as complete.
- **The human share, in numbers.** Read about 10 to 20 percent of the game in Japanese. Set the doctrine and the rules (ledger: `notes/v2/OWNER-RULINGS.md`). Answered about 40 translation questions. Proofread about 200 lines.
- **Pipeline, per part of the game.** Several translator agents draft from the rule books and glossary. Separate reviewer agents then check every line against the Japanese. Compile, run a QA pass for leftover Japanese and broken tags, ship. A question the agents could not settle got a provisional answer, was shipped, and was logged for the owner; the owner's answer became a rule for the next part.
- **What this means for you.** The text follows one set of rules from start to end, but past the opening it has had little human proofreading. Stiff, literal lines are intended (see the doctrine below). Mistranslations can be anywhere. The pages in `review/` show the Japanese next to each English line, so you can check a line and fix it.


## How to contribute

Fix a line, add a glossary term, extend the translation. Pull requests and issues both welcome.

**What is what**

| Folder | What is in it | Edit it? |
|---|---|---|
| `lns-en-55/` | the English story scripts, one file per scene block. This is the text players read. | **yes, main target** |
| `lns-en/` | the earlier English tree; a few early scripts still ship from it | yes, same rules |
| `tsv-en/` | English menus, notices, tutorial tips, navigator titles, synopses, encyclopedia | yes |
| `patch/` | per-script label / ruby / title tables, plus the two readme files that go inside the patch zip | yes, for wording |
| `work/グラフィック/`, `work/images/out/` | the English pictures: shipped `.gal` files and the English PNGs they were built from | through `tools/images/` |
| `notes/` | the translation rules (`v2/METHOD.md`, `v2/STYLE.md`, `v2/CORE-RULES.md`, `v2/OWNER-RULINGS.md`), glossary (`v2/GLOSSARY.tsv`), character voice sheets (`v2/CAST.md`), read-through summary (`v2/SUMMARY.md`), decisions log, open questions | read first; add a glossary row when you coin a term |
| `review/` | proofreading pages, Japanese left, English right, one per script | regenerate with `tools/render_review.py` |
| `tools/` | build scripts (pylivemaker): compile scripts, build tables, typeset pictures, assemble the patch | if you build |
| `research/` | what the author said about fan translations (the license) | no |

**Rules in four lines**

1. Literal translation, no localization. Keep the order of ideas and the images of the Japanese where English allows.
2. Honorifics stay (-san, -kun, -chan). Names are given name first.
3. A lost nuance gets a short translator note at the end of the line: `[TN: ...]`.
4. Never change a tag. `<STYLE ...>`, `<BR>`, `<PG>`, `<TXSPN>` and friends stay exactly where they are; only the English words between them change.

**Smallest useful contribution**

1. Open the script in `lns-en-55/` (the review page in `review/` tells you which file and line).
2. Change the English. Check `notes/v2/GLOSSARY.tsv` for the fixed rendering of names and terms.
3. Open a pull request. No git? Open an issue with file, line, and the suggested wording.

**Building the patch yourself (optional)**

You need your own copy of the game and `uv` (pylivemaker runs through it). Extract the scripts from the exe into `orig/` and `lns/` as the build section below describes, then `sh tools/compile_en.sh <id>` and `uv run tools/build_en_folder.py --zip`. Nothing extracted from the game goes into this repo: the author forbids publishing game data.

---


## License

The author (New++) wrote on ci-en (2026-07-29) two rules for fan work on this game:

1. **Fan translations may be published freely**, as long as they are clearly marked unofficial (非公式・二次創作). Every file we ship says "Unofficial fan translation (非公式・二次創作). Not affiliated with New++."
2. **Publishing data extracted directly from the game is forbidden**: program, images, audio, BGM, text data. Original wording: 「ゲーム本編のプログラム、画像、音声、BGM、テキストデータ等を直接抽出・複製して公開する行為」.

Where this repo stands on rule 2, honestly:

- **Kept:** the exe, the untouched scripts (`orig/`, `lns/`), the audio and the untouched pictures are not here and never will be. The patch adds loose files next to the player's own copy of the game.
- **Bent:** the English pictures in `work/グラフィック/` and `work/images/out/` are the game's own pictures with the Japanese text painted out and English set in its place. That is derived from extracted image data. We publish them anyway, because a translation that leaves the menus, tutorial and in-game documents in Japanese is not a translation, and there is no other way to translate text baked into a picture.
- **Bent:** the proofreading pages in `review/` show each Japanese line next to its English. Translators need the source to check a line. That is extracted text data, shown line by line, not the game as a whole.
- The compiled English scripts (`.lsb`) are only in the patch zip on the Releases page, not in git.

The rules cover the free version only. The author gives no help to translators; please do not contact them about this translation. Research and sources: `research/_author-satsuki.md`.

## Text format inside `.lns`

```
右を見ると、<STYLE ID="1">春花</STYLE>が私の肩にもたれ、すやすやと眠っている。
<STYLE ID="2">「</STYLE><STYLE ID="1">春花</STYLE><STYLE ID="2">、起きて。寝るなら、部屋に行こう」</STYLE>
```

`STYLE ID="1"` = character-name colour, `ID="2"` = spoken-dialogue colour. `<BR>` line break, `<PG>` page / click break, `<TXSPN>` / `<TXSPS>` text speed, `<EVENT>` / `<SCENARIO>` engine markers. Translate only the text; keep every tag and its order.

## Building the patch from the game files

The game is a LiveMaker 3 exe with everything packed inside. Tool: pylivemaker, run without installing through `uv` (`uvx --from pylivemaker lmlsb ...`).

| Folder (local, not in this repo) | What |
|---|---|
| `orig/` | every script / data file pulled out of the exe, untouched. Also the undo for any patch. |
| `lns/` | `lmlsb extract` output: the decompiled Japanese scripts with tags, one `.lsbref` plus several `.lns` per `.lsb`. The translation mirrors these names in `lns-en-55/`. |
| `work/` | compiled English `.lsb` files and the other loose files that make up the patch. |

1. Extract: `cd orig && uvx --from pylivemaker lmlsb extract <id>.lsb -o ../lns` (run inside `orig/`; the tool wants the project root).
2. Translate `lns/<id>-*.lns` into `lns-en-55/` with the same file names. Tags stay, `.lsbref` stays.
3. Compile: `sh tools/compile_en.sh <id>` writes `work/<id>.lsb` (it runs `lmlsb batchinsert` on a copy, never on `orig/`).
4. Tables: edit `tsv-en/*.tsv` (UTF-8), then `uv run tools/build_tsv.py` writes the CP932 copies the engine reads.
5. Assemble: `uv run tools/build_en_folder.py --zip` syncs the files listed in `tools/ship-list.txt` into the play folder and writes the patch zip to `patch/`.
6. Pictures: `tools/images/README.md`.

Half-width Latin text: LiveMaker renders English full-width by default; the shipped message-box file already switches it to a proportional font. Windows Defender sometimes flags the original exe; nothing in the patch touches it.
