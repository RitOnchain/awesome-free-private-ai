<div align="center">

<p align="center"><a href="https://github.com/RitOnchain/awesome-free-private-ai"><img alt="Free AI on your laptop. The 54 GB Qwen 3.8 27B AI, now in 6 GB. Paid AI apps: $200 a month, needs internet, message limits, chats on servers. This one: $0 forever, works offline, no limits, chats stay private." src="assets/free-ai-banner.png" width="100%"></a></p>

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)

[![Download](https://img.shields.io/badge/download-6.16_GB-12a06a?style=flat-square)](#-step-2-install-one-command)
[![Cost](https://img.shields.io/badge/cost-$0-12a06a?style=flat-square)](#-what-you-get)
[![Internet](https://img.shields.io/badge/internet-not_needed-1F1E1D?style=flat-square)](#-what-you-get)
[![Model license](https://img.shields.io/badge/model-Apache_2.0-1f7a5a?style=flat-square)](#-credits)
[![Stars](https://img.shields.io/github/stars/RitOnchain/awesome-free-private-ai?style=flat-square&logo=github&color=12a06a)](https://github.com/RitOnchain/awesome-free-private-ai/stargazers)
[![Checked](https://img.shields.io/badge/checked-2026--12--17-1f7a5a?style=flat-square)](#-credits)

[![Learn the maths](https://img.shields.io/badge/Learn_the_maths-hft.md-1f7a5a?style=for-the-badge)](https://hft.md)
[![Claude Code tools](https://img.shields.io/badge/Claude_Code_tools-quants.md-2b4c7e?style=for-the-badge)](https://quants.md)

**[💻 Install on PC](#-install-on-your-pc)** &nbsp;·&nbsp;
**[📱 Use on phone](#-use-it-on-your-phone)** &nbsp;·&nbsp;
**[🔌 Connect apps](#-connect-it-to-other-apps)** &nbsp;·&nbsp;
**[🧾 Cheat sheet](#-cheat-sheet)** &nbsp;·&nbsp;
**[🧯 Fixes](#-fixes)**

<sub>⭐ If this saves you money, star the repo so others can find it, and follow <a href="https://x.com/RitOnchain">@RitOnchain</a> for new free AI tools almost every day.</sub><br/><br/><a href="https://quants.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/sponsors/quants-explore-dark.png"><img alt="AI Trader Library, supported by quants.md. Explore now" src="assets/sponsors/quants-explore-light.png" width="100%"></picture></a>

</div>

---

## 🎁 What you get

**Qwen 3.8 27B** is a 27-billion-parameter open AI model from Alibaba's Qwen team in China. At full size it is a **53.8 GB** download.

This version is built on it and is only **6.16 GB**, almost 9 times smaller. It runs on your own computer.

- 💸 **Free:** no subscription, no API bill, no limits
- 🔒 **Private:** your chats never leave your computer
- ✈️ **Works offline:** turn the Wi-Fi off and it still answers
- 📱 **On your phone too:** chat with it from your phone over your home Wi-Fi

It is built to be a personal assistant: it follows instructions, thinks before it answers and can call tools.

## 📊 Same tests, 9× smaller

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/qwen-vs-6gb-chart-dark.png">
  <img alt="Six tests (IFEval, IFBench, tau2-bench, BFCL v3, BFCL v4, tau3-bench): the 6.16 GB version scores higher than full-size Qwen 3.8 27B and Bonsai 2.5 27B on every one" src="assets/qwen-vs-6gb-chart-light.png" width="100%">
</picture>

On all six tests, the 6 GB version scores higher than full-size Qwen 3.8 27B (53.8 GB), and higher than Bonsai 2.5 27B, another shrunk version of the same model. These scores come from the 6 GB model's makers, not from independent testing. See [Credits](#-credits).

## 🧭 Pick your path

| I want to... | Go to | Time |
|---|---|---|
| 💻 Run it on my computer | [Install on your PC](#-install-on-your-pc) | about 30 to 60 minutes, mostly waiting |
| 📱 Chat with it from my phone | [Use it on your phone](#-use-it-on-your-phone) | 5 minutes, after the PC install |
| 🔌 Use it inside other apps | [Connect it to other apps](#-connect-it-to-other-apps) | 5 minutes |

> [!NOTE]
> The phone does not run the AI itself. Your computer does the thinking, and your phone is the screen. A 6 GB model is too big for phones today.

---

## 💻 Install on your PC

### 🛠️ Step 1: Get the tools and this repo

The AI needs a small engine that you build once on your computer. For that you need three free tools. Pick your system:

<details open>
<summary><b>Windows</b></summary>

Open **PowerShell** and run these one at a time:

```powershell
winget install --id Git.Git -e
winget install --id Kitware.CMake -e
winget install --id Microsoft.VisualStudio.2022.BuildTools -e --override "--add Microsoft.VisualStudio.Workload.VCTools --includeRecommended --passive"
```

The last one is a big download (several GB). When all three finish, **close PowerShell and open it again**.

</details>

<details>
<summary><b>Mac</b></summary>

Open **Terminal** and run:

```bash
xcode-select --install
```

Then install [Homebrew](https://brew.sh) if you don't have it, and run:

```bash
brew install cmake
```

</details>

<details>
<summary><b>Linux (Ubuntu or Debian)</b></summary>

```bash
sudo apt update && sudo apt install -y git cmake build-essential curl
```

</details>

Now download this repo:

```bash
git clone https://github.com/RitOnchain/awesome-free-private-ai
cd awesome-free-private-ai
```

### 📥 Step 2: Install (one command)

**Mac or Linux**

```bash
bash scripts/install.sh
```

**Windows**

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\install.ps1
```

This one command does three things:

1. Downloads the 6.16 GB model file and checks it arrived complete
2. Downloads a small patch the model needs
3. Builds the engine on your computer

It takes a while. The download depends on your internet, and the build takes 5 to 40 minutes. If it stops, run the same command again. The download continues where it left off.

When you see **"Done. Start it with..."**, you are ready.

> [!TIP]
> **NVIDIA graphics card?** The script uses it only if the [CUDA Toolkit](https://developer.nvidia.com/cuda-downloads) is installed. Without it, the AI runs on your processor, which is slower. Install CUDA first, then run the install command.

### 🚀 Step 3: Start it

**Mac or Linux**

```bash
bash scripts/start.sh
```

**Windows**

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\start.ps1
```

Leave that window open. It is the AI running.

### 💬 Step 4: Chat

Open your browser and go to:

```
http://127.0.0.1:8080
```

Type a message. That's it. You are talking to an AI that lives on your computer.

Try turning your Wi-Fi off and asking again. It still answers.

To stop it, go back to the terminal window and press **Ctrl+C**.

---

## 📱 Use it on your phone

Your computer runs the AI. Your phone opens it in the browser. Both must be on the **same Wi-Fi**.

**1. Start it in phone mode on your computer**

Mac or Linux:

```bash
bash scripts/start.sh --phone
```

Windows:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\start.ps1 -Phone
```

**2. Look at what it prints.** You will see a line like this:

```
On your phone:     http://192.168.1.23:8080   (same Wi-Fi only)
```

**3. Type that address into your phone's browser.** The chat page opens.

**4. Make it feel like an app** (optional):

- **iPhone (Safari):** Share button → **Add to Home Screen**
- **Android (Chrome):** ⋮ menu → **Add to Home screen**

Now there is an icon on your phone that opens your own private AI.

> [!IMPORTANT]
> **Keep it on your home Wi-Fi.** In phone mode, any device on the same Wi-Fi can open the chat page. Don't use it on public Wi-Fi such as cafés, hotels or airports. On Windows, if the firewall asks, allow it on **Private** networks only.

<details>
<summary><b>Add a password</b></summary>

Mac or Linux:

```bash
API_KEY=pick-a-password bash scripts/start.sh --phone
```

Windows:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\start.ps1 -Phone -ApiKey pick-a-password
```

On the chat page, open the settings and paste the same password into the API key box.

</details>

<details>
<summary><b>The page doesn't open on my phone</b></summary>

- Check both devices are on the same Wi-Fi. Mobile data won't work.
- Guest Wi-Fi networks often block devices from seeing each other. Use the main network.
- On Windows, allow the app through the firewall when asked.
- The computer must stay awake. If it sleeps, the AI stops.

</details>

---

## 🔌 Connect it to other apps

While it runs, your computer also offers the same kind of API that most AI apps already speak. Any app that lets you set a custom "OpenAI-compatible" server can use it.

| Setting | Value |
|---|---|
| Base URL | `http://127.0.0.1:8080/v1` |
| API key | anything, for example `none` |
| Model name | `private-ai` |

Ready-made examples in [`examples/`](examples):

| File | What it shows |
|---|---|
| [`curl.sh`](examples/curl.sh) | One question from the terminal |
| [`hello.py`](examples/hello.py) | One question from Python |
| [`tool_calling.py`](examples/tool_calling.py) | The AI asking to call your function |
| [`no_thinking.sh`](examples/no_thinking.sh) | Faster answers with thinking turned off |

---

## ⚙️ Make it fit your computer

| I want... | Mac or Linux | Windows (add to the start command) |
|---|---|---|
| Longer chats (more chat memory) | `CTX=32768 bash scripts/start.sh` | `-Ctx 32768` |
| To fix "out of memory" | `CTX=8192 bash scripts/start.sh` | `-Ctx 8192` |
| To force the processor instead of the graphics card | `GPU_LAYERS=0 bash scripts/start.sh` | `-GpuLayers 0` |
| A different port | `PORT=9000 bash scripts/start.sh` | `-Port 9000` |

Chat memory is how much of the conversation the AI can keep in mind. The start script uses 16,384 tokens (about 12,000 words). The model supports up to 262,144, but more chat memory needs more of your computer's memory.

The start script already uses the settings the model's makers recommend. If the AI starts changing names or numbers it should repeat exactly, add `--presence-penalty 0` to the start command.

---

## 🧾 Cheat sheet

Save this picture. It has every command on one page.

<img alt="Cheat sheet: get it, install, start, use on phone, tune" src="assets/cheat-sheet.png" width="100%">

---

## 🧯 Fixes

<details>
<summary><b>"git", "cmake" or "curl" is not installed</b></summary>

Do Step 1 again for your system, then close the terminal and open a new one.

</details>

<details>
<summary><b>Windows: "running scripts is disabled on this system"</b></summary>

Use the full command from this guide. It starts with `powershell -ExecutionPolicy Bypass -File`.

</details>

<details>
<summary><b>The download stopped halfway</b></summary>

Run the install command again. It continues from where it stopped.

</details>

<details>
<summary><b>"The model file is damaged (checksum mismatch)"</b></summary>

Delete the `.gguf` file in the `models` folder and run the install command again.

</details>

<details>
<summary><b>It crashes or says "out of memory" when starting</b></summary>

Use a smaller chat memory: `CTX=8192 bash scripts/start.sh` (Windows: add `-Ctx 8192`). Close other apps, especially browsers with many tabs.

</details>

<details>
<summary><b>It works but answers very slowly</b></summary>

It is running on your processor. That is normal without an NVIDIA graphics card. With one, install the CUDA Toolkit and run the install command again.

</details>

<details>
<summary><b>Can I use this model file in other AI apps?</b></summary>

Not yet. The file needs the patched engine that the install command builds. Apps that bundle their own engine can't load it until they add support.

</details>

Still stuck? [Open an issue](https://github.com/RitOnchain/awesome-free-private-ai/issues/new/choose) and paste the error.

---

## ❓ Questions people ask

**Is it really free?** Yes. The model is free to download and use, even commercially. You only pay for your own electricity.

**Does it need the internet?** Only to install. After that it works with the Wi-Fi off.

**Who can see my chats?** Nobody. They stay on your computer. In phone mode, they travel only over your own Wi-Fi.

**Is it as good as the big paid AIs?** No. It is a strong small assistant, not a replacement for the largest paid models. It is best at everyday tasks: writing, summarising, planning and following instructions.

**Can my phone run it without a computer?** Not today. See the note under [Pick your path](#-pick-your-path).

**Is it a Chinese model?** Partly. The base model, Qwen 3.8 27B, is made by Alibaba's Qwen team in China and is open for anyone to use. The 6 GB version was made from it by a separate company. Either way, it runs on your own computer with the Wi-Fi off, so your chats are not sent to anyone.

**Who made the 6 GB version?** See [Credits](#-credits).

---

## 📝 Honest notes

- This is the model's **first version**, and its makers say they are still training it.
- The scores in the chart are **the makers' own numbers**.
- The memory table on the [Can my computer run it?](can-my-computer-run-it.md) page is an **estimate from the file size**, not measured on every computer. If it works on yours, [tell others](https://github.com/RitOnchain/awesome-free-private-ai/issues/new/choose).
- The install was checked on **Linux**: the patch applies and the engine builds. The Windows and Mac steps follow the same commands but were not test-run for this guide.

---

## 🖥️ Can my computer run it?

Not sure your computer is strong enough? **[Check here →](can-my-computer-run-it.md)**

---

## 🙏 Credits

All credit for the model goes to the people who made it. This repo is only a setup guide and contains no model files.

- **The model** is **Loyal 6GB** by **[Loyal AI](https://loyal.ai/6gb)**, released under Apache 2.0. Model page: [huggingface.co/LoyalAI/loyal-6gb](https://huggingface.co/LoyalAI/loyal-6gb). The install script downloads the model and its engine patch from there.
- **It is built on** [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) by the Qwen team at Alibaba Cloud, also Apache 2.0. The 53.8 GB figure is Qwen 3.8 27B at 16 bits.
- **Bonsai 2.5 27B** in the chart is by PrismML. Loyal AI's page says those scores and the Qwen scores are as reported in PrismML's [whitepaper](https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-5-27b-whitepaper.pdf).
- **The six tests** are IFEval, IFBench, τ²-bench, BFCL v3, BFCL v4 and τ³-bench.
- **The engine** is [llama.cpp](https://github.com/ggml-org/llama.cpp) by ggml-org and its contributors.

Loyal AI also offers the model inside its own app. This guide is for people who want to run the open model file themselves.

## ⚖️ License & disclaimer

This repo's scripts and examples: MIT. Written guide and images: CC BY 4.0. See [LICENSE](LICENSE). The model itself is Apache 2.0 and is hosted by its makers; this repo does not redistribute it.

Unofficial guide. Not affiliated with, endorsed by or connected to Loyal AI, the Qwen team, PrismML or ggml-org. AI can be wrong: check anything important before you rely on it.

---

<div align="center">

⭐ **Star this repo if it saved you money** · Found a problem? [Open an issue](https://github.com/RitOnchain/awesome-free-private-ai/issues/new/choose)

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Facts checked against the model's pages on 2026-12-17</sub>

</div>
