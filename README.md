<h1 align="center">Darrian</h1>

<p align="center">
  <strong>Business Intelligence &nbsp;•&nbsp; Data Systems &nbsp;•&nbsp; Automotive Electronics</strong>
</p>

<p align="center">
  I build BI and data engineering systems for large scale operational platforms: SQL, LookML, backend logic, QA workflows, and performance tuning across high volume datasets. Outside of work, I build Linux desktop tools and work on VW/Audi electronics, diagnostics, and reverse engineering.
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white" />
  <img alt="SQL" src="https://img.shields.io/badge/SQL-336791?style=flat&logo=postgresql&logoColor=white" />
  <img alt="LookML" src="https://img.shields.io/badge/LookML-4285F4?style=flat&logo=looker&logoColor=white" />
  <img alt="Linux" src="https://img.shields.io/badge/Linux-FCC624?style=flat&logo=linux&logoColor=111111" />
  <a href="https://fedoraproject.org"><img alt="Fedora" src="https://img.shields.io/badge/Fedora-51A2DA?style=flat&logo=fedora&logoColor=white" /></a>
</p>

<p align="center">
  <img height="240" alt="Darrian's GitHub stats" src="https://github-readme-stats-vercel-liard.vercel.app/api?username=daredoole&show_icons=true&include_all_commits=true&show=prs_merged,prs_merged_percentage,stars_given&hide_border=true&hide_rank=true&theme=tokyonight&v=stars1" />
  <img height="240" alt="Darrian's core stack" src="./assets/core-stack.svg" />
</p>

## Project Showcase

<p align="center">
  <a href="#gameledger">GameLedger</a> &nbsp; • &nbsp;
  <a href="#audio-calibration-mcp">Audio Calibration MCP</a> &nbsp; • &nbsp;
  <a href="#roomcall">RoomCall</a> &nbsp; • &nbsp;
  <a href="#scrollback">Scrollback</a>
</p>

### GameLedger

<p align="center">
  <strong>Your gaming history across PC and consoles, together in Home Assistant.</strong><br />
  See what you played this week, compare achievements with friends, and turn a year of sessions into a shareable Wrapped recap.
</p>

<p align="center">
  <strong><a href="https://daredoole.github.io/GameLedger/demo/">Try the live demo</a></strong> &nbsp; · &nbsp;
  <a href="https://github.com/daredoole/GameLedger">Source code</a> &nbsp; · &nbsp;
  <a href="https://github.com/daredoole/GameLedger#set-up-about-two-minutes">Setup guide</a>
</p>

<p align="center">
  <a href="https://daredoole.github.io/GameLedger/demo/"><img src="https://raw.githubusercontent.com/daredoole/GameLedger/main/docs/images/overview.webp" width="760" alt="GameLedger Home showing recent games, achievement unlocks and personalized picks" /></a><br />
  <sub>The demo uses fictional play history. No Home Assistant setup required.</sub>
</p>

- **One library across platforms.** Browse Steam, Xbox, PlayStation, Epic Games, Nintendo Switch, GOG, RetroAchievements and local PC games.
- **Only have 30 minutes?** GameLedger uses your past session lengths to suggest games that fit the time you have.

### Audio Calibration MCP

<p align="center">
  <strong>Measure your speakers, tune the EQ, then measure again.</strong><br />
  This local MCP server connects Codex, Claude Code or Cursor to Room EQ Wizard (REW) for speaker, room and car audio calibration.
</p>

<p align="center">
  <strong><a href="https://github.com/daredoole/audio-calibration-mcp/blob/main/docs/measured-results.md">Explore the measurements</a></strong> &nbsp; · &nbsp;
  <a href="https://github.com/daredoole/audio-calibration-mcp">Source code</a> &nbsp; · &nbsp;
  <a href="https://github.com/daredoole/audio-calibration-mcp#install">Install guide</a>
</p>

<p align="center">
  <a href="https://github.com/daredoole/audio-calibration-mcp/blob/main/docs/measured-results.md"><img src="https://raw.githubusercontent.com/daredoole/audio-calibration-mcp/main/assets/laptop-before-after.svg" width="760" alt="Measured laptop speaker response with factory settings in amber and a cut-only JamesDSP preset in cyan" /></a><br />
  <sub>Four REW sweeps per setting, averaged. Amber shows the factory response. Cyan shows the JamesDSP preset.</sub>
</p>

- **Find where to adjust.** Analyze how the speakers and subwoofer combine around the crossover before choosing EQ filters.
- **Check the result.** Apply a preset with JamesDSP or CamillaDSP, then run another sweep to see what changed.

### RoomCall

<p align="center">
  <a href="https://github.com/daredoole/RoomCall"><img src="https://raw.githubusercontent.com/daredoole/RoomCall/main/docs/assets/logo.png" alt="RoomCall logo" width="72" /></a>
</p>

<p align="center">
  <strong><a href="https://github.com/daredoole/RoomCall">RoomCall</a>: push-to-talk intercom for Home Assistant, on the speakers you already own.</strong><br />
  Hold a button, talk, and your voice plays in the room you picked on Sonos, AirPlay, and Google Cast speakers.
</p>

