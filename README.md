<div align="center">

<img src="Latex%20Studio/assets/interface-overview.png" alt="Local LaTeX Studio preview" width="96%">

# ✨ Local LaTeX Studio

### **A focused LaTeX workspace that runs on your machine.**

Write. Compile. Inspect. Export. — without depending on a hosted compile session.

<p>
  <a href="https://www.docker.com/products/docker-desktop/"><img src="https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker ready"></a>
  <img src="https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/LaTeX-pdfLaTeX%20%7C%20XeLaTeX%20%7C%20LuaLaTeX-008080?style=for-the-badge" alt="LaTeX engines">
</p>
<p>
  <img src="https://img.shields.io/badge/Execution-Local-20A779?style=flat-square" alt="Local execution">
  <img src="https://img.shields.io/badge/Interface-Browser--based-6C63FF?style=flat-square" alt="Browser based">
  <img src="https://img.shields.io/badge/License-Not%20specified-lightgrey?style=flat-square" alt="License not specified">
</p>

[🚀 Get Started](#-quick-start) &nbsp;·&nbsp; [✨ Features](#-features) &nbsp;·&nbsp; [📖 User Guide](#-using-the-studio) &nbsp;·&nbsp; [🐛 Troubleshooting](#-troubleshooting)

<img src="Latex%20Studio/assets/workflow-demo.gif" alt="Animated Local LaTeX Studio workflow" width="92%">

*Import a project → choose an engine → compile locally → preview and export your PDF.*

</div>

> [!NOTE]
> **Local LaTeX Studio** is a self-hosted, browser-based LaTeX editor and compiler. The browser is the interface; Docker runs the application and TeX toolchain locally on your computer.

> [!IMPORTANT]
> This project is designed for local use. It is not a full Overleaf replacement and does not currently include real-time collaboration, cloud sync, or in-app Git integration.

## 🧭 Navigate this README

| Start here | Build & use | More information |
|:--|:--|:--|
| [Why Local LaTeX Studio?](#-why-local-latex-studio) | [Installation](#-installation) | [Online editor comparison](#-local-vs-online-latex-editors) |
| [Features](#-features) | [Quick start](#-quick-start) | [Troubleshooting](#-troubleshooting) |
| [Interface preview](#-interface-preview) | [Using the Studio](#-using-the-studio) | [Project structure](#-project-structure) |
| [Requirements](#-requirements) | [File storage](#-where-your-files-are-stored) | [Publish on GitHub](#-publish-this-project-on-github) |

---

> **The idea:** stop treating a browser-based compile service as the only way to build a LaTeX document. Local LaTeX Studio gives you a browser interface while the actual compilation runs on your own computer inside a Docker container.

## 🧭 Navigation

- [Why Local LaTeX Studio](#-why-local-latex-studio)
- [What it can do](#-features)
- [Interface preview](#-interface-preview)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [Quick start](#-quick-start)
- [Using the Studio](#-using-the-studio)
- [Where your files are stored](#-where-your-files-are-stored)
- [Local vs. online LaTeX editors](#-local-vs-online-latex-editors)
- [Troubleshooting](#-troubleshooting)
- [Project structure](#-project-structure)
- [Publish on GitHub](#-publish-this-project-on-github)
- [Limitations and security](#-limitations-and-security)

## 🚀 Why Local LaTeX Studio?

Online LaTeX editors are convenient, especially for collaboration. However, a hosted compilation environment can become restrictive when a project grows or has demanding dependencies. Depending on the service and plan, users may encounter compile-time limits, resource constraints, package or class-file availability issues, and less control over the underlying TeX environment.

Local LaTeX Studio takes a different approach:

- **Compile on your own machine** instead of relying on a remote compile session.
- **Control the compile timeout** from the application (60–900 seconds).
- **Keep project files locally** in a persistent workspace folder.
- **Use a Docker-based TeX environment** with a broad set of commonly used LaTeX packages.
- **Inspect the compiler output** when a document fails to build.

This is not a claim that Overleaf or other online editors always fail. They are valuable tools. Local LaTeX Studio is an alternative for users who want more control over compilation, local files, and their working environment.

## ✨ Features

| Feature | What it does |
|---|---|
| 🗂️ Project workspace | Create and switch between separate LaTeX projects. |
| 📤 File uploads | Add one or multiple files, including figures, bibliography files, `.cls`, and `.sty` files. |
| 📦 ZIP import | Import an existing LaTeX project while preserving its directory structure. |
| 📝 Quick source editor | Open, edit, and save the selected root `.tex` file. |
| ⚙️ Multiple engines | Compile with **pdfLaTeX**, **XeLaTeX**, or **LuaLaTeX**. |
| ⏱️ Adjustable timeout | Set a local compile timeout from 60 seconds up to 15 minutes. |
| 📋 Build logs | Inspect compiler output and error messages. |
| 📑 PDF preview | View the generated PDF inside the application. |
| ⬇️ PDF download | Download the compiled document. |
| 📤 ZIP export | Package a project for backup or transfer, excluding the temporary compile cache. |
| 🧪 Starter project | A fictional research-paper project with synthetic data is included as a ready-to-open example. |

### ⚡ At a glance

| | |
|:--|:--|
| **Interface** | Streamlit app opened at `http://localhost:8501` |
| **Runtime** | Docker container on your own computer |
| **Engines** | pdfLaTeX · XeLaTeX · LuaLaTeX |
| **Projects** | Persistent local workspace with ZIP import/export |
| **Build control** | Adjustable timeout from 60 to 900 seconds |

> [!TIP]
> If you are new to Docker, follow [Requirements](#-requirements) first. Once Docker is running, the normal launch process is just one command: `docker compose up --build`.

## 🖥️ Interface preview

<p align="center">
  <img src="Latex%20Studio/assets/interface-overview.png" alt="Illustrative Local LaTeX Studio interface overview" width="96%">
</p>

<sub><strong>Note:</strong> This is an illustrative interface overview, not a captured application screenshot. The controls and workflow shown correspond to the current application. Add real screenshots from your own running instance in `Latex Studio/assets/screenshots/` when preparing a release.</sub>

### Suggested screenshots for the repository

For a polished project page, capture these screens after launching the app:

1. `01-workspace.png` — project selector and file tree.
2. `02-upload.png` — upload individual files and import a ZIP.
3. `03-editor.png` — selected `.tex` file in the quick editor.
4. `04-compile.png` — compiler selection and compile button.
5. `05-pdf-preview.png` — generated PDF preview and download control.
6. `06-build-log.png` — compilation log, including an example successful build.

Save the captures in `Latex Studio/assets/screenshots/` and embed them in this README using relative image links. Avoid including private manuscript content, personal information, API keys, or confidential project files in screenshots.

## 💻 Requirements

- Windows, macOS, or Linux computer supported by Docker Desktop / Docker Engine.
- Docker installed and running.
- Docker Compose (included with Docker Desktop on Windows and macOS).
- Internet access for the initial Docker image build, which downloads the required operating-system and TeX packages.
- Enough free disk space for the Docker image and TeX Live packages. The first build can download several gigabytes.

### Install Docker

- **Windows:** [Install Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/). The WSL 2 backend is the usual choice for supported systems.
- **macOS:** [Install Docker Desktop for Mac](https://docs.docker.com/desktop/setup/install/mac-install/).
- **Linux:** [Install Docker Engine](https://docs.docker.com/engine/install/) and [Docker Compose](https://docs.docker.com/compose/install/).

After installation, launch Docker Desktop (if applicable) and verify that Docker is available in a terminal:

```bash
docker --version
docker compose version
```

## 📥 Installation

### Option 1 — Download the project from GitHub

1. Open this repository on GitHub.
2. Select **Code → Download ZIP**.
3. Extract the downloaded ZIP to a convenient location.
4. Open the extracted repository folder. You should see `README.md` and `Latex Studio/`.
5. Open a terminal inside the `Latex Studio` folder.

### Option 2 — Clone the repository

```bash
git clone https://github.com/<YOUR-USERNAME>/<YOUR-REPOSITORY>.git
cd <YOUR-REPOSITORY>/"Latex Studio"
```

Replace the placeholders with the GitHub username and repository name you choose.

## ⚡ Quick start

From inside the **`Latex Studio`** folder, run:

```bash
docker compose up --build
```

What happens next:

1. Docker builds the application image from the included `Dockerfile`.
2. The image installs Python, Streamlit, `latexmk`, TeX Live packages, and supporting tools.
3. Docker starts the Local LaTeX Studio web application.
4. The application becomes available in your browser.

Open:

<p align="center">
  <a href="http://localhost:8501"><strong>http://localhost:8501</strong></a>
</p>

Keep the terminal window and Docker container running while using the application. The first build takes longer because it downloads the TeX environment; later starts reuse the built image.

### Stop the application

Press `Ctrl + C` in the terminal running Compose. To stop and remove the Compose container, run:

```bash
docker compose down
```

Your project files are stored in the mounted local workspace and are not removed by `docker compose down`.

## 🧑‍💻 Using the Studio

### 1. Open or create a project

When the application starts, the workspace appears in the sidebar. A project named **`Sample_Research_Project`** is seeded automatically from the included starter project.

To create another project:

1. Enter a name in **Project name**.
2. Select **Create project**.
3. Choose the new project from the project selector.

### 2. Upload a LaTeX project

You can add files in either of two ways:

**Upload individual files**

1. Select one or more files using **Choose one or more files**.
2. Optionally enter a destination folder, such as `figures` or `sections`.
3. Select **Add uploaded files**.

**Import a complete project ZIP**

1. Select the ZIP file under **Or import a complete project ZIP**.
2. Select **Import ZIP into this project**.
3. The archive's directory structure is extracted into the selected project.

Make sure the project contains its required `.tex`, `.bib`, `.cls`, `.sty`, image, and other supporting files.

### 3. Select the main `.tex` file

In **Main document**, select the root `.tex` file you want to compile. The application automatically prefers common names such as `main.tex`, `access_precompiled_diagrams.tex`, or `paper.tex` when available.

### 4. Edit your source (optional)

Expand **Quick editor** to edit the selected `.tex` file. Select **Save `.tex` changes** before compiling if you have made edits.

The quick editor is a basic source editor; it is not a full IDE with syntax-aware refactoring or live collaboration.

### 5. Choose the LaTeX engine and timeout

Use the sidebar's **Compiler settings**:

- `pdfLaTeX` — a common choice for traditional LaTeX documents.
- `XeLaTeX` — useful for Unicode and system/OpenType font workflows.
- `LuaLaTeX` — useful for Lua-based and modern font workflows.

Set **Compile timeout** as needed. The available range is 60 to 900 seconds. A longer timeout gives complex documents more time, but it does not fix missing files, invalid LaTeX commands, or package errors.

### 6. Compile and inspect the result

1. Select **⚙️ Compile PDF**.
2. Wait for the local compilation to finish.
3. If successful, use **PDF preview** to inspect the output.
4. Select **⬇️ Download compiled PDF** to save the result.
5. If compilation fails, expand **Compilation log** and inspect the reported error and source line.

### 7. Export your project

Under **Export project**, select **Prepare project ZIP**, then **Download project ZIP**. The exported archive includes project files but excludes the temporary `.latex_cache` build directory.

## 📂 Where your files are stored

The Docker Compose configuration mounts the local `workspace/` directory into the container. Projects are stored under:

```text
Latex Studio/
└── workspace/
    └── projects/
        ├── Sample_Research_Project/
        └── Your_Project_Name/
```

This is a bind-mounted directory, so files persist on your computer when the container stops or is recreated. You can back up the workspace using your normal file backup process or the application's ZIP export.

## ⚖️ Local vs. online LaTeX editors

Hosted editors are excellent for browser-first collaboration and quick access from multiple devices. The trade-off is that compilation takes place in an environment managed by the provider. Depending on the service, project size, and subscription tier, users may encounter compile-time quotas, resource limits, unavailable packages, or less control over the TeX installation. These are service- and plan-dependent constraints, not universal failures.

Local LaTeX Studio is aimed at a different need: **control over the build environment and a persistent local project workspace.**

| Consideration | Local LaTeX Studio | Hosted online editor |
|---|---|---|
| Where compilation runs | Your computer, inside Docker | Provider-managed infrastructure |
| Internet connection | Needed for initial image build; not normally needed for local compiling afterward | Usually required for editing and compiling in the browser |
| Compile resources | Uses resources available to your computer | Depends on provider infrastructure and plan |
| Compile timeout | Configurable locally, up to 900 seconds in this app | Depends on provider and subscription tier |
| TeX environment | Defined by the included Dockerfile; can be modified | Defined and maintained by the provider |
| Project storage | Local workspace folder | Commonly cloud-hosted project storage |
| Collaboration | Not included | Often a major strength of online editors |
| Setup | Requires Docker and an initial image build | Usually starts directly in the browser |

### Why use a local compiler?

Large documents can involve many figures, bibliography passes, custom document classes, TikZ/PGFPlots diagrams, and other packages. In a hosted environment, the available resources and compilation limits are controlled by the service. When a project approaches those limits, a build may time out or become difficult to diagnose.

With Local LaTeX Studio, the compile process runs in a Docker container on your machine. You can adjust the timeout, inspect the full available build log, and modify the TeX environment by changing the Dockerfile. This can be useful when working with complex academic papers, theses, technical reports, and figure-heavy documents.

**A fair trade-off:** local compilation shifts responsibility to your computer. A large project may use substantial RAM, CPU, and disk space. You also manage your own package environment and backups. Online editors remain useful for collaboration and zero-setup access.

## 🛠️ Troubleshooting

<details>
<summary><strong>Docker command is not recognized</strong></summary>

Install Docker Desktop / Docker Engine, restart your terminal, and verify `docker --version`. On Windows or macOS, make sure Docker Desktop is running.
</details>

<details>
<summary><strong>Cannot connect to the Docker daemon</strong></summary>

Start Docker Desktop and wait until its engine is ready. Then retry `docker compose up --build`.
</details>

<details>
<summary><strong>Port 8501 is already in use</strong></summary>

Another process may be using port `8501`. Stop that process, or change the host-side port mapping in `docker-compose.yml`. For example, `8502:8501` makes the app available at `http://localhost:8502`.
</details>

<details>
<summary><strong>LaTeX package or class file is missing</strong></summary>

Check the compilation log for the missing `.sty` or `.cls` file. Add the required project-local file to the project, or extend the TeX package installation in the `Dockerfile` and rebuild the image with `docker compose up --build`. Not every CTAN package is guaranteed to be included in the current image.
</details>

<details>
<summary><strong>Compilation timed out</strong></summary>

Increase the **Compile timeout** slider (up to 900 seconds). If the document still times out, inspect the final lines of the build log and consider whether a figure, TikZ/PGFPlots operation, or repeated build step is unusually expensive.
</details>

<details>
<summary><strong>PDF preview does not appear</strong></summary>

Confirm that compilation completed successfully and that the PDF was generated. If the compile failed, resolve the first LaTeX error in the log and compile again.
</details>

<details>
<summary><strong>My project disappeared</strong></summary>

Confirm that you are using the same extracted `Latex Studio` directory. The persistent project data is in `Latex Studio/workspace/projects/`. Avoid deleting this directory if you want to retain your projects.
</details>

## 🗃️ Project structure

```text
Repository/
│
├── README.md
│
└── Latex Studio/
    ├── app.py                 # Streamlit application
    ├── Dockerfile             # Local Python + TeX Live environment
    ├── docker-compose.yml     # App service and persistent workspace mount
    ├── requirements.txt       # Python dependencies
    ├── .dockerignore
    ├── README.txt             # Original quick-start notes
    ├── starter_project/       # Fictional sample manuscript and bibliography
    ├── assets/
    │   ├── interface-overview.png
    │   ├── workflow-demo.gif
    │   └── screenshots/       # Add real app screenshots here
    └── workspace/             # Created automatically for local projects
```

## ☁️ Publish this project on GitHub

The intended repository layout is simple: **one `README.md` at the repository root and the complete application inside `Latex Studio/`.**

### Method A — Upload through the GitHub website

1. Sign in to [GitHub](https://github.com/).
2. Select **New repository**.
3. Enter a repository name, for example `Local-LaTeX-Studio`.
4. Choose **Public** or **Private**.
5. Create the repository. Do not add a second README if you are uploading the prepared project folder.
6. On the empty repository page, select **Add file → Upload files**.
7. Drag in the root `README.md` and the entire `Latex Studio` folder (including its subfolders and files).
8. Add a commit message, such as `Initial release of Local LaTeX Studio`.
9. Select **Commit changes**.

GitHub's browser uploader may be awkward for large folders or many files. If it does not preserve the folder structure as expected, use Git instead.

### Method B — Upload with Git (recommended)

Open a terminal in the prepared repository root — the folder containing `README.md` and `Latex Studio/` — and run:

```bash
git init
git branch -M main
git add README.md "Latex Studio"
git commit -m "Initial release: Local LaTeX Studio"
git remote add origin https://github.com/<YOUR-USERNAME>/<YOUR-REPOSITORY>.git
git push -u origin main
```

Replace `<YOUR-USERNAME>` and `<YOUR-REPOSITORY>` with your actual GitHub details. If Git prompts for authentication, follow GitHub's current authentication flow (for example, browser-based sign-in or a configured SSH key).

### Before pushing

- [ ] Confirm `README.md` is at the repository root.
- [ ] Confirm all application files are inside `Latex Studio/`.
- [ ] Add real screenshots if you want the README to show the actual running interface.
- [ ] Do not upload private manuscripts, credentials, tokens, or personal data.
- [ ] Do not upload generated workspaces or large temporary build caches unless you intentionally want them in the repository.
- [ ] Check that the starter project files are appropriate to publish and that you have permission to redistribute them.

## 🔐 Limitations and security

- This is a **local workspace**, not a full Overleaf clone.
- It does not currently provide real-time collaboration, Git integration inside the UI, cloud synchronization, or rich-text visual editing.
- The application is configured for local access through port `8501`. Do not expose it directly to the public internet without adding appropriate authentication, authorization, and deployment security controls.
- Project uploads and compilation should be treated with care. Only import project archives and source files you trust.
- The included TeX environment is broad but not exhaustive. A document may still require additional TeX packages or project-specific files.
- The included starter project is fictional and uses synthetic data and placeholder references for demonstration only; replace its contents before using it for real research.

## 🤝 Contributing

Suggestions, bug reports, and improvements are welcome. When reporting a compilation issue, include:

- Operating system and Docker version.
- Selected LaTeX engine.
- The first meaningful error from the compilation log.
- A minimal example project that reproduces the issue (remove private or confidential content first).

## 📜 License

No license file is currently included. Until a license is added, do not assume that the source code or bundled starter-project assets are licensed for unrestricted reuse or redistribution. Add a `LICENSE` file before publishing if you want to grant others explicit reuse permissions.

---

<div align="center">

**Write locally. Compile locally. Stay in control.**

Made for researchers, students, engineers, and anyone who works with LaTeX.

</div>
