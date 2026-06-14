---
name: bard-elevenlabs-voice
description: Voice profile and ElevenLabs payload rules for the Bard narrator.
---

# Bard ElevenLabs Voice

Target voice:

- low register
- warm documentary narrator
- weary but intimate
- dry precision
- slow-to-moderate pace
- campfire, not trailer voice

The current Bard voice id is `29aLP4NwY8kDoV1IOZXi`.

Recommended ElevenLabs settings:

```json
{
  "model_id": "eleven_multilingual_v2",
  "voice_settings": {
    "stability": 0.47,
    "similarity_boost": 0.76,
    "style": 0.28,
    "use_speaker_boost": true
  }
}
```

Use `xi-api-key` only. Do not combine with an Authorization header. Generate one audio file per scene.
