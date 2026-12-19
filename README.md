# Aegisub Automation Pack

I maintain this collection of 27 community scripts for subtitle timing, color, and motion tracking. The two Advanced SubStation Alpha (ASS) examples below show how I separate a soft outline from the text and change its color at a cut.

[Download the examples](https://github.com/lhlizdabezt/aegisub-automation-pack/releases/latest/download/subtitle-examples.zip) · [Macro authors and dependencies](docs/PORTFOLIO.md) · [Release notes](RELEASE_NOTES.md)

## Two ways to style a subtitle

**Two-layer glow at 1.00 s.** The [lower layer](examples/effects/tamako-glow-2-layer.ass) draws a blurred blue outline. A second event draws the same words in white with no border. [See the layer settings](docs/HIEU_UNG_ASS.md).

![White station announcement with a soft blue outline on a dark background](assets/preview-tamako-glow.png)

**Color change at 1.37 s.** The [second example](examples/effects/kyoukai-phase-color-snippets.ass) starts with the warm outline shown here at 0.80 s. It switches to blue without fading the letters at the cut. [Compare the timing and colors](docs/CASE_STUDY_KYOUKAI.md).

![White text with a warm outline before the color change](assets/preview-kyoukai-phase.png)

## Render both examples

1. Extract the examples ZIP or clone this repository. Open PowerShell in the folder containing `scripts` and `examples`.
2. Use Python 3.10 or later and an FFmpeg build with the `ass` filter. Run `ffmpeg -hide_banner -h filter=ass` to check availability. The samples use Arial. Font substitution can change spacing.
3. Choose a new output folder and run the [preview script](scripts/render_examples.py).

~~~powershell
python scripts/render_examples.py previews
~~~

The script generates a solid background at 1920 × 1080, renders the subtitles with libass, and saves two 1280 × 160 PNG crops. It leaves existing folders untouched. The examples require no video, Aegisub installation, or community dependencies.

## Try a macro in Aegisub

![Select subtitle lines, run a macro, inspect the effect, then save the result](assets/aegisub-workflow.gif)

1. Open a copy of one sample in Aegisub. Back up your current settings before changing automation folders.
2. Pick one script from [automation/autoload](automation/autoload). Check its header and required modules against [automation/include](automation/include) and your build. Load the script through the Automation manager. Resolve missing modules before proceeding.
3. Select a pair of dialogue events with the same timing. Run the macro from the Automation menu and compare the result against the original at the same timestamp.
4. Inspect the first and last visible frames. Save a separate ASS file if the timing and outline look correct.

The [configuration files](config) and [keyboard shortcuts](hotkey.json) reflect one setup. Keep your existing settings unless you need a specific option. The full repository includes native dependencies. The [examples ZIP](https://github.com/lhlizdabezt/aegisub-automation-pack/releases/latest/download/subtitle-examples.zip) omits those binaries and the macro collection.

## Common questions

**Why is the first frame blank?** Both examples fade in over 120 ms. Check a frame inside the event, such as 0.80 s.

**Why are there two rows for each line?** One supplies the outline and the other supplies the text. Move both rows together when retiming.

**What has been tested?** The examples rendered with FFmpeg 8.1.1 and libass on Windows. The individual community macros and bundled binaries have not been tested across Aegisub builds.

Maintained by [Luong Hai Long](https://github.com/lhlizdabezt). The [community authors](docs/PORTFOLIO.md) retain credit for their scripts and libraries.
