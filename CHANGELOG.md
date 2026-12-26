# Changelog

## 1.15.0 — Repair

- **Settings → Repair (new): find movies with a fault in the file, and fix them.** Two checks over the
  whole library, each with its own list to pick from:
  - **Sound out of step**: movies joined from recordings with 44.1 and 48 kHz sound, all labelled as one.
    After the join the sound is missing for minutes, then too slow and too low, and drifts away from the
    picture. Found from the file's index alone, so thousands of movies take minutes. The repair makes the
    sound new at the right rates, copies the picture bit for bit and moves the subtitles along. Files that
    are cut off, damaged or not really an .mp4 are listed too.
  - **Interlaced picture**: comb-like stripes on everything that moves. The repair gives each half its own
    frame (30 pictures a second become 60) and encodes the picture again at high quality.
  - A scan changes nothing. A repair is checked before it takes the movie's place, and the original
    moves to the trash folder.
- **About the "hole in the sound" in 1.14.1:** in the movie that led to it, the hole was this fault, not
  a real gap. Repair such a movie, and its subtitles are put right with it.
- **Import: codes with the prefix in brackets are recognised**, like `[FC2-PPV] - 1234567.mp4` and
  `[FC2-OMU] - 123456`. They used to stay in the download folder.
- **Import: short parts of an FC2 or 10musume movie are no longer deleted as spam.** A video under 80 MB
  is kept when its name has the movie's number; for these codes the number was compared wrongly.
- **Import: the preview lists loose files too.** It said "0 add" for movies lying directly in the
  download folder, and never offered to replace an older copy with one of them.

## 1.14.1 — Subtitles that know the words

- **Player: the list on the left centres the playing movie.** Its parts sit in the middle of the list,
  with the movies before and after it in view; a movie with more parts than fit shows from its top.
- **Subtitles: movies with a hole in their sound.** Some files have a jump in the sound's timestamps
  (one skipped five and a half minutes). The sound is now padded with silence there; before, every
  line after the hole came minutes too early and the end was missing.
- **Subtitles: the word library, checked against 8,000 lines from the Apple + Whisper recognition.**
  Rules that made right lines wrong are narrowed ("出る = squirt" only in her voice and never for a runny
  nose or breast milk; "入ってる" not for 力入ってる; "キレイ" not for cleaning; "違う?" stays a question).
  About 30 new rules for mishearings that come back film after film (電マ heard as テンマ, 乳首 as
  しくべ, 塩 for 潮, 精神 for 精子, 美尻, 乳輪, 騎乗位/正常位 mixed up, …). More recogniser noise is
  dropped before translating (Latin, Korean and Chinese scraps, stock phrases), more words tell that
  a sex scene is going on, and "cummed" becomes "came".
- Existing subtitles stay as they are; transcribe a movie again to get the better version.

## 1.14.0 — Two pairs of ears

- **Subtitles: choose the speech recognition** (Settings → Subtitles), one list from best to quickest:
  - **Apple + Whisper large** (best): on macOS 26 and later with Apple Silicon, the recognition built
    into macOS and Whisper both write down the Japanese, and the translator sees both versions of
    every line.
  - **Apple**: the fastest on a Mac; Whisper only fills in where Apple wrote nothing.
  - **Whisper large, turbo, medium or small**: on every computer. Turbo is new: a little faster than
    large, but it misses more lines, and it needs the two-step translation.
- **Subtitles: bigger models for Macs with room**: the uncompressed Whisper large-v3 (16 GB and up)
  and Gemma 4 12B / 26B as translators (16 / 24 GB and up).
- **Subtitles: a word library** puts notes beside the lines they belong to, and a line with a known
  mistake is asked again.
- **Subtitles: the translator's own remarks** ("Please provide the Japanese text…", "[Note: …]") no
  longer end up in the file, and countdowns are copied as they are.
- **Subtitles from a network drive**: the movie is read once instead of several times.
- Existing subtitles stay as they are; transcribe a movie again to get the better version.
- **User guide: all keyboard shortcuts** in one table.

## 1.13.3 — Cleaner subtitles

- **Fixed: "⬆ Update available" was always in the Tools menu**, even on the newest version, while
  Settings → Updates rightly said "Up to date". It now shows only when there is an update.
- **Player: a subtitle line no longer sticks after switching parts.** Moving to another part while a
  line was on screen left that line painted over the new part until the player was closed.
- **Subtitles: fewer wrong lines** in newly made files (existing subtitles stay as they are;
  transcribe a movie again to get the better version):
  - A Japanese line holding the end of one person's turn and the start of the other's is now
    translated as two lines. Before, the next few English lines could each show the line after
    theirs.
  - The translator's echo of a speaker tag ("F: …", "M, …") no longer ends up in the subtitle.
  - A line that just says "I can't do that" was taken for a refusal and left in Japanese.
  - Whole batches that came back in lower case ("i don't know") get their capitals.
  - A batch whose English slid by a line is asked again in smaller pieces.
  - The glossary knows more everyday and adult vocabulary and common mishearings of it, and his
    polite requests are read as things he asks her to do.

## 1.13.2 — Previews that land where you point

- **Fixed: the scrub preview and the video didn't match after a seek.** Preview frames are taken
  at keyframes, a few seconds off the time under the mouse (about 2.5 s typically, up to 8), and
  the video went to the exact mouse time, so you landed a few seconds past or before the picture
  you'd picked. Clicking the seek bar or letting go of a drag now lands on the previewed frame
  itself, and the time label shows that time. While a movie's preview is still being made, a frame
  that's far from the mouse (minutes, early on) isn't shown at all; the bar seeks live there instead.
- The big frame shown over the video while you drag the seek bar is no longer stretched (or taken
  from the wrong spot of the sheet) for a video that isn't 16:9.
- **Fixed: the Tools menu didn't open on a phone.** On narrow screens the button row scrolls
  sideways, and that hid the menu hanging below it. The menu now opens under the button.
- **A tag you add to a movie is usable at once:** a brand-new one shows up in the sidebar's tag
  list (even while only a movie or two has it) and in the suggestions for the next movie, without
  reloading the page.
- Clicking a marker on the seek bar **jumps there without starting playback**: a paused video stays
  paused (one that's playing keeps playing).

## 1.13.1 — Flick through a movie on its poster

- **Flick through a movie on its poster.** In the grid, a movie with scrub previews shows frames
  from across the movie in turn — about one per 5 minutes of the movie (6 to 24). With a mouse:
  rest the pointer on the poster, move it left or right to pick a frame. On a phone: the poster
  your finger touches plays (with a frame around it) — only that one, until you touch another
  or it scrolls off the screen — and a sideways swipe over it picks the frame; a tap still opens
  the movie. This never starts making previews —
  a movie gets them when it is opened or from the nightly run.

## 1.13.0 — Scrub previews

- **Scrub previews in the player.** Hover over the seek bar and a frame from that moment shows
  above it, with the time and the scene. Drag the bar and the frame fills the video while the
  video itself stays put — it jumps once, when you let go, instead of stuttering through a
  hundred seeks over the network. The first time you open a movie Vault starts making its
  preview: rough after a few seconds, a frame every 10 seconds after about a minute per hour of
  video, and there for good the next time. The frames are 320 × 180 WebP, about 1–2 MB a movie,
  kept in Vault's cache (Settings → Library → Cache has its own row; *Clear all cache* leaves
  them, since they take a while to make again) — never next to your videos.
- **Nightly run → 🎞 Scrub previews** makes them ahead of time: for new movies, or working
  through the whole library (favourites first, then newest). It waits while you're watching
  something, and a movie the window ends on keeps its frames and is finished the next night.
- **Selected tags move to the top** of the sidebar's tag list, and a rare one you picked through
  the search stays there after you clear it.
- Standardize tags keeps **Unauthorized Creampie** as its own tag (with Accidental discharge and
  the Japanese 暴発中出し / 無申告中出し folded into it) instead of merging it into Creampie.
- Subtitles: the translator's glossary learned the polite interviewer's questions, breast milk and
  squirting vs. cumming, condoms, bra sizes, positions, and more mishearings (電話 for 電マ, 寝てる for
  濡れてる). A word Whisper loops ("あげたあげた…" ×150) is cut to three before translating, and a line
  that states an age under 18 (a mishearing) is never written.
