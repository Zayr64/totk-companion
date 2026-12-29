<p align="center">
  <img src="docs/images/banner.png" alt="TotK Companion: what is still missing in your Tears of the Kingdom save, on your Switch">
</p>

<p align="center">
  <a href="../../actions/workflows/build.yml"><img src="https://img.shields.io/github/actions/workflow/status/Zayr64/totk-companion/build.yml?branch=main&label=build&style=flat-square&labelColor=141b21" alt="Build status"></a>
  <img src="https://img.shields.io/badge/version-0.5.2-d6b35f?style=flat-square&labelColor=141b21" alt="Version 0.5.2">
  <img src="https://img.shields.io/badge/Nintendo%20Switch-Atmosph%C3%A8re-d6b35f?style=flat-square&labelColor=141b21" alt="Nintendo Switch with Atmosphère">
</p>

<p align="center">
  <a href="#features">Features</a> ·
  <a href="#install">Install</a> ·
  <a href="#controls">Controls</a> ·
  <a href="#build">Build</a> ·
  <a href="#credits">Credits</a> ·
  <a href="docs/details.md">Details</a>
</p>

A Nintendo Switch homebrew app for *The Legend of Zelda: Tears of the Kingdom*. It reads your progress and shows, on the console itself, what is still missing on the three layers of the map and what to do with what you carry.

It only reads: neither the save nor the running game is ever changed.

<table>
  <tr>
    <td width="33%"><img src="docs/images/sky.jpg" alt="The sky layer"></td>
    <td width="33%"><img src="docs/images/surface.jpg" alt="The surface layer"></td>
    <td width="33%"><img src="docs/images/depths.jpg" alt="The Depths layer"></td>
  </tr>
  <tr>
    <td align="center"><b>Sky</b></td>
    <td align="center"><b>Surface</b></td>
    <td align="center"><b>Depths</b></td>
  </tr>
</table>

## Features

<table>
  <tr>
    <td width="50%"><img src="docs/images/legend.jpg" alt="The legend over the map"></td>
    <td width="50%"><img src="docs/images/card.jpg" alt="The card of a Korok"></td>
  </tr>
  <tr>
    <td valign="top"><b>Map</b><br>Only what your save has not done yet: 20 types, counted layer by layer. Each one can be hidden.</td>
    <td valign="top"><b>Cards</b><br>What each icon is and its name. For a Korok, the kind of puzzle, and the way to go when it has one.</td>
  </tr>
  <tr>
    <td><img src="docs/images/reserve.jpg" alt="The Reserve tab"></td>
    <td><img src="docs/images/on-the-map.jpg" alt="The places of a material on the map"></td>
  </tr>
  <tr>
    <td valign="top"><b>Reserve</b> *<br>The materials the armor still takes, and where each one comes from, with the chance.</td>
    <td valign="top"><b>Show on map</b> *<br>The nearest place of a material, a piece of armor or an enemy, then the next ones.</td>
  </tr>
  <tr>
    <td><img src="docs/images/armor.jpg" alt="The Armor tab"></td>
    <td><img src="docs/images/dishes.jpg" alt="The Dishes tab"></td>
  </tr>
  <tr>
    <td valign="top"><b>Armor</b> *<br>Every piece: what can be upgraded now, what is short, and where to get the ones you do not have.</td>
    <td valign="top"><b>Dishes</b> *<br>The best dish for each effect with what you carry, and the ones of the recipe book you never made.</td>
  </tr>
</table>

Also:

- **EXP** *: the hidden points that make enemies stronger, and which enemies still give them.
- **Quests and rare chests** *: the current step of each quest, and the chests with armor and rare weapons.
- **Hero's Path**: where Link walked, layer by layer.
- **High-resolution map** *: one pixel a metre in the three layers.