<p align="center">
  <a href="https://github.com/daredoole/RoomCall/releases"><img src="https://img.shields.io/github/v/release/daredoole/RoomCall" alt="Latest release" /></a>
  <a href="https://hacs.xyz"><img src="https://img.shields.io/badge/HACS-Custom-41BDF5.svg" alt="HACS Custom" /></a>
  <a href="https://daredoole.github.io/RoomCall/"><img src="https://img.shields.io/badge/docs-online-4f8cff" alt="Documentation" /></a>
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/daredoole/RoomCall/main/docs/assets/demo.gif" alt="Pick a room, hold to talk, and it plays live" width="240" />
  &nbsp;
  <img src="https://raw.githubusercontent.com/daredoole/RoomCall/main/docs/assets/ios-rooms-dark.png" alt="RoomCall iOS app room picker" width="200" />
  &nbsp;
  <img src="https://raw.githubusercontent.com/daredoole/RoomCall/main/docs/assets/ha-card-tasks.png" alt="RoomCall card To do list with task confirmation" width="200" />
</p>

- **Rooms are your Home Assistant areas**: call one room, the whole house, or a person wherever they are.
- **Talk, Type, or Ask**: live voice, text-to-speech, or a question answered from an Assist satellite, with replies aimed back at the caller.
- **Announcements and tasks**: scheduled or triggered announcements that keep reminding until someone confirms the chore is done.
- **Quiet hours, Do Not Disturb, doorbell answering, and call history with transcripts**, plus a sideloadable native iOS app and Siri Shortcuts.

### Scrollback

<p align="center">
  <strong>Your year in TikTok and Instagram Reels.</strong><br />
  Turn your data exports into a personal recap of when you scrolled, who you watched most, and which video you kept coming back to.
</p>

<p align="center">
  <strong><a href="https://daredoole.github.io/scrollback/">Open Scrollback</a></strong> &nbsp; · &nbsp;
  <a href="https://github.com/daredoole/scrollback">Source code</a> &nbsp; · &nbsp;
  <a href="https://github.com/daredoole/scrollback#get-your-data">Get your data</a>
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/daredoole/scrollback/main/docs/screenshots/slide-watched.jpg" width="180" alt="Total videos watched" />
  &nbsp;
  <img src="https://raw.githubusercontent.com/daredoole/scrollback/main/docs/screenshots/slide-hour.jpg" width="180" alt="Most active hour" />
  &nbsp;
  <img src="https://raw.githubusercontent.com/daredoole/scrollback/main/docs/screenshots/slide-persona.jpg" width="180" alt="Scroll personality" />
  &nbsp;
  <img src="https://raw.githubusercontent.com/daredoole/scrollback/main/docs/screenshots/slide-summary.jpg" width="180" alt="Shareable recap card" />
</p>

- **Explore privately.** Try the demo or open one or both exports. Your files stay in your browser.
- **Choose what to share.** Pick the stats for your recap card or save your story as a 25-second video.

## Tools I'm Proud Of

These are some of the projects I've put the most work into: practical tools for Linux, measured audio, home automation, and VW/Audi electronics.

### Linux Desktop and Setup

| Project | What it does |
| --- | --- |
| [inputflow-linux](https://github.com/daredoole/inputflow-linux) | Native C++17 Linux client for Microsoft PowerToys Mouse Without Borders. Shares mouse, keyboard, and clipboard across machines, with automatic reconnect, a tray and dashboard, and an Android peer. |
| [fedora-glow-kit](https://github.com/daredoole/fedora-glow-kit) | Fedora setup starter kit with CLI tools, terminal polish, and KDE options, built around backups, reversible installs, and clear credits. |

### Audio and Home Automation

| Project | What it does |
| --- | --- |
| [airplay-esp32](https://github.com/daredoole/airplay-esp32) | AirPlay 2 receiver for ESP32-S3 and PCM5102A, with per-channel parametric EQ, REW import, Audio Calibration MCP, a web UI, MQTT, and Home Assistant integration. Fork of [rbouteiller/airplay-esp32](https://github.com/rbouteiller/airplay-esp32). |
| [spatial-presence](https://github.com/daredoole/spatial-presence) | Local-first Home Assistant floorplan editor and live presence map that brings multiple mmWave radars into one view. |

### Automotive Tooling

| Project | What it does |
| --- | --- |
| [MMI3G-Toolkit](https://github.com/daredoole/MMI3G-Toolkit) | Modular SD card toolkit for Audi/VW MMI 3G, MMI 3G+, and RNS-850 infotainment systems. Fork of [dspl1236/MMI3G-Toolkit](https://github.com/dspl1236/MMI3G-Toolkit). |

## Selected Automotive Work

| Project | Focus | Link |
| --- | --- | --- |
| RNS850 LAN Activation / Google Earth Restoration | Reverse engineering encrypted scripts and building a stable RNS850-focused LAN activation process | [Write-up](https://www.clubtouareg.com/threads/enabling-rns850-google-earth-via-lan.307124/) |
| Touareg 7P Electronics and Retrofits | Lift, ambient lighting, FlexRay steering research, and router-to-MMI gateway setup | [Build thread](https://www.vwvortex.com/threads/darrian%E2%80%99s-2016-touareg-adventures.9535962/) |
| Audi B5 2.0 Stroker Build | Mechanical work, wiring, ECU, standalone tuning, hardware, and restoration | [Build thread](https://www.vwvortex.com/threads/darrian%E2%80%99s-b5-2-0-stroker-build.9496093/) |

<p align="center">
  <a href="https://www.instagram.com/vwaudigroup/">
    <img alt="Car Instagram" src="https://img.shields.io/badge/@vwaudigroup-E4405F?style=flat&logo=instagram&logoColor=white" />
  </a>
</p>