- Subtitles: **who's talking.** Before translating, Vault measures each line's voice pitch and marks
  it as the man's or the woman's (lines where it can't tell stay unmarked), so the translator stops
  turning his questions into "I" ("Can I see my back?" → "Can I see your back?"). Adds about 20 s
  per hour of video; `--no-speakers` turns it off for the command-line worker.

## 1.12.0 — Standardize tags

- **Settings → Tags → Standardize tags** (off by default). The sources tag the same thing many
  ways (Raw / Bareback, Cuckold / NTR, 3P written three ways), add shop wording ("Sold Out",
  "With Bonus"), repeat fields Vault already has (Uncensored, cup sizes, ages) and leave
  untranslated Japanese one-offs. Switched on, about 1,000 tags become about 190 — the ones in
  your catalog at once, and every tag a scan or an update's catalog brings in from then on.
  Switching it off puts the original tags back. Tags you type yourself are left alone.
- Tags that imply a minor are removed from the catalog and never stored again.
- Documentation: every feature in one place — import and renaming, the scene model's 10 labels
  (toy, standing and creampie are new in Vault's model), the nightly run, in-app updates, HTTPS.

## 1.11.2 — Arrow keys jump between scenes

- **← / → jump to the previous / next scene**, like ⏮ / ⏭ (Shift+← / → still seek 60 s; plain
  10 s steps are on `Q` / `E` since 1.11.1).
- `A` steps back like ⏮: within about a second of a start or end it goes to the one before. `D`
  after the last marker says so.

## 1.11.1 — Player keys for the left hand

- **Player keys rearranged for the left hand** (the right one stays on the mouse):
  - `Q` / `E` seek back / forward 10 s, with **Shift** 5 s (was `A` / `D`).
  - `A` / `D` hop through the scene markers in time order — each marker's start, and its end where
    it has one (replaces `Y` / `C` previous / next marker).
  - `Y` / `C` previous / next subtitle line, no Shift needed.

## 1.11.0 — Updates inside the app

- **Updates inside the app.** Settings → Updates shows the newest version and its notes; **Update**
  downloads the installer, checks it against GitHub's checksum and installs it — on Windows the
  setup runs silently and Vault starts again, on a Mac Vault swaps the app and reopens. The page
  reloads by itself. Vault looks once a day (switch it off in the same tab); ☰ Tools shows
  **⬆ Update available** when there is one. **Reinstall** repairs the current version.
- **The catalog grows with updates.** A newer catalog shipped with a version is merged into your
  copy once: new titles and actresses are added, empty fields filled — what you set, own, rated
  or deleted is never touched (deletions are remembered from this version on). A backup of the catalog is
  kept as `catalog.db.before-merge`.

## 1.10.0 — Scene markers built in, HTTPS in one click

- **Vault places scene markers itself.** The scene tagger is now part of Vault — in the installers
  too — instead of a separate command-line program. Settings → Scene model: **Set up** installs
  what the model needs to run (PyTorch, ~1 GB, into the same private environment the subtitles
  use; the CUDA build on Windows / Linux with an NVIDIA card), then **Place markers** works through
  the movies without markers in the background, with progress and Stop. Each movie's panel has
  **🎬 Place markers**, and the nightly run uses it on its own. (The separate vault-scene-tagger
  repository is retired; its training-data export is not part of Vault.)
- **Scene model builds now come with Vault's own GitHub releases** (as pre-releases, so the
  download links for the app are unaffected); older Vault versions keep downloading from the old
  models repository.
- **Settings → HTTPS → Turn on HTTPS.** Vault makes its own certificate for this computer and
  switches HTTPS on at once — no openssl, no restart, nothing to install (it works the same in the
  Mac and Windows installers). The tab shows the address to use, how long the certificate is
  valid, and the once-per-device steps to trust it on iPhone, Android, Mac and Windows. **Renew**
  after the computer got a new address (the tab notices), keeping the devices' trust; **Turn off**
  goes back to plain HTTP.
- **Documentation brought up to date:** keyboard shortcuts, the Settings tabs, where metadata
  comes from (SOURCES.md rewritten), what goes online and when, running from the installers vs.
  from source, and the scene-marker parts that described editing the public version can't do.

## 1.9.1 — Installers

- **Download, double-click, done.** The release page now has installers that carry everything
  Vault needs — its own Python and ffmpeg, nothing to install first and no Terminal:
  - **Mac:** `Vault-mac-apple-silicon.dmg` or `Vault-mac-intel.dmg`. Drag Vault into Applications
    and open it; the first start asks for your movie folder and opens Vault in the browser.
    While the app is open Vault runs; clicking its Dock icon shows Vault again, Quit stops it.
  - **Windows:** `Vault-windows-setup.exe`. Installs for your user only (no administrator
    rights), with Start-menu entries to open Vault, stop it and choose another movie folder, and
    an optional "start when I log on".
  - The installers are not code-signed (that would need a registered real name). The first time,
    macOS asks you to allow the app in System Settings → Privacy & Security ("Open Anyway"), and
    Windows shows "Windows protected your PC" → **More info → Run anyway**.
- **Windows: no more console windows flashing** while Vault reads your movies and makes posters.
- The docs said "no login and no HTTPS"; Vault speaks HTTPS once you give it a certificate
  (README → Privacy & safety). There is still no login.

## 1.9.0 — The nightly run

- **Settings → Nightly**: once a night, inside the hours you choose, Vault imports new downloads,
  looks up metadata for new movies, places scene markers and writes subtitles — whichever you
  switch on. Every step stops when the window closes and carries on the next night; **Run now**
  and **Stop** in the same pane.
  - Import makes the Import window's two choices up front: replace the library copy with a
    bigger download or leave it for you; delete duplicates or leave them in the download folder
    (new `migrate_fc2.py --keep-dupes`).
  - Metadata only for movies added since the nightly run was switched on; a movie the sources had
    nothing for is asked again after a week at the earliest (at most 200 a night).
  - Scene markers run vault-scene-tagger (found on the PATH or in Vault's Whisper Python, or a
    command you give); subtitles use the Transcribe queue.
- **Subtitle files made outside Vault** (the command-line worker, a downloaded `.srt`) show up in
  the player right away — before, they waited for the next library scan.
- **More dialogue during sex scenes.** When Whisper got stuck repeating a moan ("ああああ…") on a
  second listen, the lines around it were lost; those stretches are now heard again piece by
  piece (a test movie's climax went from nothing to four lines).
- **Better translations.** The translator's glossary grew from ~30 to ~70 entries after a review
  of ~2300 subtitle lines: common mishearings (咥える heard as 加える, 締まり as 縛り, 乳首 as ちくみ),
  words it got wrong (生 = bareback, ゴム = condom, ムラムラ = horny, パンツ = panties, 立つ = get hard),
  and a rule for who is talking (the man's questions and instructions are about her, not "I").
  Stock phrases Whisper invents in silence and stray foreign words in the Japanese are dropped.

## 1.8.2

- **The Patreon link is back**, for anyone who wants to contribute: Settings → Scene model, the
  README and the website. Voluntary — Vault stays free, with nothing held back.

## 1.8.1

- **Scene markers are view-only.** The marker editor is not part of the public package; markers
  from the scene model show on the seek bar as before.
- Support links removed from the app, the docs and the website.
- Fixed: the shipped test suite looked for `webui/serve.py`, which only exists in the source tree.

## 1.8.0 — Subtitles

Highlights: **English subtitles from the Japanese audio**, made offline on your computer (Whisper +
a small local translator), a **Tools** menu, imports that scan their own metadata, and scene
markers with **ranges** (a band on the seek bar). Player keys: `y` / `c` previous / next marker, `Shift+Y` / `Shift+C`
previous / next subtitle line, `v` subtitles on/off.

- **Better English: Whisper + a small local LLM (default).** Whisper's one-pass translation gets
  the gist but guesses who is talking about whom and mixes up words that sound alike. Now Whisper
  only writes the Japanese (kept as `<name>.ja.srt`), is unloaded, and a small instruction-tuned
  model translates the lines 15 at a time with the conversation around them — with a glossary of
  the usual vocabulary so explicit lines stay explicit. On Apple Silicon it runs with mlx-lm
  (default `Qwen3-4B-Instruct-2507-4bit`, 2.3 GB, ~2.6 GB peak — fits an 8 GB Mac); elsewhere point
  it at an Ollama / LM Studio server. Settings → Subtitles → Translation switches between
  *Whisper + LLM* and *Whisper only*. Lines the model refuses keep the Japanese.
  Measured on an 85-minute part: 3.8 min listening + 3.2 min translating, no refusals.
- **Fewer invented lines.** A short sound right at the start of a 5-minute chunk (a moan cut at
  the boundary — Whisper turned those into "thank you very much" at 30:00, 1:15:00…) is dropped,
  chunks with under 1 s of speech are skipped, speech blips under 0.4 s are ignored, and runs of
  one character ("ううう…") are cut to six.
- **Quiet talk is no longer missed.** The speech detector doesn't hear whispering under moaning,
  so a long movie could lose everything after the interview. Chunks where it hears nothing now get
  a second, careful listen: only lines Whisper is fairly sure are speech, not stock phrases, not
  looped, are kept. A 2 h 44 min test movie went from 106 lines ending at 1:40 to 161 lines up to
  the last minute; that movie took ~20 min instead of ~6. `--no-quiet-pass` turns it off.
- A translation that comes back as the Japanese again is retried line by line, then once more with
  a plain prompt. Refusal detection no longer fires on ordinary dialogue ("I can't say that" was
  taken for a refusal and the line left in Japanese). Glossary: 潮 (misheard 塩) = squirt, 乱交
  (misheard 乱行) = orgy, 硬い = hard only of a cock.
- **The speech detector no longer goes deaf.** It carried its state through each 5-minute chunk and,
  after minutes of moaning, stopped hearing speech at all (a line at 1:13:19 was missed from 1:10
  but found from 1:13). It now starts fresh every 30 s, and hears the voice band evened out in level
  (highpass/lowpass + dynaudnorm), which also helps Whisper: 中に出す heard where raw audio gave
  お金出す. Same test movie: 3.5× the speech found, 327 lines instead of 161, in ~12 min.
  `--no-voice-filter` feeds the raw audio. The glossary knows 行く/行きそう, 外に出して, かき出す.
- **Subtitles in sync.** Whisper times the speech-only audio, and a line's start usually sits on
  the join between two stretches of speech; mapped back, it landed at the very end of the earlier
  stretch, so a third of the lines came up early by the length of the pause (1-5 s) and ran on
  into the next lines. Starts on a join now go to the stretch that follows, ends to the one before.
  Test movie: lines starting in the gap before their speech 110 → 7, lines over 6 s 29 → 5.
- **Words said while moaning.** The speech detector doesn't hear them at all ("気持ちいい",
  "もう行く" — nothing between 55:33 and 57:01 of a test movie, even at its most sensitive), so a
  climax had no subtitles. Every pause of 6 s or more is now cut into 6 s pieces; where the
  detector's own confidence isn't near zero (90th percentile ≥ 0.15, fresh state per piece),
  Whisper listens to that piece and only confident, non-stock lines are kept. Repeated words stay
  (a line said a few times is real; the loop filter now only hits lines Whisper wasn't sure of).
  Up to five pieces share one Whisper call (it pads every call to 30 s anyway): ~40% less
  re-listen time than one call per piece and fuller conversations, though a word repeated in quick
  succession may come out once (`--relisten pieces` keeps every repeat). The re-listen still costs
  time — a 73-min talky movie took 34 min instead of 18 with one call per piece. `--no-quiet-pass`
  turns it off.
- **No moan subtitles.** Lines that are only moans, sighs or laughter (あ, ああああ, うっうっうっ, ふふふ,
  "Ah", "Uuuu", "Huhuhu") are dropped by default, on both the Japanese and the English side. Short
  answers (はい, いや, うん) and short questions (え?, ん?) stay — they are dialogue. About 1 line in 30
  on the test movies. `--keep-moans` keeps them.
- **Has subtitles** filter in the sidebar (with a count), next to *Uncensored only*.
- **English subtitles from the Japanese audio (Whisper).** *Tools → 💬 Transcribe* lists the
  movies (without subtitles / all, with a filter) to queue; the movie panel has a
  **💬 Transcribe (JA → EN)** button for just that one. Whisper's translate task turns the Japanese
  speech into English in one pass, offline; the result is written next to the video as
  `<name>.en.srt`, which Plex, VLC, Infuse and mpv also pick up. One part at a time, in the
  background, with progress (and *Stop all*) in the Tools menu. Stock hallucinations ("thank you
  for watching", credits, loops of one line) are filtered out.
  Engines, all the same Whisper model: **mlx-whisper** (Apple Silicon GPU), **faster-whisper**
  (CPU, or an NVIDIA GPU) and **openai-whisper** (PyTorch); *auto* takes the fastest one installed.
  Whisper lives in its own Python environment — *Settings → Subtitles → Set up* creates it and
  installs the right engine, or point Vault at a Python that already has one. Model: large-v3
  (best English), medium or small; large-v3-turbo is left out because it can't translate.
  A speech detector (Silero VAD) keeps only the talking, so Whisper skips the rest of the movie:
  faster, better timed, and far fewer invented lines. Memory is capped for small machines:
  on Apple Silicon large-v3 is the 8-bit build (~1.6 GB), MLX stays under a third of the RAM
  with a 256 MB buffer cache cleared after every 5-minute chunk, and the worker runs at low
  priority (an 8 GB M1 measured 2.3 GB peak, ~3.6× faster than real time on a talky sample).
- **CC button in the player** (or **v**) turns the subtitles on / off; remembered across movies,
  hidden for parts without subtitles. New files `subtitles.py` (the job queue) and
  `tools/transcribe.py` (the worker, runs with the Whisper Python).
- **Tools menu.** Import, Scan library, Transcribe and Settings moved into one *☰ Tools* menu in
  the top bar; its gear turns while any of them runs in the background.
- **Import scans the new movies' metadata by itself.** When an import finishes (after the library
  index is rebuilt, so the page reloads with the new movies), Vault runs the Scan library passes
  (fc2ppv-db, fc2db.net, 123av / ffjav) over the movies the import added — only those, not the
  whole library. If a scan is already running it says so in the import's result instead.
- **Scan library shows the turning gear too** while a scan runs (with its count), and clicking it
  reopens the scan's progress instead of being greyed out.
- **Import in the background shows a turning cog.** After *Run in background* the Import button
  shows a turning outlined gear while the import runs (also after a page reload); clicking it reopens the
  progress instead of starting a new preview. The button turns back to 📥 when the import is done.
- **Shift + A / D jumps 5 s** (fine steps); A / D alone stay 10 s, the arrow keys keep 10 s /
  Shift 60 s.
- **One marker per change of action.** The scene model marks every few
  seconds; the player now shows only the first marker of each change of action (after dropping brief
  unsure blips), picked by a display-only heuristic (`final_tags.py`). Nothing is written; the
  sidecar keeps the model's full output.
- **Creampie lead-in 10 s → 15 s.** Jumping to a creampie (chip, ⏮/⏭) now lands 15 s before the
  marker; 10 s still started too late for the build-up. Display only: the stored `t` stays at the
  pull-out.
- **Volume slider is back.** The speaker button had become a plain mute toggle; hovering it now
  unfolds a slider, and the level plus mute state persist across movies (`vault_volume`,
  `vault_muted`). Clicking the speaker at 0 brings the last level back. Hidden on phones, where
  iOS ignores `video.volume` anyway.

## 1.7.0 — Freeware

Vault is free: no movie limit, no key, no account. Settings has a **Scene model** tab that downloads
or updates the scene model straight from GitHub.


### Scene model round 2

`vault-r2` is published: trained on 412 reviewed movies (5,067 clips), validation accuracy 75.4%
(round 1: 73.1%), macro-F1 0.71 (0.67). Biggest gains on creampie, fingering, titjob and doggy,
and fewer false markers. Same classes and input pipeline, so the tagger needs no change.

### Website

The website has screenshots now (blurred where needed), and says plainly that Vault is free and
how to support it.

## 1.6.0 — The scene model, run at login



### vault-scene-tagger is published

The tagger is its own repository now (github.com/fc2vault/vault-scene-tagger): `pip install` it,
add `torch` and `transformers` for the model engine, point it at a folder. The user guide has the
three commands.

### Run at login: `--install-service`

`python3 serve.py --install-service` registers Vault as a per‑user login service and starts it:
a launchd agent on macOS, a `systemd --user` unit on Linux, a Task Scheduler task on Windows
(`pythonw.exe`, no console window). `--service-status` and `--uninstall-service` go with it.
New module `vault_service.py`, standard library only. On macOS the installer reads the log after
starting and says so when the system refused access to a folder under Documents, Desktop,
Downloads or a removable volume, with the two ways out.


### Multi-part movies: markers were clamped to the wrong part's length

The first marker placed in a part without a sidecar took its duration from the movie's primary
file (the biggest part), not from that part. Every marker in the part was then clamped to that
length: placed or dragged past it, the marker snapped back to the end. The part's own file is now
probed. Six sidecars had a wrong duration stored and were corrected (backups kept); two markers
had already been clamped (FC2-PPV-4536489-1 creampie at 1:03:31, FC2-PPV-4996510_5 blowjob at
17:05) and need placing again.

### Confidence next to the current scene

The label in the player's top-left corner now shows how sure the model was about an unconfirmed
suggestion: **AI 81%** instead of just **AI**. Confirmed and hand-placed markers show no badge,
as before.

### Marker chips no longer pile up

On a long movie with many markers the chips above the seek bar sat on top of each other and were
hard to click. A chip that would overlap its neighbour now moves up a row (up to 3), with its stem
stretched down to its exact spot on the bar. If that still isn't enough (40 markers on a 2½ h
movie), the chips shrink to 28 px and use up to 4 rows. Movies with few markers look as before.



## 1.5.2

### Sources run in priority order: fc2ppv-db → fc2db.net → 123av/ffjav

The intended priority was always fc2ppv-db first, fc2db.net second, the shell scrapers last.
For title, cover and date it was not what happened. fc2ppv-db overwrites, but fc2db.net and
ffjav both only fill **empty** fields — so whichever runs first wins, and the shell pass ran
first. ffjav's cover and date (scraped from a search-results page, the source of the
wrong-date bug) always beat fc2db.net's official thumbnail and sale date. The real priority
was fc2ppv-db > ffjav > fc2db.net.

- The pipeline now runs the passes in priority order. 123av is the only English-title source and
  tags are a union, so neither is affected by the reorder.
- The player's **Scan metadata** runs the same order, and its shell pass no longer uses
  `force=True`: forcing the lowest-priority source to overwrite would undo the other two.
- Running the titles pass last exposed a counter bug in waiting: it reset `hits/absent/failed`
  and would have wiped the cast passes' totals from the final summary. A held pass now keeps the
  job's totals (the pipeline resets them once), and creates any it finds missing rather than
  raising `KeyError` mid-scan.
- The scan dialog and Settings describe the passes as **1 · 2 · 3** in the order they run, and the
  summary says "not found on fc2ppv-db / fc2db.net" now that `absent` covers both sites.

**Limit:** this decides who fills an *empty* field. A field an earlier scan already filled stays.
Vault does not record which source wrote each field, so it cannot tell an ffjav cover it may
replace from one you would want kept.

4 tests (142 total), all failing against 1.5.1.

## 1.5.1

### Settings → Sources, regrouped

fc2ppv-db.com and fc2db.net lived in two different places, and the resolver's setup was baked
into the fc2ppv-db section as if it belonged to that one site. The pane is now four groups:

1. **FlareSolverr** — URL, save, and a **Check resolver** that asks it directly and reports its
   version (new `/api/solver/check`, probing fresh rather than trusting the 30 s cache).
2. **Sites behind Cloudflare** — a card each for fc2ppv-db.com (its access choice and cookie box
   live here now) and fc2db.net (its on/off and a new **Test**, `/api/fc2dbnet/test`).
3. **Other sources** — the four plain scrapers.
4. **Scan the library** — see below.

Source toggles now save on click. A switch that sits in its own card cannot wait for a Save
button at the bottom of a different section.

**A coupling this exposed:** fc2db.net only fell back to the resolver when *fc2ppv-db's* access
mode happened to be "FlareSolverr". With the resolver now its own setting, any site behind it
uses it whenever a URL is saved.

### Every scan button checks every source

The toolbar and the player already ran titles → fc2ppv-db → fc2db.net. The Settings buttons ran
one site each. Now there is **one pipeline**, `_start_pipeline`, and every library scan goes
through it; the player runs the same three passes for one code. The two single-source
handlers are gone, and their routes (`/api/fc2db/scan`, `/api/fc2dbnet/scan`) are aliases of
`/api/scanall`, so nothing that called them breaks.

Settings' **Scan missing** takes titles only for movies with a gap, and each cast source only
where its own stamp is empty; **Re-read everything** asks both cast sites again. Every check
that can refuse runs before the scan slot is claimed, so the old leak has nowhere to come back.

Verified on the live server: the resolver check reports FlareSolverr 3.5.2, the fc2db.net test
returns まりか for FC2-PPV-4988506, and a one-movie run through the pipeline skipped both
already-read sites and published cleanly.

Two buttons are deliberately *not* this pipeline: **Wishlist covers** (javfc2.xyz, for movies you
don't own) and **Enrich from web** (an actress profile, not a movie). Both honour their source
switches.

138 tests.

## 1.5.0 — review 3, and fc2db.net

### fc2db.net: a second source for the cast

`docs/REVIEW-3.md` asked for it, and the reason is one movie: FC2-PPV-4988506, which fc2ppv-db
lists as "情報がありません" — no performer. fc2db.net's page for the same code names her
(まりか), plus seller, sale date, runtime, cover and ten tags. Verified against the live page
before writing a line of parser.

- **Plain urllib, like 123av and ffjav.** Cloudflare fronts the site but does not challenge an
  ordinary GET. FlareSolverr is only the fallback for a challenge or the 18+ wall, and runs on
  its **own** browser session (`vault-fc2dbnet`) — one session name is one Chromium, and every
  fc2ppv-db scan destroys `vault-fc2db` when it finishes. The 18+ flag
  (`mdb_age_gate_confirmed=1`, domain `.fc2db.net`) is sent only to this site.
- **Parsed from the JSON-LD `VideoObject`**: cover is `thumbnailUrl` and nothing else (the
  recommendation carousel reuses the same `wp-post-image` class for *other* movies); title is
  the page heading, since `og:title` is just `FC2PPV-<digits>`; tags from the `/work-tags/`
  links. No identifying field → `{}`, the lesson of fc2ppv-db's "FC2PPV Database" shell.
- **A trap worth recording.** Every real work page carries a Turnstile widget on its comment
  form and a `challenge-platform` script. The old detector cleared the page only because those
  sit ~50 KB in and it reads the first 4 KB. The new check clears it because the VideoObject
  is present; a test puts the markers at the top to prove it.
- **It fills gaps and never overrides.** Title, cover, date, seller, runtime: only when empty.
  Censorship: only when unset and not hand-set. Cast: only into an **empty** lead not marked
  `manual` — and fc2ppv-db's own stamp (`fc2db_at`) is deliberately *not* a reason to skip,
  since "fc2ppv-db lists nobody" is exactly what this source is for. Exact-name match before
  insert, the `/actress/<id>/` URL stored as a link, no aliases grafted, nothing removed.
- **Its own stamp**, `fc2dbnet_at`. A real 404 is stamped; a challenge, age wall or network
  failure is not.
- **Wired into the existing buttons**, not a fourth scan: the toolbar runs it as a third pass
  with its own checkbox and count; the player looks it up on every click; Settings gets two
  buttons *named after the site*, because "Scan missing" next to them means a different stamp.

### The five things the review found still wrong

All reproduced in source before fixing.

- **The grid reloaded before the index did.** Both scan workers lowered `running`, the poller
  reloaded `/api/data` at once, and *then* the index was rebuilt — so the toast said "N updated"
  and the grid showed the old cast. The worker now owns the flag for the whole job: every pass
  honours `hold`, and `running` drops only after `rebuild_index()` has published.
- **The title pass still swallowed failures** (`except Exception: pass`). It now rolls back
  and records `code: repr(exc)` like the fc2ppv-db pass.
- **The javdatabase and jav.guru boxes did nothing.** `enrich_actress` takes `sources` now.
  Every checkbox under Sources is a real switch.
- **The player still overlapped a library scan** — it skipped only the fc2ppv-db half and
  wrote the shell pass alongside. It now claims the scan slot before writing anything, and
  returns the same 409 as every other button. The toast carries what was refused or empty
  alongside what changed, instead of "Updated: title" swallowing it.
- **The dialog's counts ignored the ticks** and `truncated` was never read. Counts now follow
  the ticked rows; past the 4,000-row cap the dialog says so instead of silently scanning the
  newest 4,000.

Also: a saved `sources.json` now picks up built-ins added since — without that, fc2db.net would
have been missing, and therefore off, for every existing install.

26 tests (136 total), all failing against 1.4.2.

### Where things live now

The project folders were renamed to say what they hold: `Renamers/` → **`vault/`** (this app —
it outgrew the rename scripts it started as), `sceneanalyzer/` → **`vault-tagger/`**, and every
generated build moved under **`builds/`**. Nothing in the code hard-coded a folder name;
`serve.py` finds everything relative to itself. What changed is where the build scripts write:

- `make_release.sh --rc` / `--public` → `../builds/vault-release` (the shareable release)
- `make_release.sh` (your own flags kept) → `../builds/vault-full`
- `make_app.sh` → `../builds/Vault.app`, packaging `builds/vault-full`

## 1.4.2

### the-snake folded into doggy

Prone bone is doggy with her lying flat — the same entry from the same side, and the camera
often cannot tell them apart either. It had 11 manual examples in 10 movies, which is not a
class, it is noise with a name. Folded the way reverse-cowgirl was folded into cowgirl.

Three places, so nothing can re-introduce it:

- `moments.py` maps P-HAR's `thesnake` / `snake` / `pronebone` to `doggy`. (P-HAR's own class
  list in `phar.py` is untouched — that is the model's output vocabulary, not ours.)
- `SCENE_LABELS` in `serve.py` and the two vocabulary lists in `index.html` drop it, so the
  marker editor can no longer set it.
- Every sidecar was rewritten in place: **110 markers across 83 files**, plus 4 entries in
  `rejected`. `source` is never touched, no sidecar is deleted, each write is atomic through
  a temp file, and every touched file is backed up under
  `~/vault-tagger-runs/snake-fold-backup-<timestamp>/`.

The label set is now **10**: 5 acts (fingering, blowjob, titjob, toy, creampie) and 5
positions (missionary, doggy, cowgirl, standing, scoop-up). doggy gained those 11 markers.

The 100-movie breadth batch was mid-run; it invokes a fresh interpreter per folder, so every
folder after the edit writes `doggy` directly, and the sweep caught the ones already done.

## 1.4.1 — review 2

Every item below was reproduced before it was touched. `docs/REVIEW-2.md` is the source.

### The 18+ branch returned two values from a three-value function

`solver_get()` gained a `status` in 1.3.48 and this one branch was never updated:

```python
return None, ("...18+ confirmation...", code)      # two values
html, err, status = solver_get(...)                # three expected
```

Every call raised `ValueError` **before** `_error` was set, so the abort condition
(`"18+" in data["_error"]`) never fired. Reproduced on seven codes: `done 7/7, failed 7,
error ""` — the scan walks the entire library behind a wall it already hit, one solver round
trip per code, stamping nothing, and the next run repeats it. `Test connection` turned the
same `ValueError` into a 500 and said "Request failed" instead of naming the age gate.

Fixed, and the message now says what is actually true: the `age-verified` cookie was not
accepted. (The first fix attempt rewrote the message and left the parentheses — the new test
caught it.)

### The Settings scan could wedge every scan until restart

`_fc2db_scan` called `claim_scan()` and then returned 400/503 for an empty URL, an
unreachable resolver or a missing cookie, without releasing. `PROGRESS["running"]` stayed
true forever and every later scan, wishlist backfill and scan preview answered "a scan is
already running". All early exits now go through a `_bail()` that releases first. Verified
live: a scan pointed at a dead resolver returns 503 and leaves `running: false`.

### A page with no cast was thrown away

The hit test was `title_jp or actresses`. A page carrying a date, cover, tags and seller but
no performer failed it, so those fields were discarded, a stub row was written, and
`fc2db_at` was stamped — meaning "Scan missing" would never come back for it. The test is now
`_has_fields()`: anything the parser actually returned counts. `{}` and `_missing` stay absent.

### One progress dict, two passes

`scan_library()` reset `hits` but not `absent`/`failed`, so a titles-only run reported the
*previous* fc2ppv-db run's numbers as its own. `scan_fc2db()` then reset `hits`, so a combined
scan's "Done — N updated" dropped everything the titles pass wrote. Both now reset what they
own, and a `hold` flag keeps `hits` additive and `running` true across the hand-off — closing
the window where a 1.2 s poll painted "Done" mid-scan.

### The player scan no longer steals the resolver

`scan_fc2db`'s `finally` calls `solver_release`, which destroys the shared `vault-fc2db`
session. A player click during a library pass therefore cost that pass a cold Chromium, and
both wrote the catalog uncoordinated. A one-code lookup is now refused while a library scan
is running, with the reason shown.

### Fold by actress applied rows the dialog never showed

Organize was switched to an allow-list; fold was not. It applied every move whose id was
absent from `skip`, and the client can only send ids it rendered — so past `ORG_CAP` the
unrendered rows moved anyway. Fold now takes the same `allow` list, and both dialog footers
stop claiming hidden rows will run.

### Smaller

- **The scan checkbox counted the wrong set.** It showed rows with an empty actress name; the
  server selects on `fc2db_at`. A folder-named movie with no stamp *is* fetched and a nameless
  one with a stamp is *not* — the label promised the opposite of both. The preview now carries
  `fc2db_read` and the count matches what will run.
- **Saving a cookie wiped the User-Agent.** The form always posts `ua`, and `secret_set("")`
  deletes the Keychain item. Blank is now skipped.
- **The source toggles did nothing.** Settings wrote `sources.json`; nothing read it.
  `scan_code(sources=...)` honours it, `enabled_sources()` supplies it, and the stale comment
  promising a "generic title fetch" for custom rows is gone — there is no such fetch.
- **A failed code no longer rides along.** `scan_fc2db` rolls back and records `code: repr(exc)`
  instead of swallowing it, and portraits download *after* the commit rather than holding
  SQLite's write lock through a 20 s HTTP call.
- **`make_release.sh` shipped REVIEW-2.md** — it removed only `REVIEW.md`. Now `REVIEW*.md`.
- The user guide's §8 claim that the toolbar's **All movies** re-reads every fc2ppv-db page
  was wrong; that is **Settings → Scan all**. Both are now described accurately, along with
  how the player button differs.

### Left alone, deliberately

The review's "one pipeline for the three scan buttons" is a refactor, not a defect; the
semantics are now aligned (`missing` = never read, everywhere) and the remaining differences
are documented rather than hidden. `rebuild_index()` still runs on the preview request — that
walk is what makes newly-dropped movies appear, which is the point of the button. `ORG_CAP`
(4,000) is no longer dangerous now that both apply paths are allow-lists; it remains a
discovery limit, and the library is 3,533.

14 tests (110 total); all 14 fail against the previous build.

## 1.4.0 — release

**FlareSolverr is documented as what it is: optional, and yours to install.** The README now has
an *Optional: FlareSolverr* section under Requirements saying plainly that Vault neither bundles
nor starts it, that it exists to serve exactly one source (fc2ppv-db, which supplies the cast),
and that pasting a browser session is the no-extra-software alternative. It links upstream for
install instructions rather than reproducing them, and states the two constraints that actually
bite: it has to egress through the same public IP as Vault, and Vault only accepts a resolver on
loopback or a private address because the server has no authentication. Three troubleshooting
rows and a pointer in the user guide match.

Collects everything since 1.3.46 into a shippable build. `serve.py` now carries
`VAULT_VERSION`, the boot banner states it, and `make_release.sh` writes a `VERSION` file from
that one source.

**The catalog gained two columns**, so the release script had to learn about them. `actress_src`
marks a hand-set performer and `fc2db_at` records when a page was read — both are personal
signal, so an RC build now clears the hand-edit flags and replaces the scan timestamps with a
flat `'catalog'` marker (keeping "this page has been read", which saves a recipient hours).
Two new verify probes fail the build if either survives.

**Also in the build:**

- The 96-test suite ships. `helpers.load()` accepts the dev layout (`webui/serve.py`) and a flat
  release, so the shipped suite runs where it is shipped — verified: 96 pass inside the RC.
- `refolder_fc2.py` ships; the cleaner tests exercise it and it was missing.
- The anonymizer covered only `"$OUT"/*.py`, so a path written into the README or a test walked
  past it and only the final verify gate caught it. It now covers the shipped `.md`, `.sh`,
  `docs/` and `tests/` files too — and the two real leaks it was hiding (a library path in
  `README.md`, a resolver address in `test_serve.py`) are fixed at the source.
- `docs/REVIEW.md` no longer ships: working notes, not user documentation.

**The manual is current again** — `docs/USER_GUIDE.md` covers the a/s/d shortcuts, layered Esc,
amber unconfirmed markers and ✓ Confirm, the fc2ppv-db pass in both Scan buttons, what the
updated / not-in-fc2ppv-db / could-not-be-read counts mean, the source-precedence rules, the
"no performer listed" vs "not checked yet" line, and the open-file rule when deleting.

Verified by building and running it: RC verify clean, 96 tests pass inside the build, and the
server boots from the bundled catalog and identifies a movie dropped into an empty library.

## 1.3.56

### An empty page is an answer, and now it is remembered

The 450-movie backlog scan finished `341 updated, 109 not in fc2ppv-db, 0 failed` — and then
113 movies were still marked "never checked". `fc2db_at` was stamped inside `_apply_fc2db()`,
which only runs on a hit, so every code the site has no page for stayed unstamped and every
future scan would re-read all of them. Five minutes of resolver time per run, growing with the
library.

`_stamp_fc2db()` is now its own helper and the absent branch calls it too. A transport failure
is deliberately **not** stamped — a resolver that was down has to be retried, unlike a page
that simply is not there. The "All movies" scope still re-reads everything on demand.

Two tests pin both halves (96 total). The 114 already-asked codes in this catalog were stamped
by hand, so nothing is left falsely pending.

### What the scan actually found

341 pages read, and the library gained **3** performers. The residue really was the residue:
of 513 movies still without an actress, **400 are confirmed to have nobody listed on
fc2ppv-db** and the rest are new arrivals. Automatic identification is essentially done here —
what is left is hand work, and the player now says which is which.

## 1.3.55

### Saying why a movie has no performer

FC2-PPV-4988506 looked like a resolver failure. It was not: the page was read at 15:48:48, and
its title, 14 tags, cover and date all landed. fc2ppv-db's own page for that code says, in so
many words, **"Actresses — No information"**. There is nobody to fetch.

The problem was that Vault could not say so. "fc2ppv-db lists no performer" and "nobody has
ever asked fc2ppv-db" rendered as the same blank, so every unexplained blank looked like
broken plumbing. `fc2db_at` now rides along on each item and the player prints one of:

- `fc2ppv-db · no performer listed` — read on <date>, the site has nobody. Hand-identify or
  leave it.
- `fc2ppv-db · not checked yet` (amber) — never read; Scan metadata will fetch it.

On this library that splits the 519 unidentified movies into **64 genuinely unknown to
fc2ppv-db** and **455 simply not looked up yet**.

## 1.3.54

### fc2ppv-db is the primary source for the cast, in fact and not just in intent

Audited every field. For **title, release date, producer and cover** fc2ppv-db already wins —
`_apply_fc2db()` overwrites them, so running it after the shell scan always corrects 123av and
ffjav. Tags are additive and always land. Censorship obeys the page unless you set it by hand.
Two places did *not* match the intent:

**1. The lead performer was first-writer-wins.** `UPDATE works SET actress_id=COALESCE(actress_id,?)`
— so a lead guessed from a folder name could never be corrected by the page that actually
knows. Now fc2ppv-db replaces it, except where `actress_src='manual'`.

**2. Worse: scans asked "has no actress?" to decide what to look up.** That quietly made this
source the *last* resort — a movie named by its folder or an import was never offered to
fc2ppv-db at all, so it never got that page's co-stars, tags, cover or date either. "Still to
do" now means **"page never read"**, tracked per movie.

Two columns, added by `_ensure_works_schema()`:

- `fc2db_at` — when the page was last read. Stamped even when the page has no cast, or every
  scan would re-read the same empty pages forever.
- `actress_src` — who set the lead. `'manual'` is never overwritten.

The migration backfills so the first run afterwards stays proportionate: a movie with a cast
row, or one fc2ppv-db itself created, counts as already read. On this catalog it marked
**3,765 rows read and protected 93 hand-set actress links**, leaving **509 to look up** —
against 507 under the old rule, so the change costs 2 extra lookups rather than 3,000.

Catalog backed up to `catalog.db.before-authority` before the migration ran.

Seven tests (94 total); nine fail against the previous build.

## 1.3.53

### Where "not-a-list" came from, and why it could happen

`_scan_library()` took the posted `codes` and did `cl = list(codes)`. Hand that a **string**
and `list()` walks it character by character — so `scan_code()` was called with `"n"`, then
`"o"`, then `"t"`… and each one did `INSERT OR IGNORE INTO works`, creating a catalog row per
letter. `INSERT OR IGNORE` swallowed the repeats, which is why `not-a-list` left exactly eight
rows: `n o t - a l i s`.

The titles on them (`JURA-215 …`, `Caribbeancom …`) came from the old `fetch_ffjav()`, before
the card-scoping fix: a one-letter search returned a page of unrelated hits and it took the
first title and the first date it found. That half is already fixed; the string-exploding was
not.

Three guards, outermost to innermost:

- `/api/scanlib` rejects a non-list `codes` with 400 (and releases the scan slot).
- `scan_library()` raises `TypeError` on a string rather than quietly iterating it.
- **`scan_code()` refuses anything shorter than 3 characters or without two alphanumerics** —
  the row is the actual damage, so the last guard sits where the row is written, not only at
  the callers.
- The walk also skips a folder whose name is under 3 characters; it is a stray directory, not
  a release. (Real non-FC2 codes in the library — `N0627`, `MIFD-711` — are longer, and a test
  pins that.)

The eight rows and their 7 orphaned tags are deleted, backed up to `junk-code-rows-backup.json`
first.

### "Scan metadata" in the player looks up the actress too

Same gap as the toolbar button in 1.3.50, one movie at a time. `_scan_one()` now runs the
fc2ppv-db lookup after `scan_code()`, through the configured transport, using a **local**
progress dict so it cannot disturb a scan running in the background. Because it is one
deliberate click it looks up every time, not only when the performer is missing.

On a hit the client reloads from the server instead of patching the four title fields — the
cast is written straight to the catalog and the item has to come back whole. A miss says
*"not in fc2ppv-db"*; an unreachable resolver says so instead of silently doing nothing.

Verified both ways: FC2-PPV-4972300 came back with Kugaya Megumi as `main`, 8 tags, date and
censorship; FC2-PPV-3096419 (one of the soft-404 codes) reported `not in fc2ppv-db` and wrote
nothing.

Four tests (89 total); two fail against the previous scanner.

## 1.3.52

### _needs_review is a holding pen, not a movie

It sits at the library root with nine loose, un-coded files in it. The walk saw a directory
that directly holds video, so it indexed the whole thing as one release whose code was
literally `_needs_review` — a catalog row, a card in the grid, and a wasted fc2ppv-db lookup on
every scan.

- Added to `FOLD_RESERVED` in `serve.py`, so the walk never descends into it.
- Added to `SPECIAL_DIRS` in `organize.py`, so the organizer leaves it alone too. The two sets
  stay separate on purpose: `FOLD_RESERVED` also lists staging folders the organizer is
  supposed to tidy.
- Dropped the stale `works` row (no tags, no cast, nothing else referenced it).

The files themselves are untouched — all nine are still there. The index went 3,521 → 3,520.

Three tests (85 total), all failing against the previous skip list.

## 1.3.51

### fc2ppv-db answers "not found" with HTTP 200, and we were storing it

Chasing why the toolbar scan "returned no results", the scan log turned up something worse than
no results: **453 hits on 511 codes, but only +7 movies identified**. Fetching one of those
pages settled it. For an id it does not have, fc2ppv-db serves its bare site shell with
**status 200** — `og:title` is `FC2PPV Database`, `og:image` is one shared placeholder, no video
link, no cast, no `mosaicStatus`.

`parse_fc2ppvdb_video()` read that as a movie. `title_jp` came back truthy, `scan_fc2db()`
counted a hit, and `_apply_fc2db()` wrote it. **52 catalog rows were titled "FC2PPV Database"**
and 63 carried the placeholder cover. (The 1.3.48 404 handling never fired here — nothing ever
returns 404.)

- The parser now rejects the shell: a site-name `og:title` is dropped, the `opengraph-image`
  placeholder is never stored, and a page with no title, cast, date, cover or `mosaicStatus`
  returns `{}` — so it is counted **absent** instead of found. `mosaicStatus` counts as proof
  the page was real, since the shell has none.
- The 52 titles and 63 covers are cleared. Rows backed up to
  `placeholder-rows-backup.json` first. Censorship was left alone: `censorship_src` was NULL on
  all 52 and the "uncensored" came from the title harvest, not from these pages.
- Verified on FC2-PPV-1088107, which produced a bogus hit before: now `hits 0, absent 1`, and
  the row stays empty.

### "Test connection" was doing more than testing — you were right

In `solver_get()`, an exception from `_solver_ensure()` returned a hard failure instead of
retrying, and `sessions.create` had a 30 s timeout. A freshly started FlareSolverr can take
longer than that to spawn its first Chromium: the call times out, but the resolver finishes the
session anyway — so pressing **Test connection** absorbed the cold start and the next scan found
the session already there. That is exactly what you observed. The create timeout is now 90 s and
a failed ensure retries instead of giving up.

### A skipped fc2ppv-db pass no longer skips quietly

`_fc2db_ready()` is probed fresh at scan start rather than from the 30 s reachability cache (the
modal can sit open while the resolver comes up or goes down), and when the pass is skipped the
reason lands in `PROGRESS.note`, shown in the panel and as a toast. Before, a scan started while
the resolver was down ran titles-only and reported plain success.

Four tests (82 total); three fail against the previous parser.

## 1.3.50

### "Scan library" now fetches the actress too

The toolbar button ran `scan_code()`, which only knows 123av (English title) and ffjav (JP
title, cover, date). fc2ppv-db — the only source that has the **performer** — lived solely
behind Settings, so the obvious button never filled the field people actually want.

`/api/scanlib` now runs a second pass after the titles pass, through whichever fc2ppv-db
transport is configured (FlareSolverr or the saved cookie):

- It visits **only the selected codes that still have no performer**, resolved from the
  catalog rather than the in-memory index, so re-pressing the button stays cheap.
- It is skipped, not failed, when fc2ppv-db is not reachable — 123av and ffjav never needed
  it, and the scan must not become dependent on a resolver being up.
- The modal shows it as a checkbox with the count it would visit (*"Also look up fc2ppv-db for
  the actress — 89 still without one"*), disabled with the reason when it cannot run. The
  lookup is ~3 s per movie, so that number is the honest cost estimate, and it is opt-out.
- `PROGRESS` carries a `phase`, so the bar says `Titles · 12/40` then `fc2ppv-db · 3/9`
  instead of appearing to restart. `running` is held across the hand-off; otherwise the poller
  saw the gap between the two passes and reported the whole scan finished.

Verified end to end on one movie: FC2-PPV-4977133 came back with its title, release date,
censorship, 12 tags and Takase Kasumi linked as `main`.

Three tests (78 total) cover the second pass's code selection, including the chunking a
whole-library run needs — SQLite caps host parameters per statement and this list can be 4,000
codes long.

## 1.3.49

### Deleting the movie you are watching no longer copies it

Deleting FC2-PPV-4973873 hung the dialog for minutes and left **two** 2.72 GB copies of it in
`_vault_trash`. The chain:

1. The player was still streaming the file, so the server held an open handle on it.
2. This SMB share refuses to rename a folder while a file inside it is open — `os.rename`
   returns `EACCES`. (Measured on the share: a plain folder rename takes 0.375 s; the same
   rename with one open file inside fails instantly with errno 13.)
3. `shutil.move()` swallows that and **copies** instead. 2.7 GB over SMB, with the HTTP
   request held open the whole time — hence the stuck "deleting" modal.
4. A second click found the source still there and the destination already created, so it
   timestamped the name and copied the whole movie a second time.

Three fixes:

- **`_rename_or_explain()` replaces `shutil.move()`.** It renames, falls back to a copy only on
  `EXDEV` (a genuinely different volume), and turns `EACCES`/`EPERM`/`EBUSY` into
  *"… is still open — close the player and try again."* A trash move is now instant or it is an
  error; it is never a silent multi-minute copy.
- **The player lets go of the file before the request.** `deleteMovie()` pauses the video and
  drops its `src` first, so the handle is gone before the rename is attempted.
- **One delete at a time.** `_TRASH_LOCK` makes a second click return `409` instead of starting a
  parallel move, and the target list is re-checked inside the lock.

The delete itself had completed, for the record: the catalog rows and the library folder were
gone, and only the browser's cached `/api/data` still showed the movie.

Four tests (75 total); they fail against the previous `serve.py`.

## 1.3.48

### "Not in fc2ppv-db" is not "Cloudflare failed"

A scan reported `457/457, 21 updated` and said nothing about the other 436, which reads like
the Cloudflare bypass silently gave up. It had not. Two changes so the next scan answers the
question itself.

**A 404 is now a miss, not a failure.** `solver_get()` accepted only `solution.status` of 200 or
`None`; anything else became *"Cloudflare check was not solved"*, destroyed the FlareSolverr
session and retried. So a code the site simply does not carry cost a fresh challenge, and three
such codes in a row hit the `streak >= 3` guard and aborted the whole scan — on a resolver that
was working perfectly. A 404/410 with no challenge in the body now returns cleanly, keeps the
session, and does not count toward the abort streak. `_get_cf()` returns `(html, status)` for the
same reason on the cookie path, where a 404 used to surface as *"no response from fc2ppv-db
(network, or Cloudflare refused)"*.

**The scan counts the three outcomes apart.** `PROGRESS` gained `absent` and `failed` beside
`hits`, and the scan panel now ends with *"Done — 21 updated, 436 not in fc2ppv-db, 0 could not
be read."* The connection test says `fc2ppv-db has no page for <code>` instead of implying the
resolver is at fault.

Three tests cover it (71 total); all three fail against the previous scanner.

## 1.3.47

### Esc closes one layer, not all of them

Esc did already close the player and the actress sheet — but it closed *both*, in one keystroke.
Open a movie, click the actress to see her filmography, press Esc, and you were back on the grid
instead of back on the movie. `escTop()` now walks the stack and consumes exactly one level:

confirm dialog → marker editor → fullscreen (left to the browser) → column menu → actress sheet →
settings / organize / enrich / scan → import (never while it is writing) → player.

Two things fell out of it:

- Settings, Organize, Enrich and Scan had no Esc at all; they do now.
- Esc inside the metadata editor called `openPlayer()` to discard the edit, and the old global
  handler then closed the player it had just reopened. The editor now stops the event.

### Unconfirmed markers look unconfirmed

An AI pre-tag was a 1 px dashed grey border — invisible at a glance on a 38 px chip. It is now an
amber dashed ring with a faint amber glow, and the same amber shows on the scrubber tick, in the
marker editor's source line, and as a small `AI` badge next to the label overlay.

Amber rather than red: red is this app's destructive colour (delete, danger), and an AI suggestion
is *unreviewed*, not *wrong* — most of them are right. Put a red ring on every pre-tag and within a
day you stop seeing red. A white fill was the other option; it would have fought the per-label icon
colours, which are picked for a dark chip. The bottom edge keeps its label colour either way, so a
chip still tells you what it thinks it is while telling you nobody has agreed yet.

## 1.3.46

### A test suite

`tests/` — 68 tests, standard library `unittest`, no dependencies:

```
python3 -m unittest discover -s tests
```

Everything runs on temp directories and temp databases; no test touches the real library,
`db/catalog.db` or `webui/cache/`. Coverage is deliberately narrow: every case is something that
actually broke — the age gate stored as metadata, censorship read from stray page text, the ffjav
date taken from another movie's hit, an ambiguous alias merging two performers, `_Duplicates`
walked back in, a short walk replacing a good index, one code in two folders sharing an identity,
a merge dropping the portrait and orphaning cast rows, the cleaner deleting `.scenes.json`
sidecars, an unreadable file making a folder look smaller, and organize applying rows the preview
never showed.

Validated by running the suite against the pre-fix copy of each module: **24 of the 68 fail on the
old code**, and the failures match the bugs they describe.

## 1.3.45

### Toolbar "Scan library" writes the database the UI reads

`scan_library` was the only scraper that opened its own connection from `scan.DB`, the path that
module resolved when it was imported. Every sibling — `scan_code`, `scan_fc2db`,
`backfill_wishlist`, `retag_all` — takes the caller's connection.

In this dev layout both paths are the same file, so nothing was visibly wrong. In the packaged
app they are not: `serve.py` copies the catalog into the writable support folder under
`VAULT_DATA` and serves that, while `scan.DB` still points inside the read-only bundle. A toolbar
scan would show progress, swallow its per-code exceptions, and change nothing the UI would ever
read.

`scan_library(codes, ..., con=None)` now accepts a connection and only closes one it opened
itself; `serve.py` hands over its own. Reproduced with two databases: without a connection the
write landed in the bundle copy and the served copy stayed empty; with it, the write lands where
the UI reads.

## 1.3.44

### No more third availability value

Two inserts wrote `availability='owned'`: the folder-actress capture and the organize modal's
manual row. Nothing else in the app knows that value — disk reconcile and the wishlist query only
handle `available` and `missing` — so a row left at `owned` was neither a library item nor a
wishlist ghost until some later `enrich` happened to repair it.

Both now write `'available'`, which is what they mean (they already set `in_library=1`). Any row
still stuck at `owned` — from an older build or another machine's catalog — is normalized at
startup: on disk becomes `available`, otherwise `missing`, with a log line.

Your catalog had none left; verified against a copy with 5 planted rows, which normalized
correctly in both directions.

## 1.3.43

### ffjav no longer takes the release date from someone else's movie

`fetch_ffjav` searches ffjav.com and reads each field with a page-wide regex. The cover and title
were checked against the code, but the date was simply the **first `YYYY-MM-DD` anywhere on the
page** — and it was returned even when the title had been rejected as unrelated. `scan_code`
writes that date whenever `release_date` is empty, so a wrong date could be stored for a movie
that is not even listed there.

Each hit lives in its own `<div class="card mb-3">`. The scraper now finds the one card
containing this code and reads cover, title and date from that card only; no matching card means
no data. If the site's markup changes, it falls back to the whole page but still requires the code
to appear.

Same inputs, two results with ours second: **old → `2019-01-01` (the other movie's date, with no
title); new → `2024-06-30` with the right title.** With our code absent entirely: old still
returned `2019-01-01`, new returns nothing. Live pages are unchanged (`FC2-PPV-3184182` →
2023-02-13, `FC2-PPV-1668475` → 2021-02-04).

## 1.3.42

### Censorship comes from the site's own tag

With `mosaicStatus` absent from real pages, the tag list is the dependable signal — and it checks
out: of 518 works whose Japanese title says 無修正, **every single one** carries the Uncensored
tag, and none lacks it.

Order of trust: `mosaicStatus` when the page has it → the canonical tags (`Light Mosaic` →
censored, `Uncensored` → uncensored) → otherwise the column is **left as it is**. Deriving the
tags through `_canon_tag` means all twelve raw spellings the translation table knows (無修正, モ無,
藻無し, 薄モ, Uncut …) work, and new ones work automatically.

A value you set in the editor still wins over everything.

**Backfill:** the 13 rows where the tag and the column provably disagreed are corrected — 6 works
tagged `Light Mosaic` were stored as uncensored, and 7 tagged `Uncensored` were stored as censored
(two of them say 【無】 or （無）in their own titles). Tag and column now disagree nowhere. The
2,247 works with no tag either way keep whatever they had, rather than being invented one way or
the other.

## 1.3.41

### Censorship is read from the page data, and your own setting sticks

`parse_fc2ppvdb_video` decided a movie was uncensored if the **word** "Uncensored" — or the token
`"NONE"` — appeared anywhere in the HTML. Both occur in ordinary page chrome, tag lists and
translation strings, so a censored release could be stored as uncensored. `_apply_fc2db` then
overwrote `works.censorship` on every scan, including over a value set by hand in the editor.

- Censorship now comes **only from `mosaicStatus`**: `FULL`/`THIN` → censored, `NONE` →
  uncensored, field absent → the column is left alone.
- A value set in the editor is recorded as `censorship_src='manual'` (new column, added
  automatically at startup) and a scrape will not overwrite it. Without that mark the scrape
  still wins, as before.

Old behaviour, same inputs: a censored page that merely contained the word was already right by
luck, but a page with **no** `mosaicStatus` was stored as *uncensored* — that one is now left
untouched.

## 1.3.40

### Filters coalesce instead of re-rendering on every keystroke

Search, the actress box, the studio box and the duration/age sliders each called `render()` on
every input event. `render()` filters, sorts, clears the grid and rebuilds the first 120 cards —
so a nine-letter search did that nine times, and each wipe threw away every card the chunked
renderer had mounted during a long scroll.

Those five inputs now share a 150 ms debounce. Slider labels still update on the same frame you
drag them; only the grid rebuild waits.

Measured: typing nine characters at 30 ms intervals → **1 render instead of 9**; dragging the
duration slider through five positions → 1 render, with the label tracking every step. Typing
slower than the window still renders per keystroke, so nothing feels delayed.

## 1.3.39

### Studio search filters as you type

`#studioInput` wrote every keystroke into the filter, but the test was `it.producer !== F.studio`
— an exact, case-sensitive match. So the grid went empty the moment you typed the first letter and
only came back if what you typed ended up equal to a producer's full name. The actress box has
always matched partially; the studio box now does the same, case-insensitively and anywhere in the
name.

Typing "K" → 246 matches, "KIN" → 202, "KING P" → 199; "power" (a word from the middle) also
finds those 199, and lower case works.

## 1.3.38

### A failed ffprobe is no longer cached forever

`probe_code` stored whatever it got, including the all-`None` dict a timeout, a missing `ffprobe`
or an unreadable file produces. The next request hit that cache and never retried, so the movie
showed no duration or resolution until the probe cache was cleared by hand. Nothing invalidated an
entry when the file changed either, so a replaced encode kept the old duration.

- **A failed probe is not cached** — the code stays absent and is retried next time.
- **Entries carry the size and mtime of the file they measured** and are re-probed when either
  changes. Entries written before this (no signature) are still honoured, so nothing re-probes
  needlessly.
- **Failed entries already in the cache are dropped on load** — 4 were found here.

Verified end to end on a generated clip: probe → cached with a signature; re-encode the file at a
different size and length → re-probed (4 s / 640x480, not the stale 2 s / 320x240); corrupt the
file → not cached, so it retries.

## 1.3.37

### A web page you visit can no longer drive this server

The server has no auth and binds `0.0.0.0` — a deliberate choice for a LAN tool — but two details
were wider than that. `do_OPTIONS` answered **every** path with `Access-Control-Allow-Origin: *`
and allowed POST, so any site open in your browser could preflight and then call delete, organize,
import or setlibrary. And `/api/open` / `/api/reveal` launch an application on the Mac; the
endpoint list said localhost, the handler never checked.

- **CORS is limited to `/api/stash`**, the one endpoint meant for another origin. Every other
  preflight gets a plain 404 with no CORS headers.
- **A POST whose `Origin` is not this host is refused with 403.** Browsers send `Origin` on
  same-origin POSTs too, so the page itself is unaffected, and tools without an `Origin` (curl,
  scripts) still work.
- **`open` / `reveal` require a loopback or private-network client.** The phone keeps working;
  anything routed in from outside does not.

Verified: preflight on `/api/deletemovie` → 404 with no allow-origin header; cross-origin POST to
`/api/deletemovie` and `/api/setlibrary` → 403; the page's own POSTs and `curl` → unaffected.

## 1.3.36

### A failed history migration no longer deletes the only copy

Favorites, played marks and ratings live on the server, and a browser holding legacy
`localStorage` history uploads it once and then forgets it. That upload was never checked:
`fetch` does not throw on HTTP 500 and the `catch` swallowed network errors, so the code set
`vault_ud_migrated` and removed `vault_fav`, `vault_seen`, `vault_afav` and `vault_rating`
regardless. If the post failed, the local copy was gone and the server never had it.

- The keys are deleted and the flag set **only after the server confirms** (`res.ok` and no
  `{"ok": false}`). Otherwise everything is kept and the migration retries on the next load,
  with a toast saying so.
- **`udPost` reads its response too.** Every later favorite, played mark and rating was
  fire-and-forget, so a rejected write left the UI showing a change the server never recorded.
  A failure now says "Not saved — the server did not record that change".

Verified in the browser with a stubbed 500: keys kept, flag unset, retry pending — where the old
code, run side by side on the same failure, deleted both the favorites and the ratings.

## 1.3.35

### Two jobs can no longer start, and the index is published in one step

- **"Already running" was checked before the flag was set.** Import, the fc2ppv-db scan, the
  wishlist backfill and the metadata scan all read `PROGRESS["running"]` in the request and only
  set it inside the worker they then started, so two quick clicks both passed and two scrapers
  wrote to SQLite through one shared progress dict. The slot is now claimed in the request thread
  under a lock, and released in a `finally` so a worker that dies early cannot wedge it.
  Verified: 8 simultaneous scan requests → **1 started, 7 refused with 409**.
- **`STATE` was published in five separate assignments**, so a request arriving mid-swap could see
  the new grid with the previous path map. It is now one `STATE.update()` under a lock.
- **Overlapping rebuilds raced.** Boot, `/api/rescan`, organize, import and delete can all rebuild
  at once, and whichever finished last won — even if it started first and was reading an older
  filesystem. Each rebuild takes a sequence number and a result older than what is already
  published is discarded. Verified: 6 overlapping rebuilds with 419 concurrent reads — no torn or
  backwards state, and the log shows the stale results being dropped.

## 1.3.34

### /api/data stops redoing work it already did

Three wastes on the hottest endpoint (6 MB of JSON, rebuilt from a stat of every sidecar on the
share):

- **The gzip was recomputed for every request.** The payload is byte-identical between requests,
  so compressing it again cost ~70 ms of CPU each time for the same 1 MB. The compressed bytes are
  now cached next to the raw ones and dropped together.
- **Any POST threw the cache away**, including ones that cannot change what the projection says —
  opening a file in the player, revealing it in Finder, testing the fc2ppv-db connection, reading
  progress, previewing organize or dedupe. Those paths now leave the cache alone; anything that
  really changes state (markers, tags, actress edits, deletes, rescan) still clears it.
- **Two overlapping cache misses both did the full build.** One thread builds now and the rest
  wait for it.

Measured on a 4,107-item library: a warm gzipped request went **71 ms → 2 ms**, and a request
after a no-op POST **121 ms → 0 ms**. Eight concurrent cold requests complete in 0.41 s total
(one build, not eight). The gzipped body decodes byte-for-byte identical to the plain one.

## 1.3.33

### Organize applies what you saw, and only what you saw

The preview shipped at most 4,000 rows for selection, but apply rebuilt the plan and ran every
action whose id was **not** in the skip-list. Rows past the cap were never sent to the browser, so
they were never in the skip-list, so they ran unseen. Apply also walked the library again, so the
plan could differ from the one on screen.

- Apply now takes an **allow-list**: only the rows that were displayed and left ticked run.
- The preview returns a **plan fingerprint** and apply sends it back. If the library changed in
  between, nothing runs and the request is refused with **409** and "run the preview again" —
  the modal reopens with a fresh plan.
- When the plan is larger than the display cap the preview says so: *"Showing the first N of M
  changes — only what is listed here will run; re-open afterwards for the rest."*

`apply_plan(library, skip=...)` still behaves as before for the old call style.

## 1.3.32

### Import can no longer delete the library copy and then fail to replace it

`REPLACE TARGET` deleted the library folder and *then* moved the bigger source in. Any failure in
between — a full disk, an SMB hiccup, a destination that already existed (which `_move` swallowed
silently) — left **nothing**. Reproduced against the old code: with the move failing, the library
folder was gone and only the source remained.

- **Copy, verify, then swap.** The source is staged beside the target as
  `<name>.incoming-<pid>`, its byte count is checked against the source, and only then is the old
  copy deleted and the staged folder renamed into place. The source is removed last. If the staged
  copy is short, or the old copy will not delete, nothing is changed and the row fails loudly.
- **`_move` raises on a destination collision** instead of returning quietly — that silent return
  also marked the row successful, so the catalog claimed a movie was in the library when it was not.
- **An unreadable file makes a folder's size unknown**, not smaller. A short total used to select
  `REPLACE TARGET` and delete the good library copy; such a row is now skipped and reported.
- **A code found in two library folders is skipped** rather than compared against whichever folder
  the index happened to keep last.

## 1.3.31

### The download cleaner can no longer eat sidecars — or the library

`rename_fc2.process_folder` deleted every file that was not a video and every sub-directory,
unconditionally. That is fine on a fresh download full of ads, but `refolder_fc2.py` calls the same
function **and defaulted its root to the live library**, so running it with no argument would have
deleted all 237 `.scenes.json` sidecars — 1,123 hand-placed markers — plus subtitles and posters.

- **Companion files are kept**, mirroring `organize.py`'s KEEP_EXT and adding `.json` for the scene
  sidecars: subtitles, nfo, posters and `.scenes.json` all stay.
- **A sub-directory is only removed after a walk proves** it holds no video and no companion file.
  A real `part2/` folder now survives; an `ads/` folder still goes.
- **`refolder_fc2.py` has no default root.** The path must be given, and pointing it at the
  configured Vault library is refused unless `--i-know-this-is-the-library` is passed.

## 1.3.30

### Orphaned catalog rows cleaned up, and the leak closed

Deleting an actress removed her aliases and her record but **left her links behind**, and a dead
`fc2ppvdb` link is not harmless: the scanner resolves a uuid through that table, so it could hand
back the id of an actress who no longer exists — which is then written onto a movie, leaving a
title pointing at nobody.

- `_delete_actress` now removes `links` and `crawl` rows too.
- The scanner's uuid lookup joins `actresses`, so a stale link can never resolve.
- Cleaned the existing damage: **59 orphaned links, 1 orphaned alias**, and one work
  (`FC2-PPV-4967569`) whose `actress_id` pointed at deleted actress 1464 — now cleared, so it
  shows as unidentified instead of silently blank. `PRAGMA integrity_check: ok`.

## 1.3.29

### The scanner now records co-stars, and will not fold two people together

Three gaps in how a scraped page becomes actress data:

- **The cast table was never written.** Only the lead reached `works.actress_id`; every other
  performer on the page was parsed and thrown away, so no scan could ever add a co-star credit.
  A page naming **several** performers now replaces that code's cast (it is authoritative);
  a page naming **one** only adds, because it cannot tell "she is the only one" from "only the
  lead is listed" — and about 4,100 cast rows here came from elsewhere.
- **`actresses.fc2ppvdb_uuid` was never filled.** The uuid only went into `links`, while the
  sidebar uses the column to tell apart two performers with the same name. It is now back-filled
  on a uuid match and set on a newly created record, and a uuid is matched against both places.
- **An ambiguous alias could merge two people.** Stage names like りん, ほのか or ゆき are held by
  several performers; matching on one folded a new person into whoever had it, and the page's
  aliases were then copied onto that row, making it permanent. An alias now only matches when it
  belongs to exactly one actress, and the page's aliases are grafted on only when identity is
  certain (a uuid match or a record we just created).

Note what was NOT the problem: the matcher does find an existing performer by name — verified
against the live catalog. The 126 `source='costar'` stub records came from a one-off script that
is no longer in the tree, not from the scanner.

## 1.3.28

### Merging two actress records no longer loses the portrait or the co-star credits

`dedupe.merge_group` copied text columns onto the target and then deleted the source row. Three
things fell through:

- **`image_blob` was never copied**, so folding in the record that happened to hold the portrait
  threw the photo away. (It also could not have worked as written: the column list used
  `NULLIF(col,'')`, which is a text test, not a blob one.)
- **`work_actresses` was never repointed.** Those rows kept the deleted id, and since the schema
  has no enforced foreign keys the delete succeeded quietly — the co-star credit then resolved to
  nothing and vanished from the UI.
- **`name_en`, `fc2ppvdb_uuid`, `archive_id`, `censorship` and `source` were not carried over**,
  though the sidebar uses the uuid to tell apart two people with the same name.

All of these now transfer, empty-target-only so nothing is overwritten. The cast table is moved
with `UPDATE OR IGNORE` and the leftovers deleted, so a work both records appear on keeps exactly
one row — promoted to `main` if either record was the lead. Columns are filled **after** the source
row is deleted, because `archive_id` is UNIQUE and copying it while both rows existed would raise.

Verified against a copy of the live catalog: merging record 371 into 18 previously lost a
13,911-byte portrait and left 1 orphaned cast row; it now keeps the portrait and moves the credit,
with no orphans.

## 1.3.27

### One code is no longer assumed to be one file

When the same code existed in two folders, both cards stayed in the library but everything that
touched a file looked the code up once: playback followed the folder the walk saw first, the side
panel followed the last one, the catalog overlay reached only the first (so the other card showed
tags but no title or actress), and deleting either card trashed **both** copies.

Every item now carries a **uid**, a stable id for one folder on disk. It is simply the code when a
code has one folder — which is the whole library today — so URLs, bookmarks and the thumbnail cache
are unchanged. Only duplicated codes get distinct ids (`CODE~hash`).

- Streaming, thumbnails, open/reveal in Finder, markers and delete all resolve through one helper
  that takes a uid or a bare code.
- The works overlay now reaches **every** copy of a code, not just the first.
- Deleting one copy trashes that folder only, and keeps the catalog row while another copy is still
  on disk. Deleting the last copy purges the row as before.
- The browser keeps a `BYUID` map beside `BYCODE`, and cards carry both ids: files follow the uid,
  while per-code data (favorites, played, ratings, tags, actress) stays keyed by code.
- A uid carries its `~suffix` only while the code is duplicated, so a stale link falls back to the
  bare code instead of 404ing.

## 1.3.26

### A bad walk can no longer erase the library

`os.walk` silently skips directories it cannot read, so an unmounted share, a permission error or
a half-finished walk returned a SHORT list — and that list was written straight to
`cache/index.json` and swapped into the live state. Movies disappeared from the grid until some
later walk happened to succeed, and because availability updates are one-way they did not even
come back as wishlist ghosts.

The walk now reports what went wrong, and a result is only allowed to replace the index when it is
believable. A scan is **refused** when:

- the library folder is not there at all (share unmounted),
- any directory failed to read, or
- it found fewer than half the items we already knew about (and we knew about at least 20).

A refused scan keeps the last good index, writes nothing to the cache, logs
`[scan] REFUSED to replace the index - <reason>`, and the page shows the reason as a toast instead
of quietly losing movies. A genuine deletion still goes through.

## 1.3.25

### Five fixes from the code review

- **The player no longer leaks per open.** `setupScenes` added a `ResizeObserver` on the seek bar
  and a document `fullscreenchange` listener, and `closePlayer` removed neither — every opened
  movie stayed reachable (Safari also kept the decoder). Both now live on one session object and
  are torn down on close.
- **`_Duplicates` is skipped again.** The walk compared raw directory names against a lowercase
  set, so the capital-D folder organize creates was scanned. A quarantined copy could become the
  one that plays. Now compared case-insensitively.
- **`do_POST` answers with JSON 500.** Only `json.loads` was wrapped; a locked database or a bug
  dropped the socket. It now matches `do_GET`.
- **Cookie mode sends `age-verified` and aborts on the 18+ page.** Without it every page parsed to
  `{}` and counted as a normal miss, so a scan walked the whole library recording nothing.
  A challenge or age gate now returns an error and stops the loop, as the solver path already did.
- **The NUL byte in index.html is gone** (`a.code||""`), so grep and ripgrep can read the file
  again instead of calling it binary.

## 1.3.24

### A reload no longer loses sight of a running scan

The scan runs in its own thread on the server, so reloading the page (or closing the browser, or
switching device) never interrupted it — but nothing re-attached to it afterwards, so the counter
vanished and the button looked idle while work continued. The page now asks `/api/scanprogress` on
load and resumes showing progress if a scan is running.

## 1.3.23


## 1.3.22

### FlareSolverr path tuned

- **The session is created once, not per page.** `sessions.create` ran before every fetch; it is
  now remembered and only re-issued after a failure cleared it.
- **No courtesy sleep in resolver mode.** The 0.4 s pause between codes was sized for the cookie
  transport. Through FlareSolverr each page already costs ~2 s of real browser time, so the pause
  only slowed scans by ~16%. Cookie mode keeps it.
- **The Chromium is handed back when a scan ends** (`solver_release`), instead of being parked on
  the resolver indefinitely.
- **Settings no longer hangs on a sleeping resolver.** The reachability probe (up to 4 s) is cached
  for 30 s instead of running on every Settings open.
- **The resolver URL must be on your own network.** Vault has no auth and listens on the LAN, so a
  public URL would have let any visitor use the server as a relay. localhost and private ranges
  only.

Measured after the change: ~2 s per page, 10 s for 4 pages, session gone afterwards.

## 1.3.22

### FlareSolverr as an alternative to the pasted session

Settings → Sources → fc2ppv-db now has two ways through the human-check:

- **Browser session** — the existing cookie and user-agent paste, stored in the Keychain.
- **FlareSolverr** — paste the resolver's URL (`http://host:8191`, the `/v1` suffix is optional). Vault sends each video page to that browser and parses the HTML it returns. The clearance stays on the resolver, so it has to run on a machine that leaves through the same public IP as Vault.

Test connection and Scan missing / Scan all follow whichever option is saved. Three failed page loads in a row stop the scan and say why. An 18+ confirmation stops it on the first page, so that gate is never stored as a title. Saving one option does not erase the other.

The site's 18+ button only sets a cookie named `age-verified`. Vault sends that cookie with each FlareSolverr request, so the confirmation happens in the same browser that cleared Cloudflare.

## 1.3.21

### Co-star matches say so, and a/s/d control the player

- **Actress filter:** a card whose match came from a **co-star** now carries a "with &lt;name&gt;"
  badge under the lead's name. Filtering by るりか and getting a card that says "Ai Takanashi" was
  correct — she is in the cast — but it read like a bug.
- **Player keys:** `a` / `s` / `d` = back / pause / forward, replacing `j` / `k` / `l`. Space,
  arrows, `m`, `f`, `t`, `0–9` and `<`/`>` are unchanged.

## 1.3.20


## 1.3.19

### Pictogram icons for the positions

`missionary`, `doggy`, `cowgirl`, `blowjob` and `standing` now use the set2 pictograms from
`webui/icons/`, served by the new `/icons/<label>.png` route (basename-only, so nothing can escape
that folder). They are drawn as a CSS mask rather than an `<img>`, so they take the label's colour
and stay readable in both light and dark themes.

Labels without a PNG keep their built-in SVG. To add one, drop `<label>.png` into `webui/icons/`
and add the label to the list next to `markerIcon()` in index.html.

## 1.3.18

### "Add marker" always means the playhead

All three right-click menus now add the new marker at the **current frame**, and say so:
*＋ Add marker at playhead (12:34)*. Before, only the menu on the video itself used the playhead —
right-clicking a marker chip used that chip's time, and right-clicking the seek bar used the spot
you clicked, which made the placement depend on where the cursor happened to be.

The editor keeps its **⤓ Playhead** button for moving an existing marker to the current frame.

## 1.3.17

### 11 labels: cowgirls folded, three more dropped, cumshot re-used as creampie

- **reverse-cowgirl folded into cowgirl** — 31 markers relabelled, nothing lost. The distinction was
  too fine to train reliably.
- **spooning, sideways and 69 dropped** — 59 markers removed (17 hand-made, 42 AI). Spooning and
  sideways were 3 and 6 examples, far too few, and near-identical to each other.
- **A detected `cumshot` now becomes a `creampie` marker.** The detector is good at finding the
  climax moment even when it names it wrong, and in this library that moment almost always is a
  creampie — so it is no longer suppressed, just relabelled. A `facial-cumshot` or cum-in-mouth is
  not a creampie and stays dropped.

Label set: **5 acts** (fingering, blowjob, titjob, toy, creampie) + **6 positions** (missionary,
doggy, cowgirl, standing, the-snake, scoop-up). Sidecars backed up to
`~/vault-tagger-runs/sidecar-backup-20260925-151409.tar.gz`.

## 1.3.16

### Four labels dropped: anal, cumshot, cunnilingus, handjob

The label set is now **10 positions + 5 acts = 15 labels**. The four were removed everywhere:

- gone from the editor and from the server's accepted labels;
- **690 existing markers deleted** from the sidecars (599 AI suggestions, 91 hand-made) and 165 rows
  from the marker cache. Every sidecar was backed up first to
  `~/vault-tagger-runs/sidecar-backup-20260925-123531.tar.gz`;
- the tagger maps them (and their aliases) to nothing, and P-HAR suppresses all four, so no future
  run proposes them. `creampie` is now the only climax label.

They scored worst in review by a wide margin — cumshot 12%, handjob 18%, cunnilingus 27%, anal 0% —
so this removes roughly 40% of the review queue.

## 1.3.15

### Trash moves are verified and logged

Moving a movie to the trash now counts the files before and after the move. If anything fails to
arrive, the delete aborts with an error instead of reporting success. Every move is appended to
`cache/trash.log` with the source, the destination and both file counts, so a deletion can always
be traced afterwards.

## 1.3.14

### Two more positions: the-snake and scoop-up

**the-snake** (lying flat on the stomach, entered from behind) and **scoop-up** join the label list,
which is now 10 acts + 9 positions = **19 labels**. Both are classes P-HAR already detects, so the
tagger can pre-tag them — until now it threw those detections away.

## 1.3.13

### Unreadable videos fail cleanly instead of hanging the player

The video endpoint sent its `206` headers before opening the file. When the open failed — seen
when macOS revoked a long-running server's access to the network volume (`Operation not
permitted`) — the error was written into a response that had already started, and the player just
spun. The file is now opened first; a failure returns **503 "cannot read video: …"** right away.
If every movie suddenly shows that, restart the server.

## 1.3.12


## 1.3.11


## 1.3.10

### Fewer labels, and the seek bar no longer collapses

- **Dropped from the label list:** kissing, foreplay, deepthroat, masturbation, facial (facial is
  covered by cumshot). With "sex" gone earlier, the list is now **10 acts + 7 positions = 17 labels**.
  Existing markers with a dropped label still display.
- **Narrow player windows:** when the scrubber got squeezed below ~170 px (e.g. a 1024 px window
  without theater mode) it collapsed to 0 px and seeking was impossible. It now moves to its own
  full-width row, the same as on phones, and returns to one row when there's space again.

## 1.3.9

### Scrub while dragging a marker; no more "sex" label

- **Dragging a marker chip now scrubs the video with it** — the player pauses and follows the marker
  frame by frame, so you can drop it exactly where the action starts.
- **"sex" is gone from the label list.** It contradicted the positions (every position *is* sex) and
  would have needed two markers for one moment. Use the position labels instead. Existing markers
  that still say "sex" keep working; only the editor no longer offers it.

## 1.3.8

### Smaller marker vocabulary

The built-in label list is now the **16 acts and 7 positions** only — the state labels (clothed,
undressing, topless, nude) and structure labels (scene, intro, outro, talk) are gone from the editor
and the server's list. Existing markers that use them still show on the timeline; custom labels are
unaffected.

## 1.3.7

### Double-click to skip, scene-to-scene buttons

- **Double-click / double-tap** the video, YouTube-style: **left half −10 s**, **right half +30 s**.
  More quick taps on the same side add up (−20, −30… / +60, +90…), with a "« 10 s" / "30 s »" bubble.
  A single click still plays/pauses (a single tap on a phone still reveals the controls); it now waits
  250 ms to rule out a double click. Double-tap zoom on the video is disabled on iOS.
- **⏮ / ⏭** jump from scene marker to scene marker: ⏮ to the start of the current scene (or the
  previous one when you're right at a start, like chapters), ⏭ to the next one. On a movie without
  markers they skip −10 s / +30 s instead of doing nothing.

## 1.3.6

### Flat player icons

The player's control buttons (play/pause, previous/next scene, volume/mute, fullscreen, theater,
close, ＋) are flat single-colour SVG icons again instead of emoji, which iOS drew as colourful
pictures. The volume icon now also follows the **m** key and hardware mute.

### Player fixes for phones / iPhone

The custom player from 1.3.2 was hard to use on a phone:

- **Seek bar was 0 px wide** — ten controls shared one row. On narrow screens the scrubber now gets
  its own full-width row, and the theater / ✕ buttons are hidden (✕ is the overlay button).
- **A tap paused the video** just to reveal the controls. On touch, the first tap now only shows the
  controls; tap again to play/pause. (Pointer events are used so iOS's synthetic mouse moves don't count.)
- **Fullscreen did nothing on iPhone** (no element fullscreen in iPhone Safari) — it now falls back to
  the video's native fullscreen.
- **Blocked autoplay** showed a stale ⏸ — the button now shows ▶ and the controls stay visible.
- **Empty Info tab** on phones once theater mode had been used — theater mode no longer hides the
  phone's Info / Related tabs.

## 1.3.5


## 1.3.4


## 1.3.3


## 1.3.2

### Scene markers moved onto the player timeline

Scenes are no longer a side list — they're on the **video's own seek bar**, tube-site style. The
native controls are replaced by a custom control bar with:

- **Clickable icon chips above the bar** at each scene (a placeholder icon for now — action-type
  icons come later), packed into rows so they don't overlap; click one to jump exactly there (on a
  cramped/narrow layout the chips step aside for the buttons below). Hovering a chip shows its label.
- **⏮ / ⏭ previous / next scene** buttons — a persistent way to step through scenes without having
  to hit a tiny target.
- Colored **segments on the scrubber** (positions purple, acts pink, states blue, cuts grey), a
  hover **label + time** tooltip, and a "▶ now" badge naming the current scene.
- **＋** adds a marker at the playhead (type a label, Enter); **right-click** a marker deletes it.

Play/pause, mute and fullscreen live in the same bar; every keyboard shortcut still works.

Each chip carries a **symbolic icon** (a clean, original glyph set — lips for oral, a droplet for
cumshot, `»` for doggy, and so on; unknown types get a neutral dot). Icons inherit the category
color and can be refined per action type later.

### Theater mode

A **▭ theater toggle** (also the **`t`** key) hides the filmography rail and info panel so the
video — and the scene bar with it — go **full-width**, which is where the chips have room to spread
out. It's remembered per browser. A close (**✕**) button now lives in the control bar too, since
the panel that used to hold it is hidden in theater.

## 1.3.1

### Scene sidecars: play nicely with vault-scene-tagger

- Adding or deleting a manual marker now **keeps the sidecar's other top-level fields and its
  `generator`** instead of rewriting the file from scratch. The analyzer stores which phases it
  already ran there, so a manual edit no longer makes it re-decode the whole movie on the next run.
- Sidecar write-back uses a hidden temp file (`.<name>.scenes.json.tmp`) and UTF-8 without escaping, as the spec requires.
- The contract now ships as [`SCENES_SPEC.md`](SCENES_SPEC.md) (identical to the analyzer repo's copy).

## 1.3

### Scene markers (timeline + jump-to-scene)

The player now has a **Scenes** panel: a color-coded marker bar under the metadata, a
click-to-seek jump-list (label · confidence · timecode), and a live "▶ now playing" label that
tracks the current scene. Click the bar or a list entry to jump; add your own marker at the
playhead from a label vocabulary, or delete one.

Markers come from **`<video>.scenes.json` sidecar files** (spec `vault-scenes/1`) written next to
each video by an external analyzer — so the heavy, optional scene-detection/AI work lives in a
**separate project** and this server just reads and displays the result. The sidecar is the source
of truth; Vault keeps a queryable `markers` cache in the catalog and re-syncs a movie's markers
whenever its sidecar changes. Your **manual** markers are written back into the same sidecar and
are never overwritten when the analyzer re-runs (it owns only its own `cut`/`ml` markers).

## 1.2

### Delete movies and actresses

You can now remove things from your library, always behind a confirmation dialog:

- **Delete a movie** — from the player (**🗑 Delete movie**) or by selecting several and using
  **🗑 Delete** in the multi-select bar. The video file(s) are **moved to a recoverable trash**
  and the catalog rows removed. A wishlist entry (no file) just leaves the catalog.
- **Delete an actress** — the **🗑** in her overview removes her profile and trashes the movies
  where she is the **only** performer; titles she merely **co-stars** in are **kept**, with her
  removed from the cast and a co-star promoted to lead.

Nothing is hard-deleted. Files on the system disk go to the macOS **Trash**; files on a network
or external volume (where macOS can't use the Trash) are moved to a **`_vault_trash/`** folder at
the library root — same volume, so it is instant even for large files, and fully recoverable. The
library scan skips that folder, so trashed movies never re-appear.

## 1.1

### Your history is saved on the server now

Played state, favorites and ratings used to live only in the browser's `localStorage`, so a
cache wipe or a different browser lost them. They now live in a **`userdata.json` sidecar next
to the catalog** — the single source of truth — kept deliberately **separate from `catalog.db`**
so they also survive a catalog rebuild or reimport. The browser keeps no history of its own; it
just mirrors the server. Anything already saved in a browser is **migrated up automatically** the
first time it connects, then those local keys are cleared. The sidecar is per‑user state and is
never part of a release build.

### Favorite actresses

You can now favorite a **performer**, not just a movie — the **♥** sits on her group header in
By‑actress view and in her overview. A new **♥ Favorite actresses** sidebar filter narrows the
wall to every title she leads *or* co‑stars in. The old **Favorites** row is now **Favorite
movies** for clarity.

### Uncensored‑only filter

The **Censored only** sidebar toggle is now **Uncensored only** — the more useful direction for
an overwhelmingly uncensored library.

### Cleaner poster overlays

The controls and badges on each poster were reorganised so the two never fight for the same
corner:

- **Top‑left**, left→right: a **select** box (for multi‑select — visible on every card once a
  selection is active, so you no longer need ⌘/shift to start one), the **✓ played** toggle, and
  the **♥ favorite** toggle.
- **Bottom**: the informational badges — multi‑part (`2×`), resolution, duration, and a red
  **CENSORED** flag — in that order. Resolution now shows for every file (SD included), not only HD.

## 1.0

First public release.

### Works on phones

The UI is now fully responsive — **one page, no separate mobile site and no user‑agent
sniffing**. Everything keys off window width and pointer capability, so a narrow desktop
window gets the compact layout too, and an iPad that reports itself as a Mac still gets the
right one.

- Two‑column poster wall on a phone; filters move into a **☰ Filters** slide‑over drawer that
  closes once you pick one.
- The card ♥ / ✓ controls are always visible on touch devices (they were hover‑only, so on a
  phone they could never be reached), the full‑thumb play scrim is hidden, and the resolution
  and duration badges moved to the bottom of the poster — the ♥ button sat exactly on top of
  them.
- The player restacks: video pinned on top with an overlay close button, and the two side rails
  become **Info** / **Parts · Related** tabs beneath it. The list tab is named after its
  contents (`Parts 3` vs `Related 41`).
- Heights use `100dvh`, so the iOS URL bar no longer clips the player.

### The grid no longer kills mobile Safari

`render()` built a DOM node for every item up front — roughly **80,000 nodes** for a
4,000‑movie library, plus an `IntersectionObserver` per thumbnail. iOS kills a tab that
crosses its per‑tab memory ceiling, so large libraries simply crashed the browser.

The grid now renders in batches of 120 driven by a sentinel at the end of the list: **~6,300
nodes at first paint instead of ~80,000**. Grid, list and by‑actress views all chunk; a
collapsed actress group builds no cards until it is expanded; and the thumbnail observer is
created once and only observes new cards instead of re‑registering every thumbnail on each
render. Desktop benefits too — the grid used to rebuild all 4,000 cards on every filter
keystroke.

Scrolling to the bottom of a very large *unfiltered* library still accumulates cards. Filter
or search first if you have thousands of titles.

### Availability actually tracks reality

A movie you added could keep showing Status **missing** forever. Two causes, both fixed:

- Every catalog write in `serve.py` was `INSERT OR IGNORE`, which is a no‑op against an
  existing wishlist row.
- `migrate_fc2.py` never touched the catalog at all.

Now any scan or rescan reconciles `works.availability` against what is actually on disk —
logged as `[db] N work(s) marked available` — and the import pipeline marks rows as it moves
files in. Reconciliation is deliberately **one‑way** (`missing` → `available`): the reverse
would let a failed scan, such as an unmounted network share, silently flag the whole library
as missing.

### Access from other devices

`serve.py` now binds `0.0.0.0` instead of `127.0.0.1`, so Vault is reachable from your phone
or another computer on the same network, or over a VPN back to it.

> **This is a real change in exposure.** There is still **no login and no HTTPS**, and
> `/api/open` and `/api/reveal` act on the host machine's desktop. Keep Vault on networks you
> trust and do not port‑forward it. To restore local‑only behaviour, set the bind back to
> `127.0.0.1` in `serve.py`. See **Privacy & safety** in the README.

### Safer release builds

`make_release.sh --rc` produces a shareable build that keeps the full metadata catalog while
removing every signal about what you own or want. Beyond the existing `in_library` /
`availability` reset it now also clears `works.source='fs'` (which by itself re‑identified the
entire owned library), normalises hand‑curated `manual` / `user` / `csv` rows, drops works rows
that carry no metadata at all, empties the `crawl` bookkeeping table, and `VACUUM`s so deleted
rows can't be recovered from the freelist.

The build then **verifies itself and fails rather than shipping a leak**, re‑checking every one
of those plus personal paths, hostnames, `.DS_Store`, `config.json` and `cache/`.
