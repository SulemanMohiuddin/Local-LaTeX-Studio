<div align="center">

# Local L<sup>A</sup>T<sub>E</sub>X Studio

### Your own LaTeX compiler, wrapped in a nice browser workspace and running on your machine.

*No compile quotas or timeout roulette, and your manuscript never leaves your computer.*

<p>
  <img src="https://img.shields.io/badge/Docker-one_command-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker: one command">
  <img src="https://img.shields.io/badge/Streamlit-UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit UI">
  <img src="https://img.shields.io/badge/TeX_Live-pdfLaTeX_·_XeLaTeX_·_LuaLaTeX-1B5E3A?style=for-the-badge&logo=latex&logoColor=white" alt="pdfLaTeX, XeLaTeX, LuaLaTeX">
</p>
<p>
  <img src="https://img.shields.io/badge/runs-100%25_locally-20A779?style=flat-square" alt="Runs locally">
  <img src="https://img.shields.io/badge/compile_timeout-up_to_15_min-6C63FF?style=flat-square" alt="Timeout up to 15 minutes">
  <img src="https://img.shields.io/badge/platforms-Windows_·_macOS_·_Linux-555?style=flat-square" alt="Windows, macOS, Linux">
</p>

<img src="Latex%20Studio/assets/screenshots/compile-demo.gif" alt="Local LaTeX Studio compiling the sample project: click Compile PDF, the status turns green, and the typeset PDF appears" width="95%">

<sub>☝️ Real recording of the app compiling its sample project with pdfLaTeX in about 4 seconds.</sub>

