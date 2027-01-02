# RinoCut Pro — User guide

Latest version: **1.3** · [Download](https://github.com/iptvlistingpro-eng/rinocutpro/releases/download/v1.3/RinoCut-Pro-1.3.dmg) · [All versions](https://iptvlistingpro-eng.github.io/rinocutpro/)

## 1. Requirements
- macOS 14 (Sonoma) or newer
- A Mac with Apple Silicon (M1 or newer). Intel Macs are not supported
- About 50 MB of free disk space for the app; optional AI add-ons download more (see below)

## 2. Install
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

## 3. Optional add-ons and permissions
- **Offline Whisper subtitles** and **Demucs vocal separation** are optional add-ons installed from inside the app (Python 3 required). They download several hundred MB once and run entirely on your Mac.
- **Apple speech recognition** and **Personal Voice** use macOS features; macOS will ask for permission the first time. On macOS 26 or newer speech recognition runs on your Mac; on older versions some languages (for example Vietnamese) are processed by Apple.
- **Premium voices** (ElevenLabs, OpenAI, Google, Azure, FPT.AI) need your own API key, entered in the app. Keys stay on your Mac.
- Reading view counts from a video link (A/B tests) only works for pages the platform shows publicly; otherwise type the numbers in manually.

## 4. Quick recipes
Step-by-step recipes taken from the in-app guide (Home → More → Guide).

### 🛒 Shopee / TikTok Shop product video  
*≈ 5 min*

1. Pick the “Flash Sale – Crazy Price”, “3 Reasons to Buy” or “What Customers Say” template, then choose your product photos/videos  
   *Where:* Home → Shopee product video
2. Edit the original price, sale price and customer quotes on each scene (click the text in the player)  
   *Where:* Player / Properties panel
3. Change the opening hook to fit your product  
   *Where:* Left sidebar → Hook
4. Score it for Shopee, then click “Quick fix” (adds a price tag, cart call-to-action, moves text out of covered zones)  
   *Where:* Left sidebar → Viral score
5. Export & post: sales-style description and hashtags are pre-copied  
   *Where:* Toolbar → All platforms

### 🎙️ Faceless video with voiceover  
*≈ 3 min*

1. Choose “Text-to-speech voiceover video”  
   *Where:* Home → Featured tools
2. Click “Viral script templates”, pick a formula, fill in your product/topic  
   *Where:* Voiceover panel
3. Pick illustration photos/videos – each sentence becomes a scene, viral subtitles sync to the voice automatically  
   *Where:* Voiceover panel → Visuals
4. Add background music by mood (auto-ducks when the voice plays)  
   *Where:* Audio library → Pick music by mood
5. Add circle / arrow stickers on the key spots  
   *Where:* Sticker library → Emphasis

### ✂️ Cut a long video into multiple shorts  
*≈ 2 min*

1. Choose “Cut shorts from a long video”, pick livestream/podcast/vlog  
   *Where:* Home → Featured tools
2. Choose the length (10–15s, 15–30s…) and platform, then click Find highlights  
   *Where:* Smart Shorts panel
3. Preview each short, change the hook (💡 suggestion button), edit the description & hashtags  
   *Where:* Shorts list
4. Click “Export & post” on each short – the upload page opens with the description pre-copied  
   *Where:* Each short

### 🎓 Learn from a viral video  
*≈ 3 min*

1. Download a video you like, choose “Learn from viral video”  
   *Where:* Home → Featured tools
2. See the score and the extracted formula (cut rhythm, hook, subtitles, music)  
   *Where:* Learn from Sample Video panel
3. Edit the hook and call-to-action, pick your clips → built with the same rhythm as the sample  
   *Where:* “Learn from this video?” section
4. Add viral subtitles if the clip has speech  
   *Where:* Subtitles panel → Viral subtitles

### 🪄 Quickly edit from multiple clips + music  
*≈ 2 min*

1. Choose “Smart video edit”, add clips/photos (keep the order if needed)  
   *Where:* Home → Featured tools
2. Pick a style, viral music and length → Build  
   *Where:* Smart Edit panel
3. Apply auto transitions that follow the music beat  
   *Where:* Transitions library → Auto transitions
4. Create a cover: click “Quick create”, save for every platform  
   *Where:* Toolbar → Thumbnail

### 📅 Post consistently every day  
*≈ 1 min/day*

1. Every exported video goes into the Posting Schedule automatically (with per-platform descriptions)  
   *Where:* Home → Posting Schedule
2. Choose the platforms you post on, click “Auto-schedule week” – slots are placed at prime times  
   *Where:* Posting Schedule panel
3. You get a notification when it's time – click “Post now”, then “Mark as posted” when done  
   *Where:* macOS notification / Posting Schedule
4. Track this week's video count and your posting streak 🔥  
   *Where:* Posting Schedule panel

## 5. Feature reference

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

## 6. FAQ
**Does it upload my videos?**  
Editing and rendering happen on your Mac, and so do the optional Whisper and Demucs add-ons. Some features use the network when you choose them: cloud voices send the text to read to the provider whose API key you entered, on macOS versions before 26 Vietnamese speech recognition sends the speech audio to Apple, reading view counts fetches the page you paste, the app asks GitHub once a day whether a new version is available, and the add-ons download files once when installed.

**macOS says the app is damaged or cannot be opened**  
See “First launch” above. Builds that are not notarized need a one-time manual approval.

**Will it run on an Intel Mac?**  
No. RinoCut Pro is built for Apple Silicon only.

**Where are my projects stored?**  
Projects are `.rinocut` files in the folder you choose. App data (templates, music library, post log, backups index) lives in `~/Library/Application Support/RinoCut`.

**How do I back everything up?**  
Home → More → Backup creates a `.rinocutbackup` file with your templates, music library, A/B tests, B-roll library, post planner and settings. Use “Verify” to check it before you rely on it.

