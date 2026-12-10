from __future__ import annotations
import base64, hashlib, html, io, os, re, shutil, subprocess, tempfile, time, zipfile
from pathlib import Path, PurePosixPath
import streamlit as st
import streamlit.components.v1 as components

APP_DIR = Path(__file__).resolve().parent
WORKSPACE = APP_DIR / "workspace" / "projects"
STARTER = APP_DIR / "starter_project"
WORKSPACE.mkdir(parents=True, exist_ok=True)

st.set_page_config(page_title="Local LaTeX Studio", page_icon="📄", layout="wide", initial_sidebar_state="expanded")

# --------------------------------------------------------------------------- #
# Styling
# --------------------------------------------------------------------------- #
_css_path = APP_DIR / "styles.css"
if _css_path.exists():
    st.markdown(f"<style>{_css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

LATEX_LOGO = '<span class="latex">L<sup>A</sup>T<sub>E</sub>X</span>'
ICON_FILE = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4"/></svg>'
ICON_DIR = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 6h7l2 2h9v11H3z"/></svg>'
ICON_IMG = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="4" y="4" width="16" height="16"/><path d="m4 16 5-5 4 4 3-3 4 4"/></svg>'
ENGINES = ["pdfLaTeX", "XeLaTeX", "LuaLaTeX"]
VIEWER_TEMPLATE = (APP_DIR / "pdf_viewer.html").read_text(encoding="utf-8")


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def flash(msg: str):
    # Messages shown after st.rerun() (a plain st.success would be lost).
    st.session_state["_flash"] = msg


# --------------------------------------------------------------------------- #
# File-system helpers (unchanged behaviour)
# --------------------------------------------------------------------------- #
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
    out = []
    for p in sorted(root.rglob('*')):
        if p.is_file() and not any(x in {'.latex_cache', '__pycache__'} for x in p.parts):
            out.append(p.relative_to(root))
    return out


def safe_extract_zip(data: bytes, dest: Path):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        for info in z.infolist():
            rel = safe_relpath(info.filename)
            if info.is_dir():
                (dest / rel).mkdir(parents=True, exist_ok=True)
                continue
            # Do not extract symlinks.
            mode = (info.external_attr >> 16) & 0o170000
            if mode == 0o120000:
                continue
            target = dest / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(z.read(info))


def compile_latex(root: Path, main_file: Path, engine: str, timeout: int):
    build = root / ".latex_cache"
    build.mkdir(exist_ok=True)
    latexmk = shutil.which("latexmk")
    if not latexmk:
        return None, "latexmk was not found. Start the app using Docker (recommended) or install a LaTeX distribution with latexmk.", ""
    engine_flag = {"pdfLaTeX": "-pdf", "XeLaTeX": "-xelatex", "LuaLaTeX": "-lualatex"}[engine]
    cmd = [latexmk, engine_flag, "-interaction=nonstopmode", "-halt-on-error", "-file-line-error", "-synctex=1", f"-outdir={build}", main_file.name]
    try:
        proc = subprocess.run(cmd, cwd=main_file.parent, capture_output=True, text=True, timeout=timeout)
        log = (proc.stdout or "") + "\n" + (proc.stderr or "")
        pdf = build / (main_file.stem + ".pdf")
        if proc.returncode == 0 and pdf.exists():
            return pdf, "Compilation completed successfully.", log
        return None, f"Compilation failed (exit code {proc.returncode}). See the log below.", log
    except subprocess.TimeoutExpired as e:
        log = (e.stdout.decode(errors='replace') if isinstance(e.stdout, bytes) else (e.stdout or ""))
        log += "\n\nLOCAL COMPILE TIMEOUT: Increase the timeout in the toolbar or inspect the last log lines."
        return None, f"Compilation exceeded the {timeout}-second local timeout.", log


def first_error(log: str) -> str | None:
    # With -file-line-error, LaTeX reports errors as "./file.tex:42: message".
    m = re.search(r"^(\S+?\.(?:tex|sty|cls|bib)):(\d+):\s*(.+)$", log or "", re.M)
    return f"{m.group(1)}:{m.group(2)} — {m.group(3).strip()}" if m else None


def pdf_pages(data: bytes) -> int:
    return len(re.findall(rb"/Type\s*/Page(?![s\w])", data))


def file_tree_html(files, main_rel: str | None) -> str:
    if not files:
        return '<div class="lls-tree"><div class="empty">This project is empty. Add a .tex file or import a project ZIP.</div></div>'
    rows, seen_dirs = [], set()
    for rel in files:
        parts = rel.parts
        for depth in range(len(parts) - 1):
            d = "/".join(parts[:depth + 1])
            if d not in seen_dirs:
                seen_dirs.add(d)
                rows.append(f'<div class="r dir" style="padding-left:{14 + depth * 16}px">{ICON_DIR}{esc(parts[depth])}/</div>')
        suffix = rel.suffix.lower()
        icon = ICON_IMG if suffix in {'.png', '.jpg', '.jpeg', '.pdf', '.eps', '.svg'} else ICON_FILE
        is_main = rel.as_posix() == main_rel
        tag = '<span class="m">main</span>' if is_main else ''
        rows.append(f'<div class="r{" main" if is_main else ""}" style="padding-left:{14 + (len(parts) - 1) * 16}px">{icon}{esc(parts[-1])}{tag}</div>')
    return '<div class="lls-tree">' + "".join(rows) + '</div>'


# --------------------------------------------------------------------------- #
# State
# --------------------------------------------------------------------------- #
ensure_starter()
projects = sorted([p for p in WORKSPACE.iterdir() if p.is_dir()])
project_names = [p.name for p in projects]

if "_pending_project" in st.session_state:
    st.session_state["project"] = st.session_state.pop("_pending_project")
if st.session_state.get("project") not in project_names:
    st.session_state["project"] = "Sample_Research_Project" if "Sample_Research_Project" in project_names else project_names[0]
st.session_state.setdefault("engine", "pdfLaTeX")
st.session_state.setdefault("timeout", 300)
st.session_state.setdefault("view", "Split")
st.session_state.setdefault("split", 50)
st.session_state.setdefault("pane_h", 860)
VIEWS = ["Editor", "Split", "Preview"]
ENGINE_NOTES = {
    "pdfLaTeX": "Traditional default for journal templates, IEEE classes and most theses.",
    "XeLaTeX": "Native Unicode and system/OpenType fonts, e.g. multilingual documents.",
    "LuaLaTeX": "Lua scripting and modern font handling inside the build.",
}


# Toolbar settings live in plain session-state keys ("timeout", "view", ...) and each popover
# widget gets its own "_w_" key plus an explicit value taken from that setting.
# Streamlit only mounts popover contents when the popover is opened. A widget whose value comes
# solely from st.session_state[key] is sent without that value on later reruns, so it mounted
# with its built-in default (a slider's minimum) and silently overwrote the setting.
def _sync(store: str):
    value = st.session_state.get("_w_" + store)
    if value is not None:  # a deselected segmented control keeps the previous view
        st.session_state[store] = value


def kept_slider(label, lo, hi, store, **kw):
    return st.slider(label, lo, hi, value=st.session_state[store], key="_w_" + store,
                     on_change=_sync, args=(store,), **kw)


def segmented(label, options, store, **kw):
    current = st.session_state[store]
    if hasattr(st, "segmented_control"):
        st.segmented_control(label, options, default=current, key="_w_" + store, selection_mode="single",
                             on_change=_sync, args=(store,), **kw)
    else:
        st.radio(label, options, index=options.index(current), key="_w_" + store, horizontal=True,
                 on_change=_sync, args=(store,), **kw)
    return st.session_state[store]

if msg := st.session_state.pop("_flash", None):
    st.toast(msg)

# --------------------------------------------------------------------------- #
# Sidebar — workspace, files, import/export
# --------------------------------------------------------------------------- #
with st.sidebar:
    st.markdown(
        f'<div class="lls-brand"><span class="s">Local</span>{LATEX_LOGO}<span class="tag">Studio</span></div>'
        '<span class="lls-chip"><span class="lls-dot"></span>Running locally</span>',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="lls-eyebrow"><b>§</b> Workspace</div>', unsafe_allow_html=True)
    selected = st.selectbox("Project", project_names, key="project", label_visibility="collapsed")
    project = WORKSPACE / selected

    with st.popover("New project", icon=":material/add:", use_container_width=True):
        new_name = st.text_input("Project name", placeholder="My LaTeX Paper")
        if st.button("Create project", type="primary", use_container_width=True):
            clean = re.sub(r'[^A-Za-z0-9 _-]', '', new_name).strip().replace(' ', '_')
            if clean:
                (WORKSPACE / clean).mkdir(parents=True, exist_ok=True)
                st.session_state["_pending_project"] = clean
                flash(f"Created {clean}.")
                st.rerun()
            else:
                st.warning("Use letters, numbers, spaces, hyphens or underscores.")

    st.markdown('<div class="lls-eyebrow"><b>§</b> Compiler</div>', unsafe_allow_html=True)
    engine = st.radio("Engine", ENGINES, key="engine", label_visibility="collapsed",
                      captions=[ENGINE_NOTES[e] for e in ENGINES])

    tree_slot = st.container()  # filled once the main document is known

    st.markdown('<div class="lls-eyebrow"><b>§</b> Add to project</div>', unsafe_allow_html=True)
    with st.expander("Upload files", icon=":material/upload_file:"):
        uploads = st.file_uploader("Choose one or more files", accept_multiple_files=True, key=f"upload_{selected}")
        folder = st.text_input("Destination folder (optional)", placeholder="figures")
        if st.button("Add uploaded files", disabled=not uploads, use_container_width=True):
            try:
                dest = safe_relpath(folder) if folder.strip() else Path()
                for item in uploads:
                    target = project / dest / safe_relpath(item.name)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(item.getbuffer())
                flash(f"Added {len(uploads)} file(s).")
                st.rerun()
            except Exception as ex:
                st.error(f"Upload error: {ex}")
    with st.expander("Import project ZIP", icon=":material/folder_zip:"):
        zip_upload = st.file_uploader("Project ZIP", type=["zip"], key=f"zip_{selected}")
        st.caption("Folder structure is preserved. Unsafe paths and symlinks are rejected.")
        if st.button("Import ZIP into this project", disabled=zip_upload is None, use_container_width=True):
            try:
                safe_extract_zip(zip_upload.getvalue(), project)
                flash("Project ZIP imported.")
                st.rerun()
            except Exception as ex:
                st.error(f"ZIP import failed: {ex}")

    st.markdown('<div class="lls-eyebrow"><b>§</b> Export</div>', unsafe_allow_html=True)
    if st.button("Prepare project ZIP", icon=":material/inventory_2:", use_container_width=True):
        mem = io.BytesIO()
        with zipfile.ZipFile(mem, 'w', zipfile.ZIP_DEFLATED) as z:
            for f in project.rglob('*'):
                if f.is_file() and '.latex_cache' not in f.parts:
                    z.write(f, f.relative_to(project).as_posix())
        st.download_button("Download project ZIP", data=mem.getvalue(), file_name=f"{selected}.zip",
                           mime="application/zip", type="primary", icon=":material/download:", use_container_width=True)
    st.caption("The ZIP excludes the temporary .latex_cache build folder.")

# --------------------------------------------------------------------------- #
# Main — header, toolbar, editor + preview, log
# --------------------------------------------------------------------------- #
files = list_files(project)
tex_files = [p for p in files if p.suffix.lower() == '.tex']
display_name = selected.replace("_", " ")

st.markdown(
    f'<div class="lls-head"><h1>{esc(display_name)}</h1>'
    f'<div class="meta"><span><b>{len(files)}</b> files</span><span><b>{len(tex_files)}</b> .tex</span>'
    f'<span>workspace/projects/{esc(selected)}</span></div></div>',
    unsafe_allow_html=True,
)

if not tex_files:
    with tree_slot:
        st.markdown('<div class="lls-eyebrow"><b>§</b> File tree</div>', unsafe_allow_html=True)
        st.markdown(file_tree_html(files, None), unsafe_allow_html=True)
    st.markdown(
        '<div class="lls-empty" style="border-radius:12px;height:520px"><div class="col">'
        '<div class="sheet"><i class="t"></i><i></i><i></i><i style="width:80%"></i><i class="s"></i><i></i><i></i></div>'
        '<div class="msg"><b>Start with a .tex file</b><span>Upload one, or import a complete project ZIP, from the sidebar.</span></div>'
        '</div></div>',
        unsafe_allow_html=True,
    )
else:
    choices = [p.as_posix() for p in tex_files]
    default_idx = next((i for i, x in enumerate(choices) if Path(x).name in {'main.tex', 'access_precompiled_diagrams.tex', 'paper.tex'}), 0)

    # Toolbar ---------------------------------------------------------------
    t_doc, t_lay, t_time, t_go = st.columns([3, 1.3, 1.1, 1.3], vertical_alignment="bottom")
    with t_doc:
        main_choice = st.selectbox("Main document", choices, index=default_idx, key=f"main_{selected}")
    with t_lay:
        with st.popover("Layout", icon=":material/view_column:", use_container_width=True):
            segmented("View", VIEWS, "view")
            kept_slider("Editor width (%)", 20, 80, "split", step=5,
                        disabled=st.session_state["view"] != "Split",
                        help="Share of the width given to the editor in Split view.")
            kept_slider("Pane height (px)", 480, 1600, "pane_h", step=40)
            st.caption("Collapse the sidebar (« at its top) for even more room.")
    with t_time:
        with st.popover(f"{st.session_state['timeout']} s", icon=":material/timer:", use_container_width=True):
            kept_slider("Compile timeout (seconds)", 60, 900, "timeout", step=30)
            st.caption("Local limit, independent of any hosted editor's plan. Longer timeouts help heavy TikZ/PGFPlots builds but won't fix missing files or errors.")
    with t_go:
        compile_clicked = st.button("Compile PDF", type="primary", icon=":material/play_arrow:", use_container_width=True)
    timeout = st.session_state["timeout"]
    view = st.session_state["view"] or "Split"
    split = st.session_state["split"]
    pane_h = st.session_state["pane_h"]

    main_path = project / safe_relpath(main_choice)
    editor_key = f"editor_{selected}_{main_choice}"
    draft_key = f"draft_{selected}_{main_choice}"  # survives the editor being hidden

    with tree_slot:
        st.markdown('<div class="lls-eyebrow"><b>§</b> File tree</div>', unsafe_allow_html=True)
        st.markdown(file_tree_html(files, main_choice), unsafe_allow_html=True)

    # Read source -----------------------------------------------------------
    source, decode_error = None, False
    try:
        source = main_path.read_text(encoding='utf-8')
    except UnicodeDecodeError:
        decode_error = True
    draft = st.session_state.get(draft_key)

    # Compile (saves unsaved edits first) -----------------------------------
    if compile_clicked:
        if source is not None and draft is not None and draft != source:
            main_path.write_text(draft, encoding='utf-8')
            source = draft
        with st.spinner(f"Compiling locally with {engine}…"):
            t0 = time.perf_counter()
            pdf_path, message, log = compile_latex(project, main_path, engine, timeout)
            secs = time.perf_counter() - t0
        st.session_state[f"log_{selected}"] = log
        st.session_state[f"status_{selected}"] = {"ok": bool(pdf_path), "msg": message, "secs": secs,
                                                   "engine": engine, "file": main_choice, "err": first_error(log)}
        if pdf_path:
            st.session_state[f"pdf_{selected}"] = str(pdf_path)

    # Status line -----------------------------------------------------------
    status = st.session_state.get(f"status_{selected}")
    if status:
        if status["ok"]:
            st.markdown(
                f'<div class="lls-status ok"><span class="ic">✓</span><span>{esc(status["msg"])}</span>'
                f'<span class="sep">/</span><span>{esc(status["engine"])}</span><span class="sep">/</span>'
                f'<span>{status["secs"]:.1f} s</span><span class="sep">/</span><span>{esc(status["file"])}</span></div>',
                unsafe_allow_html=True)
        else:
            err = f'<span class="sep">/</span><span>{esc(status["err"])}</span>' if status.get("err") else ''
            st.markdown(f'<div class="lls-status fail"><span class="ic">✕</span><span>{esc(status["msg"])}</span>{err}</div>',
                        unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="lls-status idle"><span class="ic">○</span><span>Not compiled yet in this session. '
                    f'Engine: {esc(engine)} (change it in the sidebar).</span></div>', unsafe_allow_html=True)

    # Editor + preview ------------------------------------------------------
    def _keep_draft():
        st.session_state[draft_key] = st.session_state[editor_key]

    def render_editor():
        if decode_error:
            st.markdown(f'<div class="lls-panel dark"><span class="t">Source</span><span class="f">{esc(main_choice)}</span></div>', unsafe_allow_html=True)
            st.error("This file is not UTF-8 text and cannot be opened in the editor.")
            return
        current = draft if draft is not None else source
        badge = ('<span class="st dirty"><i></i>Unsaved changes</span>' if current != source
                 else '<span class="st saved"><i></i>Saved</span>')
        st.markdown(f'<div class="lls-panel dark"><span><span class="t">Source</span>&nbsp;&nbsp;'
                    f'<span class="f">{esc(main_choice)}</span></span>{badge}</div>', unsafe_allow_html=True)
        edited = st.text_area("LaTeX source", value=current, height=pane_h, key=editor_key,
                              label_visibility="collapsed", on_change=_keep_draft)
        s1, s2 = st.columns([1, 1.6], vertical_alignment="center")
        with s1:
            if st.button("Save .tex changes", icon=":material/save:", use_container_width=True):
                main_path.write_text(edited, encoding='utf-8')
                st.session_state[draft_key] = edited
                flash("Saved.")
                st.rerun()
        with s2:
            st.caption("Press Ctrl+Enter to apply an edit. Compile PDF also saves it.")

    def render_preview():
        pdf_saved = st.session_state.get(f"pdf_{selected}")
        if pdf_saved and Path(pdf_saved).exists():
            p = Path(pdf_saved)
            data = p.read_bytes()
            pages = pdf_pages(data)
            page_txt = f"{pages} page{'s' if pages != 1 else ''}" if pages else ""
            host = "h-" + hashlib.md5(selected.encode()).hexdigest()[:10]
            viewer = (VIEWER_TEMPLATE
                      .replace("__NAME__", esc(p.name))
                      .replace("__FILE__", esc(f"{main_path.stem}.pdf"))
                      .replace("__PAGES_TXT__", esc(page_txt))
                      .replace("__PAGES__", str(pages))
                      .replace("__HOST__", host)
                      .replace("__B64__", base64.b64encode(data).decode('ascii')))
            # Custom action bar (component), then the host the bar mounts the PDF into.
            # Together they match the editor column: 44 px head + text area + border.
            components.html(viewer, height=44)
            st.markdown(f'<div class="lls-pdfhost {host}" style="height:{pane_h + 2}px"></div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="lls-panel"><span class="t">Preview</span><span class="t">No PDF yet</span></div>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="lls-empty" style="height:{pane_h + 2}px"><div class="col">'
                '<div class="sheet"><i class="t"></i><i style="width:46%;margin:0 auto 12px"></i><i></i><i></i>'
                '<i style="width:84%"></i><i class="s"></i><i></i><i></i><i style="width:62%"></i></div>'
                '<div class="msg"><b>Your typeset PDF appears here</b><span>Select Compile PDF to build it locally.</span></div>'
                '</div></div>',
                unsafe_allow_html=True)

    if view == "Split":
        left, right = st.columns([split, 100 - split], gap="small")
        with left:
            render_editor()
        with right:
            render_preview()
    elif view == "Editor":
        render_editor()
    else:
        render_preview()

    # Log -------------------------------------------------------------------
    log_text = st.session_state.get(f"log_{selected}")
    if log_text:
        failed = bool(status and not status["ok"])
        with st.expander("Compilation log", icon=":material/terminal:", expanded=failed):
            st.code(log_text[-30000:], language="text")

st.markdown(
    '<div class="lls-foot"><span>Files stay on this computer in workspace/projects.</span>'
    '<span>Intended for local use. Don\'t expose it to the public internet.</span></div>',
    unsafe_allow_html=True,
)
