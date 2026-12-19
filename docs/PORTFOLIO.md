# Macro authors and dependencies

Luong Hai Long assembled this collection, documented the subtitle effects, and maintains the examples. The file headers and module notices identify the community authors. Check the terms for each component before reusing it. A single license for the whole collection has not been established.

![Thirteen Lua scripts, fourteen MoonScript scripts, and their shared dependencies](../assets/aegisub-hero.svg)

## Script credits

The counts below refer to entry files in [automation/autoload](../automation/autoload). One file may register several commands.

| File prefix or name | Credit in the script or namespace | Files |
| --- | --- | ---: |
| `Flux` | tophf | 1 |
| `ILL` | ILLTeam | 1 |
| `a-mo` | torque | 1 |
| `l0` | line0 | 3 |
| `lyger` | lyger and the lyger script collection | 4 |
| `petzku` | petzku, with an additional copyright notice for The0x539 in Encode Clip | 2 |
| `phos` | PhosCity | 7 |
| `ua.Colorize`, `ua.FadeWorks`, `ua.HYDRA`, `ua.Masquerade`, `ua.Recalculator` | unanimated | 5 |
| `ua.NecrosCopy`, `ua.Relocator` | reanimated | 2 |
| `zah` | Zahuczky and garret | 1 |

## Choose a starting point

- [FadeWorkS](../automation/autoload/ua.FadeWorks.lua) loads `aegisub.re` and checks for DependencyControl. Use a copy of the sample to try a fade.
- [Gradient by character](../automation/autoload/lyger.GradientByChar.lua) uses DependencyControl, LibLyger, and Aegisub utilities. The source header shows how to set the first and last character tags.
- [Aegisub-Motion](../automation/autoload/a-mo.Aegisub-Motion.moon) applies motion tracking data. Its [support modules](../automation/include/a-mo) handle lines, transforms, and tracking data. The subtitle samples do not include a tracking export.

The examples and their [renderer](../scripts/render_examples.py) work independently of the macros. If a macro fails to load, inspect the Automation manager error, check its required versions, and verify native module compatibility with the installed Aegisub build. Avoid replacing the entire configuration to fix one missing library.
