# Contributing

Thanks for helping people run a private AI on their own computer. Small, tested fixes are the most useful.

**Good contributions**
- A command that no longer works, or a step that confused you
- A report from your computer: what you have, the speed you got, and whether phone mode worked (open an issue)
- A tested setup for another app
- Clearer wording for beginners

**Rules**
- Test every command you add on a real computer, and say which system you used.
- Facts about the model come from its makers' pages. Link the source in your PR.
- Never commit model files (`.gguf`, `.safetensors`); `.gitignore` blocks them.
- Keep the model's name and its makers in the Credits section only, and keep that section intact.
- Plain English, short sentences, no hype, no benchmark claims without a source.

Run before a PR:

```bash
python -m py_compile scripts/*.py examples/*.py
bash -n scripts/*.sh examples/*.sh
```
