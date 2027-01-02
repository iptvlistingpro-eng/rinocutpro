<p align="center"><img src="docs/assets/logo.png" width="96" alt="RinoCut Pro"></p>

# RinoCut Pro for macOS

A native video editor for creators: smart editing, viral-ready shorts, voiceover, karaoke, multi-platform posting tools and 4K export. Everything runs on your Mac.

**Latest version: 1.3** · [Download RinoCut-Pro-1.3.dmg](https://github.com/iptvlistingpro-eng/rinocutpro/releases/download/v1.3/RinoCut-Pro-1.3.dmg) · [Website & guide](https://iptvlistingpro-eng.github.io/rinocutpro/) · [User guide](GUIDE.md) · [Changelog](CHANGELOG.md)

## Requirements
- macOS 14 (Sonoma) or newer
- A Mac with Apple Silicon (M1 or newer). Intel Macs are not supported
- About 50 MB of free disk space for the app; optional AI add-ons download more (see below)

## Install
1. Download **RinoCut-Pro-1.3.dmg** from the [latest release](https://github.com/iptvlistingpro-eng/rinocutpro/releases/latest).
2. Open the DMG and drag **RinoCut Pro** into the **Applications** folder.
3. Open RinoCut Pro from Applications (see the note below for the first launch).
4. Pick your language in the toolbar (globe icon) if you want something other than your system language.

#### First launch (builds that are not notarized)

Builds marked *not notarized* are signed with a Developer ID certificate but have not been scanned by Apple, so macOS may say the app “cannot be opened”. This is expected. To open it once:
- **Right-click** (or Control-click) RinoCut Pro in Applications → **Open** → **Open**. *or*
- Open **System Settings → Privacy & Security**, scroll down and click **Open Anyway** next to RinoCut Pro. *or*
- In Terminal run: `xattr -dr com.apple.quarantine "/Applications/RinoCut Pro.app"`
You only need to do this once per downloaded version.

To verify the download, compare its checksum with the one in the table: `shasum -a 256 RinoCut-Pro-1.3.dmg`

## All versions
| Version | Date | Download | macOS | Chip | Notarized | SHA-256 |
|---|---|---|---|---|---|---|
| 1.3 | 2026-12-28 | [RinoCut-Pro-1.3.dmg](https://github.com/iptvlistingpro-eng/rinocutpro/releases/download/v1.3/RinoCut-Pro-1.3.dmg) (26.6 MB) | 14.0+ | Apple Silicon (arm64) | Yes | `640d5a348420848d…` |
| 1.2 | 2026-12-26 | [RinoCut-Pro-1.2.dmg](https://github.com/iptvlistingpro-eng/rinocutpro/releases/download/v1.2/RinoCut-Pro-1.2.dmg) (17.7 MB) | 14.0+ | Apple Silicon (arm64) | Yes | `dc42f464eae3ebf4…` |
| 1.1 | 2026-12-24 | [RinoCut-Pro-1.1.dmg](https://github.com/iptvlistingpro-eng/rinocutpro/releases/download/v1.1/RinoCut-Pro-1.1.dmg) (16.4 MB) | 14.0+ | Apple Silicon (arm64) | Yes | `a3b7ebbf634ad5bc…` |
| 1.0 | 2026-12-24 | [RinoCut-Pro-1.0.dmg](https://github.com/iptvlistingpro-eng/rinocutpro/releases/download/v1.0/RinoCut-Pro-1.0.dmg) (14.5 MB) | 14.0+ | Apple Silicon (arm64) | No | `f906664ccd21c182…` |

## What it does

### Create videos

- **Quick build** — Drop files on the home screen and get a first cut: joined in order, useless parts (black screen, frozen or blurry picture, long silences) removed, colors evened out.  
  *Where:* Home → New project card → Quick build
- **Edit to a voice-over** — Add your recorded narration; the video runs exactly as long as the voice, changes shots at the pauses between sentences and picks shots that fit the words.  
  *Where:* Left sidebar → Smart editing → Edit to a voice-over
- **Music video from audio files** — Turn songs into an album, a song list or a multi-song karaoke video with cover art, a spinning record, sound waves and lyrics from subtitle files.  
  *Where:* Home → Video tools → Music & voice
- **Learn from a viral video** — Analyze a sample video (cut rhythm, hook, subtitles, music), score it, and build your video with the same formula.  
  *Where:* Home · Left sidebar → Learn style
- **Smart shorts** — Find the best moments of a long video and build vertical shorts with a hook, subtitles, description & hashtags, with a preview of each short.  
  *Where:* Left sidebar → Create short · “Create Short Video” button
- **Smart video edit** — From multiple clips + music: picks the best shots, cuts to the beat, and keeps your list order if you want.  
  *Where:* Left sidebar → Auto edit
- **Text-to-speech voiceover** — Reads your script in a Vietnamese voice, with word-by-word subtitles and one scene per sentence. Includes 34 viral script templates.  
  *Where:* Left sidebar → Voiceover
- **Ready-made video templates** — 23 templates: POV, Top 5, Before & After, Flash Sale, 3 Reasons, Storytelling… – pick photos/videos and get a vertical video.  
  *Where:* Home → Quick create from template
- **Premium voices (API)** — Use ElevenLabs, OpenAI, Google, Azure, FPT.AI with your own API key, with sign-up steps for each service.  
  *Where:* Voiceover / Translate panel → Premium voices…
- **My project templates** — Save a project's style; next time just pick new videos / photos to swap in.  
  *Where:* Home → My project templates · Timeline → Save project as template
- **Smart editing (Smart Director)** — Drop all your videos, photos, music and subtitle files; the app analyzes them, suggests several edit plans, lets you preview each one, and builds the one you pick. “Re-edit” on the timeline reloads the same files for another plan.  
  *Where:* Home → Video tools → Auto edit · Left sidebar → Smart editing · ⌘K
- **Many video variants** — From one media library and one or more music / dialogue tracks, make several videos that keep the same music and lyrics but differ in visuals (scene order, style, color, zoom, optional mirrored shots). Shows how much the videos overlap, and can save or export them all. Music can come from your files, from the app's music library, or be left out to keep only the clips' original audio.  
  *Where:* Home → Video tools → Auto edit · Variants button in the editor · ⌥⌘V

### Edit

- **Beauty and subtitles for one clip** — Retouch the face or create subtitles for the selected clip only, without touching the rest of the video.  
  *Where:* Select a video clip → Properties panel → Beauty · Clip subtitles
- **Check project** — Finds problems on the timeline, shows where they are and fixes many of them in one click.  
  *Where:* Editor → Check project
- **Change music** — Swap the song of a music clip for another one with a preview. Position, length, volume, fades and auto-ducking stay the same; shorter songs loop.  
  *Where:* Select a music clip → Properties panel → Change music · Right-click the clip
- **Flip, mirror and reverse** — Mirror a clip horizontally or vertically, or play it backwards (picture and sound); press again to return to the original.  
  *Where:* Properties → Flip & reverse · right-click a clip · ⌘K

### Make it viral

- **Viral score** — Checks hook, length, cut rhythm, subtitles, call-to-action, covered text… for each platform, with quick-fix buttons.  
  *Where:* Left sidebar → Viral score · Button on the player
- **Hook & title suggestions** — 70+ opening lines by niche, inserted into the first 3 seconds with a bold text style.  
  *Where:* Left sidebar → Hook
- **Viral subtitles** — Big text in 2–3 word chunks, highlighted keywords, auto emoji, 6 styles.  
  *Where:* Subtitles panel → Viral subtitles
- **Mood-based background music** — 18 self-composed, copyright-free music styles, exactly as long as your video, with cuts synced to the beat.  
  *Where:* Audio library → Pick music by mood
- **Auto transitions** — 6 transition packs, strong/soft following the music beat; 22 viral transition styles.  
  *Where:* Transitions library
- **Emphasis stickers** — Circles, arrows, underlines, highlighters… drawn on like a real pen.  
  *Where:* Sticker library → Emphasis
- **Text effects** — 18 effects: bounce, stamp, drop, slide in, spin in, flickering neon…  
  *Where:* Select text → Properties panel → Animation
- **Covered zones** — Highlights in red where TikTok, YouTube, Facebook and Shopee buttons, channel name and captions cover the video.  
  *Where:* Dashed-frame icon on the player
- **Cut by text** — Click words, fillers or pauses in the subtitles to remove them; picture and sound are cut and the timeline closes up.  
  *Where:* Subtitles panel → Cut by text
- **Follow the subject** — The crop follows a face or moving object when changing from landscape to portrait.  
  *Where:* Frame menu → Switch to 9:16 and follow the subject
- **Clearer, even voice** — Less muddy, clearer words, softer harsh “s”, evened-out loud and quiet parts.  
  *Where:* Clip Properties panel → Voice noise filter
- **Channel music library** — Import music you own the rights to; it measures tempo, guesses mood and suggests tracks for your video.  
  *Where:* Timeline → Channel music library
- **Titles & covers A/B** — Several title options with covers to compare before posting.  
  *Where:* Editor toolbar → Titles A/B
- **Identify speakers** — Separates the voices in the subtitles, colors each person, cuts by speaker and dubs each person with a different voice.  
  *Where:* Subtitles panel → ⋯ menu → Identify speakers
- **Auto B-roll** — When the speech mentions “coffee”, “laptop”… a B-roll clip with a matching file name is placed over the main picture.  
  *Where:* Command palette ⌘K → B-roll · Toolbar
- **Multi-camera interview cutting** — One camera per person: shots switch to whoever is speaking, with one continuous audio track.  
  *Where:* Identify speakers panel → Multi-camera cut

### Export & post

- **Export for all platforms** — 9:16, 1:1, 4:5, 16:9 in one go – framing auto-centers on faces, and it goes straight into the Posting Schedule.  
  *Where:* Toolbar → All platforms
- **Continue an interrupted export** — After a crash or power cut, the export continues from the part that is already finished.  
  *Where:* Home → unfinished export card
- **Cover image (thumbnail)** — Quick-create from the best frame + a hook line, 9 sizes (YouTube, TikTok, Shopee…).  
  *Where:* Toolbar → Thumbnail
- **Export & post shorts** — Pre-copies the description & hashtags and opens the TikTok/YouTube/Facebook/Instagram/Shopee upload page.  
  *Where:* Create Short panel → Export & post button
- **Multilingual subtitles & dubbing** — Translate on your Mac into 13 languages: export SRT, build videos, or dub the translation in time with each line.  
  *Where:* Subtitles panel → ⋯ menu → Translate into several languages
- **Batch build & scheduling** — Queue many videos, schedule them to run overnight, and have them land in the Post Planner when done.  
  *Where:* Home → Batch build
- **Team workboard** — Send a project with its media through a shared folder; another Mac takes it, builds it and exports the video back to that folder.  
  *Where:* Home → Team · Timeline → Send project to the team
- **Backup & restore** — Save your Component Box, templates, music, Post Planner and settings as one file (can live in iCloud Drive) and restore it on a new Mac.  
  *Where:* Home → Backup
- **Performance of posted videos** — Enter views and likes after posting; see which length, time and category work for your channel.  
  *Where:* Post Planner → Performance
- **Posting schedule & tracking** — Schedule prime-time slots, get posting reminders, mark as posted, track your posting streak.  
  *Where:* Home → Posting Schedule · File menu

### Manage

- **Filter & categorize projects** — Filter by music, sales, shorts, TikTok, YouTube…; right-click to assign a category.  
  *Where:* Home → Your projects
- **Storage & cleanup** — See how much space projects use, and clean up temp files and unused separated-vocal files.  
  *Where:* Home → Storage

### Beauty & effects

- **Beauty retouch** — Smooth skin, blush, lipstick, bigger eyes, slimmer face and body; 6 one-tap looks or fine sliders.  
  *Where:* Left sidebar → Beauty → Beauty
- **Face accessories** — 36 glasses, hats, animal ears and more that follow each face.  
  *Where:* Left sidebar → Beauty → Accessories
- **Funny faces** — 12 playful distortions, from cute big eyes to alien.  
  *Where:* Left sidebar → Beauty → Funny faces
- **Scenes & festivals** — 29 animated effects: snow, Christmas, New Year, Lunar New Year, birthday, summer, autumn…  
  *Where:* Left sidebar → Beauty → Scenes & festivals
- **Filters with strength** — Skin, scenery, holiday and film looks previewed on your own clip, with a strength slider.  
  *Where:* Left sidebar → Beauty → Filter

## Languages
English, Tiếng Việt, 简体中文, Español, Português (Brasil), हिन्दी, Bahasa Indonesia, 日本語, 한국어, ไทย

## Notes
- **Offline Whisper subtitles** and **Demucs vocal separation** are optional add-ons installed from inside the app (Python 3 required). They download several hundred MB once and run entirely on your Mac.
- **Apple speech recognition** and **Personal Voice** use macOS features; macOS will ask for permission the first time. On macOS 26 or newer speech recognition runs on your Mac; on older versions some languages (for example Vietnamese) are processed by Apple.
- **Premium voices** (ElevenLabs, OpenAI, Google, Azure, FPT.AI) need your own API key, entered in the app. Keys stay on your Mac.
- Reading view counts from a video link (A/B tests) only works for pages the platform shows publicly; otherwise type the numbers in manually.

---
This repository hosts the installers, release notes and documentation. The app’s source code is not published here.
