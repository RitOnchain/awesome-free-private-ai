# CLAUDE.md

**awesome-free-private-ai**: a beginner-friendly guide and helper scripts for running a 6.16 GB, 27B-parameter
open model on your own computer, and chatting with it from a phone over Wi-Fi, by @RitOnchain.

- README.md is hand-written. The "Can my computer run it?" table lives on its own page,
  `can-my-computer-run-it.md`, linked from just above Credits; keep it out of the top of the README. The 6 GB model's own name and its makers appear **only in the Credits section**
  (and in LICENSE and script URLs, where they are needed). Do not add them to the banner, images or the steps.
  Qwen 3.8 27B (the base model, from Alibaba's Qwen team in China) and Bonsai 2.5 27B may be named anywhere.
- Every number (file size, scores, settings, checksum source) must match the model's own pages. Update the
  "checked" date when you re-verify. The scores are the makers' own; keep that sentence next to the chart.
- The model needs llama.cpp at the commit in `runtime/llama-cpp-base-commit.txt` plus the patch in the model
  repo. `scripts/install.*` download both at install time; never copy the patch or model files into this repo.
- `scripts/banner.py` redraws the banners, the comparison chart, the cheat sheet and the social preview.
- Phone mode binds to 0.0.0.0. Keep the "home Wi-Fi only" warning next to it.
- Plain English, short sentences, no hype. Say what was and was not tested.
