# Sources and scope · 2026-12-09
- [FFmpeg asr filter](https://ffmpeg.org/ffmpeg-filters.html#asr): recognition result in frame metadata.
- [PocketSphinx](https://pocketsphinx.readthedocs.io/en/latest/): speech recognition engine. Output here is from the installed English model, not a comparison of services.
- [Microsoft Learn: track and manage activities](https://learn.microsoft.com/en-us/dynamics365/sales/manage-activities): calls and tasks are activities. No Dynamics deployment or integration tested.
- Synthetic audio; no real person or customer. FFmpeg 6.1.1 + flite voice slt, bundled US English PocketSphinx acoustic model, language model and dictionary. Listen to note.wav, compare reference.txt with recognition.txt, then fill a localized sheet. Run sh replay.sh in a separate copy with those dependencies to reproduce. No Russian or Kazakh speech benchmark.
