from __future__ import annotations
import io, os, re, shutil, subprocess, tempfile, zipfile
from pathlib import Path, PurePosixPath
import streamlit as st

APP_DIR = Path(__file__).resolve().parent
WORKSPACE = APP_DIR / "workspace" / "projects"
STARTER = APP_DIR / "starter_project"
WORKSPACE.mkdir(parents=True, exist_ok=True)

st.set_page_config(page_title="Local LaTeX Studio", page_icon="📄", layout="wide")
st.title("📄 Local LaTeX Studio")
st.caption("A private, browser-based LaTeX workspace running on your own computer.")


def safe_relpath(name: str) -> Path:
    # Normalize browser-uploaded paths and reject traversal / absolute paths.
    name = name.replace('\\', '/')
    p = PurePosixPath(name)
    if p.is_absolute() or any(part in ('..', '') for part in p.parts):
        raise ValueError("Unsafe file path")
    return Path(*p.parts)


def ensure_starter():
    target = WORKSPACE / "Sample_Research_Project"
    if not target.exists():
        shutil.copytree(STARTER, target)
    return target


def list_files(root: Path):
    out=[]
    for p in sorted(root.rglob('*')):
        if p.is_file() and not any(x in {'.latex_cache', '__pycache__'} for x in p.parts):
            out.append(p.relative_to(root))
    return out


def safe_extract_zip(data: bytes, dest: Path):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        for info in z.infolist():
            rel=safe_relpath(info.filename)
            if info.is_dir():
                (dest / rel).mkdir(parents=True, exist_ok=True)
                continue
            # Do not extract symlinks.
            mode=(info.external_attr >> 16) & 0o170000
            if mode == 0o120000:
                continue
            target=dest / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(z.read(info))


def compile_latex(root: Path, main_file: Path, engine: str, timeout: int):
    build = root / ".latex_cache"
    build.mkdir(exist_ok=True)
    latexmk = shutil.which("latexmk")
    if not latexmk:
        return None, "latexmk was not found. Start the app using Docker (recommended) or install a LaTeX distribution with latexmk.", ""
    engine_flag = {"pdfLaTeX": "-pdf", "XeLaTeX": "-xelatex", "LuaLaTeX": "-lualatex"}[engine]
    cmd=[latexmk, engine_flag, "-interaction=nonstopmode", "-halt-on-error", "-file-line-error", "-synctex=1", f"-outdir={build}", main_file.name]
    try:
        proc=subprocess.run(cmd, cwd=main_file.parent, capture_output=True, text=True, timeout=timeout)
        log=(proc.stdout or "") + "\n" + (proc.stderr or "")
        pdf=build / (main_file.stem + ".pdf")
        if proc.returncode == 0 and pdf.exists():
            return pdf, "Compilation completed successfully.", log
        return None, f"Compilation failed (exit code {proc.returncode}). See the log below.", log
    except subprocess.TimeoutExpired as e:
        log=(e.stdout.decode(errors='replace') if isinstance(e.stdout, bytes) else (e.stdout or ""))
        log += "\n\nLOCAL COMPILE TIMEOUT: Increase the timeout in the sidebar or inspect the last log lines."
        return None, f"Compilation exceeded the {timeout}-second local timeout.", log


# Seed a ready-to-open fictional sample project.
ensure_starter()
projects=sorted([p for p in WORKSPACE.iterdir() if p.is_dir()])
project_names=[p.name for p in projects]

with st.sidebar:
    st.header("Workspace")
    selected=st.selectbox("Project", project_names, index=project_names.index("Sample_Research_Project") if "Sample_Research_Project" in project_names else 0)
    project=WORKSPACE / selected
    st.divider()
    st.subheader("New project")
    new_name=st.text_input("Project name", placeholder="My LaTeX Paper")
    if st.button("Create project", use_container_width=True):
        clean=re.sub(r'[^A-Za-z0-9 _-]', '', new_name).strip().replace(' ', '_')
        if clean:
            (WORKSPACE / clean).mkdir(parents=True, exist_ok=True)
            st.success(f"Created {clean}. Select it from the project list.")
            st.rerun()
    st.divider()
    st.subheader("Compiler settings")
    engine=st.selectbox("Engine", ["pdfLaTeX", "XeLaTeX", "LuaLaTeX"])
    timeout=st.slider("Compile timeout (seconds)", 60, 900, 300, 30)
    st.caption("This timeout is local and independent of Overleaf's free-plan limit.")

