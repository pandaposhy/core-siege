# Core Siege: project brief

Handoff notes for continuing Core Siege in a new chat or Claude Project. The game itself is `index.html` (upload it alongside this file).

## What it is
- Single-file HTML/CSS/JS arcade **wave-survival tower defense** (Canvas 2D, WebAudio). Enemies come from all four edges; you defend a central base.
- Tagline: "Hold the center. Survive 100 waves." Genre on itch.io: Strategy. Published on itch.io (browser) with a Windows desktop build (Electron).
- Grid 21×21, tile 32px. Core at tiles 9–11. Ground units use a flow field and path around blockers; flyers go straight for the base.

## Maps (in menu order)
| Map | Difficulty | Base | Twist | Specialty tower |
|---|---|---|---|---|
| Reactor Outpost | Easy | Reactor | 4 nuclear waste lakes (random), coolant vents +30% fire rate | Sludge Launcher (beside a lake; stacking poison ignores armor; shells leave toxic puddles that poison and slow 25%) |
| Orbital Station | Medium | Station | Build only on the deck; asteroids hit the first structure; solar flares every 3rd wave from 4 knock shield/arcs offline | Gravity Well (slows air and ground 45%) |
| Sacred Grove | Medium-Hard | Great Tree | Random forest; clear trees for gold/scrap; every even wave is night (+20% HP, +25% gold, −10% range); root ring heals structures | Vine Snare (beside a tree; roots every ground enemy within 1.2 tiles of target for 2.5s, bosses 0.75s; rooted take +40%) |
| Lighthouse Island | Hard | Lighthouse | Cliffs; raiders land at 8–10 beaches; defenses on land only; beam burns and marks flyers +25% | Sea Mine (on water) |

## Towers
Autocannon, Mortar, Tesla Coil, Flak Battery, SAM Launcher, Scrap Wall, plus the map's specialty tower. Towers level 1–5, then pick one of two specializations, then Mk ranks (Mk1–3, Mk4 with the Defense capstone; +25% damage/HP per Mk).
- **Scrap Walls:** cost scrap. One shared wall level for all walls ("Upgrade all walls" under the Scrap Wall card, only shown when walls are selected). Cost scales with number of walls. L1 rusty scrap → L5 clean bolted steel textures. Specs: Spiked (damage to attackers) or Fortress (×3 HP, regen when not hit). New walls cost +10 scrap per tier step.
- Selected tower pop-up shows a live **TOTAL DMG** counter (base has one too).

## Enemies and scaling
- HP multiplier: `(1 + 0.12(w−1)) × 1.025^(w−1)`.
- Behemoth waves 10, 30, 50…; Carrier waves 20, 40, 60…
- Carriers: count 1,1,2,2,3,3… (+1 every other Carrier wave). Armor 2, 4, 8 at waves 20/40/60, then +4 per Carrier wave (12 at 80, 16 at 100). Max 6 drones each, launched every 3.5s. Carriers and drones only attack the base.
- Waves 1–4 come from west, east, north, south; then 2 sides (5–7), 3 sides (8–14), all 4 from 15.
- **Wave 100 is the final wave** (3 Carriers + 2 Behemoths). Clearing it wins the map: victory screen, +50 TP, map card shows "Secured".

## Economy and progression
- Gold from kills and wave clears; scrap drops (more from bosses).
- **Talent points (TP):** per map. Earned by waves past your best, bosses (+3), every 50 kills; Talent Siphon multiplies.
- **Scrap salvage:** leftover scrap at run end converts to TP at 2,500 scrap = 1 TP (whole TP only, after Siphon).
- **Special Abilities** (unlock after wave 10, shared 15s cooldown, price ×1.5 per use): Repair All (Z), Freeze (X), Shield Overcharge (C), Overclock (V).

## Tech tree (per map, cross layout)
- **Economy (left, orange):** Gold Yield, Starting Funds, Salvage Rights, Scavengers, Talent Siphon → capstone **Bounty Contracts** (+10% kill gold; bosses ×2 gold, scrap, TP).
- **Defense (up, green):** Targeting Suite, Servo Motors, Ground Defense Discount, Air Defense Discount → capstone **Mk IV**.
- **Map branch (right, light blue):** base weapon, base special, base-related talent, 2 terrain talents → map capstone: Meltdown (Reactor), Second Lens / 4 beams (Lighthouse), Solar Collectors (Station), Thornwood (Grove).
- **Fortify (bottom, red):** Tower Plating, Cheaper Walls, base Hull, base Shield → capstone **Last Stand** (once per run at 5% HP: 8s invulnerable + full structure repair).
- Capstones cost 30 TP and unlock only when their whole branch is maxed.

## Other features
- Menu tabs: Command, Upgrades, Badges, Options. Save data (Save / Reset progress) lives in Options.
- **Badges (22):** per map: wave 25, 50, 75, Secured, Master Engineer (all 4 capstones); plus Four Fronts Held and Back From the Brink.
- Per-map generative music, SFX and combat sound buses with sliders.
- Progress saves to localStorage key `core-siege-v1` (settings in `core-siege-settings`).

## Graphics
- **Style:** bright, toy-like arcade art with rounded shapes. The 21×21 grid still drives building and pathing, but nothing is drawn as square tiles.
- **Sprites:** every tower, specialization, wall tier, enemy, base and prop is a 3D model built by script in `art/models.py` and rendered with Blender. They are packed into one WebP atlas inside `index.html` (the `<script id="art">` line), so the game stays a single file.
- **To change a model:** edit `art/models.py`, then run `pip install bpy pillow`, `python art/render.py out` and `python art/pack.py out`. Don't edit the atlas line by hand.
- **Drawing:** the ground, walls and tower bases are painted into a cached picture (`scene()`) and repainted only when something is built, upgraded or cleared. Particles and smooth turning are for show and never feed back into the simulation. If a machine stays under about 35 fps, the board lowers its own resolution.

## Latest sim results (bot, 8 campaigns × 15 lives, before wave-100 finish)
Best wave averages: Lighthouse Island ~102, Orbital Station ~94, Reactor Outpost ~85, Sacred Grove ~82. Late runs are gold-limited; Sacred Grove's wall is wave 80 (Carrier + night).

## Known issues and open ideas
- Browsers like Brave/Safari wipe itch.io embed storage; fix per player by allowing cookies for itch.io. Planned: save-blocked warning, export/import save, resume in-progress runs (runs are not saved mid-run today).
- Desktop build: default Electron .exe icon.
- Possible tuning so Reactor/Grove are winnable at wave 100.