**[🚀 Install in 5 minutes](#-installation-the-5-minute-version)** ·
**[🧭 Tour](#-a-quick-tour)** ·
**[📖 How to use it](#-using-the-studio)** ·
**[🩺 Troubleshooting](#-when-latex-gets-moody-troubleshooting)** ·
**[❓ FAQ](#-faq)**

</div>

---

## 👋 What is this?

If you've ever watched an online LaTeX editor give up on your 80-page thesis with a *"compile timeout"*, this project is for you.

**Local LaTeX Studio** is a small, focused LaTeX workspace that you open in your browser. The actual typesetting happens on **your own computer**, inside a Docker container that ships with a full TeX Live toolchain. You get:

| | |
|:--|:--|
| ✍️ **Write** | Edit your `.tex` source in a clean, dark code pane |
| ⚙️ **Compile** | One click with **pdfLaTeX**, **XeLaTeX** or **LuaLaTeX**, powered by `latexmk` |
| 👀 **Preview** | The PDF appears right next to your source, with page, zoom, print and download controls |
| 🩺 **Diagnose** | When it breaks, the status bar tells you *which file and which line* |
| 📦 **Pack up** | Import a whole project from a ZIP, and export it back out the same way |

> [!NOTE]
> This is a **personal, local** workspace, not an Overleaf clone. There's no real-time collaboration, cloud sync or built-in Git. It does one thing and does it on your machine: turn `.tex` into `.pdf`.

---

## 🚀 Installation (the 5-minute version)

> **TL;DR** for people who already have Docker:
> ```bash
> git clone https://github.com/<YOUR-USERNAME>/<YOUR-REPOSITORY>.git
> cd "<YOUR-REPOSITORY>/Latex Studio"
> docker compose up --build
> ```
> Then open **<http://localhost:8501>**. That's it. 🎉

Never used Docker before? No problem. Follow the four steps below.

### Step 1 · Install Docker 🐳

Docker is what lets the Studio carry its whole TeX installation around with it, so you don't have to install LaTeX yourself.

| Your OS | What to install |
|:--|:--|
| 🪟 **Windows 10/11** | [Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/) (accept the **WSL 2** option when asked) |
| 🍎 **macOS** | [Docker Desktop for Mac](https://docs.docker.com/desktop/setup/install/mac-install/) (choose Apple Silicon or Intel) |
| 🐧 **Linux** | [Docker Engine](https://docs.docker.com/engine/install/) + the [Compose plugin](https://docs.docker.com/compose/install/linux/) |

After installing, **start Docker Desktop** and wait until it says the engine is running. Then check it from a terminal:

```bash
docker --version
docker compose version
```

If both print a version number, you're good to go. ✅

### Step 2 · Get the code 📥

Pick whichever feels easier:

<table>
<tr>
<td width="50%" valign="top">

**🖱️ Option A: Download a ZIP**

1. Click the green **`<> Code`** button at the top of this page.
2. Choose **Download ZIP**.
3. Unzip it somewhere you'll remember (e.g. `Documents`).
4. Open the unzipped folder, then the **`Latex Studio`** folder inside it.

</td>
<td width="50%" valign="top">

**⌨️ Option B: Clone with Git**

```bash
git clone https://github.com/<YOUR-USERNAME>/<YOUR-REPOSITORY>.git
cd "<YOUR-REPOSITORY>/Latex Studio"
```

</td>
</tr>
</table>

### Step 3 · Open a terminal in the `Latex Studio` folder 💻

<details>
<summary><b>🪟 Windows:</b> how do I do that?</summary>

Open the `Latex Studio` folder in File Explorer, click the address bar, type `powershell` and press **Enter**. A PowerShell window opens right in that folder.

Or right-click an empty space inside the folder and choose **Open in Terminal**.
</details>

<details>
<summary><b>🍎 macOS:</b> how do I do that?</summary>

Open **Terminal**, type `cd ` (with a space), drag the `Latex Studio` folder into the Terminal window, and press **Enter**.
</details>

<details>
<summary><b>🐧 Linux:</b> how do I do that?</summary>

Right-click inside the folder in your file manager and choose **Open in Terminal**, or `cd` into it.
</details>

### Step 4 · Launch it 🚀

```bash
docker compose up --build
```

Then open **<http://localhost:8501>** in your browser.

> [!IMPORTANT]
> ☕ **The first launch is slow, and that's expected.** Docker downloads Ubuntu plus several gigabytes of TeX Live packages. Grab a coffee. Every launch after that reuses the built image and starts in seconds.

Keep that terminal window open while you work, because it *is* the Studio.

### Stopping, restarting & updating

| I want to… | Run this (inside `Latex Studio`) |
|:--|:--|
| ⏹️ Stop the Studio | Press <kbd>Ctrl</kbd> + <kbd>C</kbd> in its terminal, or `docker compose down` |
| ▶️ Start it again later | `docker compose up` |
| 🌙 Run it in the background | `docker compose up -d` |
| 🔄 Rebuild after changing the `Dockerfile` | `docker compose up --build` |

> [!TIP]
> Your projects live in `Latex Studio/workspace/` on your own disk, so **`docker compose down` never deletes them**.

---

## 🧭 A quick tour

<p align="center">
  <img src="Latex%20Studio/assets/screenshots/split-view.png" alt="Split view: LaTeX source on the left, compiled PDF on the right, sidebar with workspace and compiler choices" width="100%">
</p>

That's the whole app on one screen:

- **Left sidebar:** your projects, the compiler picker, the file tree, upload/import and export.
- **Toolbar:** pick the main document, change the layout, set the timeout, and the big green **Compile PDF** button.
- **Status line:** a single line that tells you how the last build went.
- **Source pane** (dark) and **Preview pane** (paper-white), side by side.

### Meet the three engines

<table>
<tr>
<td width="36%" valign="top">
<img src="Latex%20Studio/assets/screenshots/engines.png" alt="Compiler picker in the sidebar showing pdfLaTeX, XeLaTeX and LuaLaTeX" width="100%">
</td>
<td valign="top">

| Engine | Pick it when… |
|:--|:--|
| 🏛️ **pdfLaTeX** | You're using a journal template, an IEEE class, or most university thesis templates. The classic, and the safe default. |
| 🌍 **XeLaTeX** | You need native Unicode or your own system/OpenType fonts, e.g. multilingual documents. |
| 🌙 **LuaLaTeX** | You want modern font handling or Lua scripting inside the build. |

Not sure? Stick with **pdfLaTeX**. If your template's docs say "compile with XeLaTeX", switch it in the sidebar.

</td>
</tr>
</table>

### Read the PDF without leaving the app

<p align="center">
  <img src="Latex%20Studio/assets/screenshots/preview-mode.png" alt="Preview layout showing the typeset sample paper with page, zoom, Open, Print and Download controls" width="100%">
</p>

Switch **Layout → Preview** for a full-width reading view. The preview bar has page navigation, zoom (− / Fit / +), **Open** in a new tab, **Print**, and **Download**.

---

## 📖 Using the Studio

A sample project called **`Sample_Research_Project`** is created for you on first launch, so you can hit **Compile PDF** right away and watch it work. *(Its author, data and references are all made up for demonstration.)*

### 1️⃣ Create a project or bring your own

<table>
<tr>
<td width="34%" valign="top">
<img src="Latex%20Studio/assets/screenshots/new-project.png" alt="New project popover with a Project name field and Create project button" width="100%">
</td>
<td valign="top">

**Starting fresh?** Click **＋ New project** in the sidebar, give it a name, and hit **Create project**.

**Already have a project** (from Overleaf, a colleague, or an old laptop)? Zip it up and use **Import project ZIP**. The folder structure is kept exactly as-is, and unsafe paths and symlinks are rejected for your protection.

> 💡 Coming from Overleaf? Use **Menu → Download → Source** there, then import that ZIP here.

</td>
</tr>
</table>

### 2️⃣ Add files

<table>
<tr>
<td width="34%" valign="top">
<img src="Latex%20Studio/assets/screenshots/upload-panel.png" alt="Upload files panel with a file picker, a destination folder field and an Add uploaded files button" width="100%">
</td>
<td valign="top">

Open **Upload files**, pick one or many files (figures, `.bib`, `.cls`, `.sty`…), optionally type a **destination folder** like `figures`, then press **Add uploaded files**.

Everything appears in the **File tree**, with your main document tagged <code>MAIN</code>.

</td>
</tr>
</table>

### 3️⃣ Pick your main document

Use the **Main document** dropdown above the editor. The Studio automatically picks `main.tex` or `paper.tex` if it finds one.

### 4️⃣ Write

Type in the dark source pane. The badge in its corner shows **● Saved** or **● Unsaved changes**.

| Action | How |
|:--|:--|
| Apply your edit | <kbd>Ctrl</kbd> + <kbd>Enter</kbd> |
| Save to disk | **Save .tex changes** button |
| Lazy option 😌 | Just press **Compile PDF**. It saves unsaved edits first. |

### 5️⃣ Compile

Hit **▶ Compile PDF**. Then glance at the status line, which will be one of these two:

<p align="center">
  <img src="Latex%20Studio/assets/screenshots/status-ok.png" alt="Green status: Compilation completed successfully, pdfLaTeX, 3.9 s, main.tex" width="100%">
  <img src="Latex%20Studio/assets/screenshots/status-fail.png" alt="Red status: Compilation failed, ./main.tex:16, LaTeX Error: File figures/missing-plot not found" width="100%">
</p>

🟢 **Green** means your PDF is ready in the preview. It also shows the engine, the build time and the file.
🔴 **Red** means something went wrong, and the line points to the **file and line number** of the first error. The full **Compilation log** opens automatically below:

<p align="center">
  <img src="Latex%20Studio/assets/screenshots/build-log-error.png" alt="Compilation log ending with: main.tex:16 LaTeX Error: File figures/missing-plot not found" width="100%">
</p>

> In this example, line 16 refers to `figures/missing-plot`, which doesn't exist. Upload the image (or fix the path), compile again, and you're back to green. ✅

### 6️⃣ Make room ↔️

<table>
<tr>
<td width="34%" valign="top">
<img src="Latex%20Studio/assets/screenshots/layout-popover.png" alt="Layout menu with Editor, Split and Preview views, an Editor width slider at 50% and a Pane height slider at 860 px" width="100%">
</td>
<td valign="top">

The **Layout** menu in the toolbar has:

- **View:** `Editor` · `Split` · `Preview`
- **Editor width:** how much of Split view the source gets (20–80%)
- **Pane height:** 480–1600 px for tall monitors

💡 Collapse the sidebar with **«** for even more space.

</td>
</tr>
</table>

### 7️⃣ Give big documents more time ⏱️

<p align="center">
  <img src="Latex%20Studio/assets/screenshots/timeout-popover.png" alt="Compile timeout slider set to 300 seconds" width="70%">
</p>

The **⏱ 300 s** button sets the compile timeout, anywhere from **60 seconds to 15 minutes**. Heavy TikZ/PGFPlots figures or huge bibliographies may need more time. A longer timeout won't fix a genuine error, though. For that, read the red status line.

### 8️⃣ Take it with you 📦

| Want… | Do this |
|:--|:--|
| The PDF | **Download** in the preview bar |
| The whole project | Sidebar → **Prepare project ZIP** → **Download project ZIP** |

The exported ZIP leaves out the temporary `.latex_cache` build folder, so it stays small and clean.

---

## 📂 Where do my files live?

On **your** disk, in a normal folder you can open, back up or sync however you like:

```text
Latex Studio/
└── workspace/
    └── projects/
        ├── Sample_Research_Project/
        │   ├── main.tex
        │   ├── references.bib
        │   └── .latex_cache/        ← build artefacts (safe to delete)
        └── My_Thesis/
```

Docker mounts this folder into the container, so files survive restarts, rebuilds and `docker compose down`.

---

## 🩺 When LaTeX gets moody (troubleshooting)

<details>
<summary><b>😶 <code>docker: command not found</code> / "docker is not recognized"</b></summary>

Docker isn't installed, or your terminal was opened before installing it. Install Docker (Step 1), **close and reopen** the terminal, and try `docker --version` again.
</details>

<details>
<summary><b>🔌 "Cannot connect to the Docker daemon"</b></summary>

Docker is installed but not running. Start **Docker Desktop**, wait for "Engine running", then rerun `docker compose up --build`.
</details>

<details>
<summary><b>🚧 "Port 8501 is already allocated"</b></summary>

Something else (maybe another Streamlit app) is using port 8501. Either stop it, or edit `docker-compose.yml`:

```yaml
ports:
  - "8502:8501"   # then open http://localhost:8502
```
</details>

<details>
<summary><b>🐌 The first build takes forever</b></summary>

That's normal. It's downloading several GB of TeX Live. It only happens once. If it fails halfway, check your internet connection and disk space, then run `docker compose up --build` again. Docker reuses any build steps that already finished.
</details>

<details>
<summary><b>📦 <code>File 'something.sty' not found</code></b></summary>

The image includes a broad set of TeX Live collections (latex-extra, science, publishers, fonts, bibtex-extra, biber…), but not every CTAN package. Two fixes:

1. **Quick:** upload the missing `.sty` / `.cls` file into your project.
2. **Permanent:** add the relevant `texlive-*` package to the `Dockerfile`, then `docker compose up --build`.
</details>

<details>
<summary><b>⏰ "Compilation exceeded the … second local timeout"</b></summary>

Raise the timeout with the **⏱** button (up to 900 s). If it still times out, look at the last lines of the log to see which figure or step is grinding.
</details>

<details>
<summary><b>🤔 I fixed the error but it still fails / the log says "Nothing to do"</b></summary>

`latexmk` caches results in `.latex_cache`. If it seems stuck on an old error, delete the project's `.latex_cache` folder (in `workspace/projects/<your project>/`) and compile again.
</details>

<details>
<summary><b>🫥 The preview is blank</b></summary>

The preview only shows up after a **successful** build. Check the status line. If it's red, fix the first error and compile again. If it's green but blank, click **Open** in the preview bar to view the PDF in a new tab.
</details>

<details>
<summary><b>👻 My projects disappeared!</b></summary>

Make sure you launched from the **same** `Latex Studio` folder as before. Projects live in `Latex Studio/workspace/projects/`. A fresh download in a different folder starts with an empty workspace.
</details>

---

## ❓ FAQ

<details>
<summary><b>Do I need to install LaTeX myself?</b></summary>

Nope. The Docker image brings its own TeX Live. That's the whole point. 😄
</details>

<details>
<summary><b>Does it work offline?</b></summary>

Yes, once the first build is done. Docker needs the internet only to download the image ingredients the first time.
</details>

<details>
<summary><b>Can I run it without Docker?</b></summary>

Yes, if you already have a TeX distribution that includes `latexmk` (e.g. TeX Live) and Python 3.10 or newer:

```bash
cd "Latex Studio"
pip install -r requirements.txt
streamlit run app.py
```

Docker is still recommended, because it guarantees the same TeX setup on every machine. Without Docker, missing packages are up to your local TeX install.
</details>

<details>
<summary><b>How is this different from Overleaf?</b></summary>

| | 🏠 Local LaTeX Studio | ☁️ Hosted editors |
|:--|:--|:--|
| Where it compiles | Your computer | The provider's servers |
| Compile time limit | You choose (up to 15 min) | Depends on the provider and plan |
| TeX environment | Yours to change (`Dockerfile`) | Managed by the provider |
| Your files | A folder on your disk | In the cloud |
| Collaboration | ✗ | ✓ Usually their superpower |
| Setup | Docker + one command | None |

They're great tools. This one is for when you want control.
</details>

<details>
<summary><b>Can I put it on a server and share it?</b></summary>

Please don't expose it directly to the internet. There's **no login or authentication**, and it compiles whatever it's given. It's designed for `localhost`.
</details>

---

## 🗂️ What's in the box

```text
.
├── README.md                  ← you are here 👋
├── docs/
│   └── index.html             ← a landing page (ready for GitHub Pages)
└── Latex Studio/
    ├── app.py                 ← the Streamlit app
    ├── styles.css             ← the look & feel
    ├── pdf_viewer.html        ← the PDF preview toolbar
    ├── Dockerfile             ← Ubuntu 24.04 + TeX Live + latexmk + Python
    ├── docker-compose.yml     ← port 8501 + the workspace/ mount
    ├── requirements.txt
    ├── .streamlit/config.toml ← theme
    ├── starter_project/       ← the fictional sample paper
    ├── assets/screenshots/    ← the images in this README
    └── workspace/             ← created on first run; your projects live here
```

> 🌐 **Bonus:** `docs/index.html` is a stand-alone landing page. Turn on **Settings → Pages → Deploy from branch → `/docs`** to host it on GitHub Pages.

---

## 🔐 Good to know

- 🏠 **Local only.** No authentication. Keep it on `localhost`.
- 📁 **Only import ZIPs you trust.** Unsafe paths and symlinks are rejected, but you're still compiling someone else's code, so treat unknown sources with care.
- 🧪 **The sample project is fiction.** The author, institution, data and references are invented. Replace them before real use.
- 🧰 **Broad but not exhaustive TeX.** Some niche packages may need adding to the `Dockerfile`.

## 🤝 Contributing

Found a bug, or have a LaTeX project that won't compile? Open an issue and include:

- your OS and `docker --version`
- the engine you picked
- the **first** error from the log (the red status line is a great start)
- a minimal example project, with anything private removed

## 📜 License

No license has been chosen yet. Until a `LICENSE` file is added, all rights are reserved by the author. If you'd like others to reuse this, [choosealicense.com](https://choosealicense.com/) makes picking one painless.

---

<div align="center">

**Write locally. Compile locally. Sleep soundly.** 😴📄

<sub>Made with ☕ and an unreasonable number of <code>\begin{document}</code>s, for researchers, students, engineers and everyone who's ever fought a compile timeout.</sub>

</div>
