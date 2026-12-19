# Change the outline at a cut

The [timed example](../examples/effects/kyoukai-phase-color-snippets.ass) keeps the first sentence visible across a color change. Two pairs of events meet at 1.37 s. The outgoing pair uses `\fad(120,0)` and the incoming pair uses `\fad(0,180)`. Neither pair fades at the shared boundary.

![Three time ranges with tan, blue, and red outline colors](../assets/portfolio-motion.svg)

ASS color tags store blue, green, and red in that order. For example, `\3c&H86A7D5&` gives an RGB outline of `#D5A786`. The swatches show the underlying colors. Blur, transparency, and the background affect their appearance on screen.

## Compare adjacent frames

Run this PowerShell command from the repository root. The synthetic input supplies one frame every 10 ms. The output begins at 1.36 s and includes the first frame of the blue phase at 1.37 s.

~~~powershell
ffmpeg -n -f lavfi -i "color=c=0x152231:s=1920x1080:r=100:d=1.4" -vf "ass=examples/effects/kyoukai-phase-color-snippets.ass,crop=1920:240:0:840" -ss 1.36 -frames:v 2 cut-%02d.png
~~~

Compare `cut-01.png` and `cut-02.png`. The white lettering should stay in place while the outline changes color. The second phase ends at 7.21 s. The next sentence starts at 7.40 s after a 190 ms gap.
