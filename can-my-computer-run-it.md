# 🖥️ Can my computer run it?

**[← Back to the guide](README.md)**

The AI is a 6.16 GB file. Your computer needs enough memory to hold it, plus some room to think.

| Your computer | Will it work? |
|---|---|
| NVIDIA graphics card with **10 GB+** | ✅ Best. Fast answers |
| NVIDIA graphics card with **8 GB** | ✅ Works with a smaller chat memory |
| **16 GB+ RAM**, no graphics card | ✅ Works. Answers come slower |

You also need about **10 GB of free disk space**.

## Let the script check for you

After you download this repo ([Step 1 of the guide](README.md#️-step-1-get-the-tools-and-this-repo)), run:

```bash
python scripts/check.py
```

It reads your memory, graphics card and free disk space, then tells you if the AI will fit. It only reads. It changes nothing.

## Check by hand

- **Windows:** Task Manager → Performance → Memory, and GPU (Dedicated GPU memory)
- **Mac:** Apple menu → About This Mac
- **Linux:** `free -h` for RAM, `nvidia-smi` for the graphics card

## Good to know

- These are estimates from the file size, not speeds measured on every computer.
- If it starts but runs out of memory, use a smaller chat memory. See [Make it fit your computer](README.md#️-make-it-fit-your-computer).
- A phone cannot run it by itself. Your computer runs the AI and your phone is the screen. See [Use it on your phone](README.md#-use-it-on-your-phone).

---

**[← Back to the guide](README.md)** · Ready? **[Install on your PC →](README.md#-install-on-your-pc)**

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md)</sub>
