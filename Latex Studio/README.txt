LOCAL LATEX STUDIO — START HERE

This package contains a browser-based local LaTeX workspace and a fictional
sample research-paper project. The sample author, institution, topic,
reference, and numerical results are invented for demonstration only.

INSTALLATION (Docker Desktop)
1. Install Docker Desktop: https://www.docker.com/products/docker-desktop/
2. Extract this ZIP.
3. Open a terminal in the Latex Studio folder.
4. Run: docker compose up --build
5. Wait for the first Docker build to finish, then open http://localhost:8501
6. Keep the terminal/container running while using the app. Stop with Ctrl+C
   or run: docker compose down

SAMPLE PROJECT
- A project named Sample_Research_Project is seeded automatically.
- It demonstrates a title, abstract, sections, equation, table, and bibliography.
- All data and bibliography details are fictional placeholders, not real findings.
- Replace the sample content before using the project for actual research.

USING THE APP
- Upload individual files or import a complete project ZIP.
- Organize uploads into folders using the destination folder field.
- Select the root .tex file, edit it, and compile with pdfLaTeX, XeLaTeX,
  or LuaLaTeX.
- The app displays logs, previews the PDF, downloads the PDF, and exports ZIPs.
- Compilation timeout can be increased to 15 minutes.

IMPORTANT
This is a local workspace, not a full Overleaf clone. It does not provide
real-time collaboration, Git integration, rich-text visual editing, or cloud
sync. Files remain under the local workspace on your computer. Do not expose
the local server to the public internet.

The first Docker build downloads several GB of TeX Live packages and may take
several minutes. Docker Desktop must remain running while you use the app.