st.subheader(f"Project: {selected}")
left, right = st.columns([0.9, 1.5], gap="large")
with left:
    st.markdown("#### File tree")
    files=list_files(project)
    if files:
        for rel in files:
            suffix='📄' if rel.suffix.lower() in {'.tex','.bib','.sty','.cls','.txt','.md'} else ('🖼️' if rel.suffix.lower() in {'.png','.jpg','.jpeg','.pdf','.eps'} else '📦')
            st.text(f"{suffix}  {rel.as_posix()}")
    else:
        st.info("This project is empty. Upload a .tex file or project ZIP.")
    st.divider()
    st.markdown("#### Upload files")
    uploads=st.file_uploader("Choose one or more files", accept_multiple_files=True, key=f"upload_{selected}")
    folder=st.text_input("Upload destination folder (optional)", placeholder="figures")
    if st.button("Add uploaded files", disabled=not uploads, use_container_width=True):
        try:
            dest=safe_relpath(folder) if folder.strip() else Path()
            for item in uploads:
                target=project / dest / safe_relpath(item.name)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(item.getbuffer())
            st.success(f"Added {len(uploads)} file(s).")
            st.rerun()
        except Exception as ex:
            st.error(f"Upload error: {ex}")
    zip_upload=st.file_uploader("Or import a complete project ZIP", type=["zip"], key=f"zip_{selected}")
    if st.button("Import ZIP into this project", disabled=zip_upload is None, use_container_width=True):
        try:
            safe_extract_zip(zip_upload.getvalue(), project)
            st.success("Project ZIP imported.")
            st.rerun()
        except Exception as ex:
            st.error(f"ZIP import failed: {ex}")
    st.divider()
    st.markdown("#### Export project")
    if st.button("Prepare project ZIP", use_container_width=True):
        mem=io.BytesIO()
        with zipfile.ZipFile(mem, 'w', zipfile.ZIP_DEFLATED) as z:
            for f in project.rglob('*'):
                if f.is_file() and '.latex_cache' not in f.parts:
                    z.write(f, f.relative_to(project).as_posix())
        st.download_button("Download project ZIP", data=mem.getvalue(), file_name=f"{selected}.zip", mime="application/zip", use_container_width=True)

with right:
    st.markdown("#### Main document")
    tex_files=[p for p in list_files(project) if p.suffix.lower()=='.tex']
    if not tex_files:
        st.warning("Upload a .tex file or import a project ZIP to begin.")
    else:
        choices=[p.as_posix() for p in tex_files]
        default_idx=next((i for i,x in enumerate(choices) if Path(x).name in {'main.tex','access_precompiled_diagrams.tex','paper.tex'}),0)
        main_choice=st.selectbox("Select the root .tex file", choices, index=default_idx)
        main_path=project / safe_relpath(main_choice)
        with st.expander("Quick editor (edit and save the selected .tex file)", expanded=False):
            try:
                source=main_path.read_text(encoding='utf-8')
                edited=st.text_area("LaTeX source", value=source, height=420, key=f"editor_{selected}_{main_choice}")
                if st.button("Save .tex changes", use_container_width=True):
                    main_path.write_text(edited, encoding='utf-8')
                    st.success("Saved.")
            except UnicodeDecodeError:
                st.error("This file is not UTF-8 text and cannot be opened in the quick editor.")
        compile_clicked=st.button("⚙️ Compile PDF", type="primary", use_container_width=True)
        if compile_clicked:
            with st.spinner("Compiling LaTeX locally…"):
                pdf_path, message, log=compile_latex(project, main_path, engine, timeout)
            if pdf_path:
                st.session_state[f"pdf_{selected}"]=str(pdf_path)
                st.session_state[f"log_{selected}"]=log
                st.success(message)
            else:
                st.error(message)
                st.session_state[f"log_{selected}"]=log
        pdf_saved=st.session_state.get(f"pdf_{selected}")
        if pdf_saved and Path(pdf_saved).exists():
            p=Path(pdf_saved)
            st.download_button("⬇️ Download compiled PDF", data=p.read_bytes(), file_name=f"{main_path.stem}.pdf", mime="application/pdf", use_container_width=True)
            with st.expander("PDF preview", expanded=True):
                import base64
                encoded=base64.b64encode(p.read_bytes()).decode('ascii')
                st.markdown(f'<iframe src="data:application/pdf;base64,{encoded}" width="100%" height="720" style="border:1px solid #ddd;border-radius:8px"></iframe>', unsafe_allow_html=True)
        log_text=st.session_state.get(f"log_{selected}")
        if log_text:
            with st.expander("Compilation log", expanded=not bool(pdf_saved)):
                st.code(log_text[-30000:], language="text")

st.divider()
st.caption("Files remain on this computer in LocalLaTeXStudio/workspace/projects. This app is intended for local use; do not expose it to the public internet.")