\* Needs files made from your own copy of the game, which are not distributed here ([below](#files-made-from-your-own-copy-of-the-game)).

### Where the progress comes from

- **Game running** (version **1.2.1**): straight from the game's memory.
- **Game closed**: from the most recent of the six save slots. The app keeps a copy of it, for when the memory cannot be read.

## Install

You need a Switch with [Atmosphère](https://github.com/Atmosphere-NX/Atmosphere) and the Homebrew Menu. There is no release yet: build the app (below), or sign in to GitHub and download `totk-companion-nro` from the latest [build](../../actions/workflows/build.yml).

1. Copy `totk-companion.nro` to `sdmc:/switch/totk-companion/`.
2. Open it from the Homebrew Menu and pick your profile.

### Files made from your own copy of the game

What is marked with \* needs files that the scripts in `tools/data/` make on a PC from a dump of your game. They go in the same folder as the app. Without them the app opens and shows the rest.

[docs/details.md](docs/details.md#on-the-sd-card) lists the files and the commands.

## Controls

The bar at the bottom of the screen always shows what each button does.

| Control | Action |
|---|---|
| Left stick, D-pad, touch | Move the map |
| Right stick | Zoom |
| `A` | Open what is under the aim, or go to the nearest thing missing |
| `L` / `R` | Map, Dishes, Reserve, Armor or EXP |
| `ZL` | Next layer (or touch one at the right of the screen) |
| `ZR` | Hero's Path on and off |
| `Y` | Go to Link; on a card, mark as found (when the copy of the save shows) |
| `-` | Read the game again (with it open) |
| `X` | Legend |
| `B` | Back |
| Left stick click | Reset the zoom, on Link |
| `+` | Exit |

In the lists, `ZL` and `ZR` change the group, and `A` shows the item on the map; there, `A` goes to the next nearest place, `ZL` and `ZR` change what it comes from, and `B` goes back to the list. In Dishes, `Y` takes in the materials set aside for the armor.

## Build

Install [devkitPro](https://devkitpro.org/wiki/Getting_Started) with devkitA64, then:

```bash
pacman -S switch-mesa switch-glad switch-glm switch-freetype
make
```

The result is `totk-companion.nro`. The tests run on a PC:

```bash
bash tests/run_host_tests.sh
```

GitHub Actions runs them and builds the app on every push. `tools/hostview/` runs the interface on Linux and saves screenshots; see [its README](tools/hostview/README.md).

## See also

[BotW Companion](https://github.com/Zayr64/botw-companion): the same for *Breath of the Wild*. The interface of this app comes from it.

## Credits

- [lud99](https://github.com/lud99) and BigBear: TotK Unexplored, BotW Unexplored, the data and the icons. This is a fork of [lud99/totk-unexplored](https://github.com/lud99/totk-unexplored)
- [marcrobledo/savegame-editors](https://github.com/marcrobledo/savegame-editors): the hashes and the format of the save
- [zeldamods/objmap-totk](https://github.com/zeldamods/objmap-totk) and [radar-totk](https://github.com/zeldamods/radar-totk): names, positions and the list the game's percentage counts
- [coenraadhuman/hyrule-progress](https://github.com/coenraadhuman/hyrule-progress): how the tiles of the game's map and the masks of its towers are laid out
- [stonelantern/totk-notes](https://github.com/stonelantern/totk-notes): how the game works out its hidden level and picks the weapons, and where it keeps its flags in memory
- [shin2344234/totk-cook-helper](https://github.com/shin2344234/totk-cook-helper): the rules of the cooking
- [nothings/stb](https://github.com/nothings/stb), [nlohmann/json](https://github.com/nlohmann/json)

## License

TotK Unexplored and BotW Unexplored were published without a license, and this app has code, data and icons from them, so it does not give one either: the rights to each part stay with its author. stb and nlohmann/json keep their own licenses, in their files.

The pictures of the map, the names of places and the screenshots show the game and belong to Nintendo.

This is an unofficial project, not affiliated with Nintendo.
