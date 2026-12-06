# LumaGrab v0.1.1

A maintenance release focused on the interface: a quieter, more deliberate
visual language, faster feedback when you add a link, and quality/FPS
choices right where you paste the URL.

## Highlights

### Quality and frame rate in the command bar
The main window's URL row now has **Quality** and **Frame Rate** dropdowns
between the address field and the Add button, so each download can be
configured without opening a dialog. Both seed from your Settings defaults
and stay in sync when Settings is saved. The fields remain in
Settings → Download as before.

### Instant queue cards
Adding a link used to show nothing until the network analysis returned.
The card now appears **immediately** in the "Analyzing" state with an
indeterminate progress bar; the background analysis then fills in the
title, platform and thumbnail and starts the download. Failed analysis
turns the same card red instead of silently disappearing.

### Redesigned interface — "quiet instrument"
- Cool blue-grey neutrals; gold reserved for actions and progress only.
- New header and footer bars; segmented queue tabs; proper empty state.
- Uniform 26 px control heights (24 px + 1 px border) and a 14 px base font.
- Theme-aware widgets: badges, thumbnails and combo arrows adapt to
  light/dark automatically.
- Scrollbars, cards, alerts and buttons restyled in both themes.

### Fixes
- Queue state machine: analysis failure is visible, and an externally
  completed analysis re-queues correctly (`ANALYZING → QUEUED`).
- State colors on cards map to theme tones instead of raw hex values.
- Combo drop-down arrows render in both themes (generated at runtime).

## Verified
- 101 automated tests passing.
- Light/dark and English/Arabic screens checked from real offscreen
  captures (main window, cards, settings).

## Notes
- Built with PyInstaller (`--onedir`), packaged as `LumaGrab-0.1.1-win64.zip`.
- ffmpeg is extracted from the bundled archive on first launch.
- Not code-signed; Windows SmartScreen may warn on first run. Compare the
  published SHA-256 below if you want to confirm the file.

## Checksums

```
SHA-256  LumaGrab-0.1.1-win64.zip  (see release assets)
```
