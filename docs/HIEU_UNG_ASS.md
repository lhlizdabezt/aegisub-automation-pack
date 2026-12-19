# Two-layer glow

The [sample](../examples/effects/tamako-glow-2-layer.ass) places both events at bottom center. Both start at 0.00 s and end at 3.00 s. The style sets the shadow width to zero.

![How the colored outline and white fill combine](../assets/ass-effect-pipeline.svg)

| Tag | Effect on the first pair |
| --- | --- |
| `\an2\q2` | Align the text at bottom center and disable automatic wrapping. |
| `\fad(120,150)` | Fade both events in over 120 ms and out over 150 ms. |
| `\1a&HFF&` | Make the lower layer's fill transparent. |
| `\3c&H7E5D31&\3a&H3A&` | Set the outline color to RGB `#315D7E` and its transparency to 58 on the 0–255 scale. |
| `\blur7.5\bord6.5` | Soften the lower outline. |
| `\blur0.7\bord0\1a&H00&\c&HFFFFFF&` | Keep the upper text opaque and white between fades, with no border. |

[Render the preview](../README.md#render-both-examples) at 1.00 s. To isolate each layer, comment out its partner in a copy of the ASS file. Check that the outline follows the same glyphs, then restore the pair and compare the first and last visible frames. A second pair starts at 3.20 s with a green outline.
