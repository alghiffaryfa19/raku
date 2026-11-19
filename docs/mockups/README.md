# Raku design mockups

**Design mockups, not product screenshots.** Nothing here ran on a device or in the VM. Source of every number: `../raku.md` (sections 1 to 5, plus 11 for values the mockups introduced). Icons, wallpaper and wording are original; no third-party assets or names.

- `tokens.css`: shared tokens (palette 1.1, materials 1.2/11.1, type scale 1.4, radii and shadows 1.5, status bar and indicator 11.2).
- `wallpaper.svg`: original blue/teal wallpaper.
- `build.py`: generates all pages (`python3 build.py`). `render.sh`: headless Chrome to `png/` at 3x (`./render.sh`).
- `png/`: renders, 1170x2532 (phone, 390x844 @3x); tablet 2502x3582 (834x1194 @3x).

| File | Screen | Spec followed |
|---|---|---|
| 01-home-1 | Home page 1: Calendar and Music widgets, icon grid, dock, Search pill | 1.3 grid, 2.1 dock/dots, 2.2 widgets, 11.2 |
| 02-home-2 | Home page 2: medium widget stack, large calendar widget | 2.2 stacks and sizes, 11.2 |
| 03-shelf | App library (Shelf) | 2.3 categories, 1.2 cached blur, 11.2 |
| 04-folder-open | Folder open, 3x3 | 2.1 folders, 1.2 thin glass, 11.2 |
| 05-lock | Lock screen | 3.1, 1.4 Hero, 3.2 stacks |
| 06-notification-centre | Notification centre | 3.2, `glass.regular` |
| 07-quick-deck | Control centre (Quick deck) | 3.3 grid 72/14, modules 22 |
| 08-app-switcher | App switcher | 4.2 card 0.72 W, pitch 0.60 W, depth 0.05 |
| 09-search | Search with keyboard | 2.4, 4.6, 56 pt rows |
| 10-phone | Phone keypad | 1.4, 11.3 |
| 11-messages | Messages list | 1.4, 11.3 |
| 12-notes | Notes | 1.5, 11.3 |
| 13-clock | World clock, Ember compact timer | 3.4 Ember 126x36, serif numerals |
| 14-calculator | Calculator (dark) | 1.1 dark palette, 11.3 |
| 15-weather | Weather | 1.2 thin glass cards, Hero numeral |
| 16-files | Files | 11.3 lists and tab bar |
| 17-settings | Settings | 11.3 grouped list |
| 18-camera | Camera placeholder (no capture) | 11.3 |
| 19-browser | Browser launcher | 11.3 |
| 20-terminal | Terminal (dark) | 1.1 dark palette, 11.3 |
| 21-keyboard | Keyboard up with key balloon | 4.6, 11.4 |
| 22-tablet-home | Tablet portrait home | 1.3 tablet row, 11.5 |

Every HTML page shows a "design mockup" caption below the frame; PNGs are cropped to the frame.

Known gaps: fonts fall back (11.6); blur is a CSS Gaussian approximation of the kawase chain (11.1); no motion, edit mode, Ember expanded states or dark Home.
