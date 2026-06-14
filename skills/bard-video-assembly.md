---
name: bard-video-assembly
description: Assemble Bard scenes into long episodes and vertical shorts with ffmpeg.
---

# Bard Video Assembly

Episode target:

- 1920x1080
- 30fps
- AAC 192k
- each scene = visual clip + scene voiceover

Short target:

- 1080x1920
- 30fps
- hook/body/turn/CTA

Pattern:

1. Generate or collect one visual per scene.
2. Generate one voiceover per scene.
3. Loop/trim visual to voiceover duration.
4. Normalize each segment.
5. Concatenate.

Do not render private archive text on screen unless explicitly approved. Use aggregate receipts and abstract visual cards by default.
