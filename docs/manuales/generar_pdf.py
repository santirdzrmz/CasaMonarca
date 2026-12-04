"""Genera los PDF de los manuales en docs/manuales/pdf/.

Uso:  python docs/manuales/generar_pdf.py
Requiere: `pip install markdown` y Google Chrome o Microsoft Edge instalados.
"""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time

import markdown

SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC / "pdf"
TMP = pathlib.Path(tempfile.mkdtemp(prefix="manuales-"))
BROWSERS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    shutil.which("google-chrome"),
    shutil.which("chromium"),
]
BROWSER = next((b for b in BROWSERS if b and pathlib.Path(b).exists()), None)
if not BROWSER:
    sys.exit("No se encontró Chrome ni Edge.")
OUT.mkdir(exist_ok=True)

CSS = """
@page { size: Letter; margin: 18mm 16mm 18mm 16mm; }
body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 10.5pt; line-height: 1.5; color: #1f2933; }
h1 { font-size: 20pt; color: #7a3b0c; border-bottom: 3px solid #e8892b; padding-bottom: 6px; margin-top: 0; }
h2 { font-size: 14pt; color: #7a3b0c; margin-top: 22px; border-bottom: 1px solid #f1c79a; padding-bottom: 3px; page-break-after: avoid; }
h3 { font-size: 11.5pt; color: #333; margin-top: 16px; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 10px 0; font-size: 9.5pt; page-break-inside: avoid; }
th { background: #fbe6cf; text-align: left; }
th, td { border: 1px solid #d9c3a9; padding: 5px 7px; vertical-align: top; }
tr:nth-child(even) td { background: #fdf8f2; }
code { font-family: Consolas, monospace; font-size: 9pt; background: #f3eee8; padding: 1px 4px; border-radius: 3px; }
pre { background: #2b2b2b; color: #f5f5f5; padding: 10px 12px; border-radius: 6px; font-size: 8.8pt; white-space: pre-wrap; page-break-inside: avoid; }
pre code { background: none; color: inherit; padding: 0; }
blockquote { border-left: 4px solid #e8892b; background: #fff4e8; margin: 10px 0; padding: 6px 12px; }
blockquote p { margin: 4px 0; }
a { color: #a14d0f; }
.portada { font-size: 9pt; color: #7b8794; margin-bottom: 14px; }
.salto { page-break-before: always; }
"""


def normalize(text):
    """python-markdown pide sangría de 4 espacios en sublistas y no admite ``` dentro de listas:
    pasa la sangría de 3 a 4 y convierte esos bloques en código indentado."""
    out, code_level, code_start = [], None, 0
    for line in text.splitlines():
        sp = len(line) - len(line.lstrip(" "))
        if code_level is not None:
            if line.strip().startswith("```"):
                code_level = None
                out.append("")
                continue
            out.append(" " * (4 * code_level + 4) + line[min(sp, code_start):])
            continue
        if sp >= 2 and line.strip().startswith("```"):
            code_level, code_start = (sp + 1) // 3, sp
            out.append("")
            continue
        if sp >= 2 and line.strip():
            line = " " * (4 * ((sp + 1) // 3)) + line.lstrip(" ")
        out.append(line)
    return "\n".join(out)


def md(text):
    return markdown.markdown(normalize(text), extensions=["tables", "fenced_code", "sane_lists"])


def fix_links(html, single):
    """Enlaces entre manuales: a otros PDF (sueltos) o a anclas internas (PDF combinado)."""
    if single:
        html = re.sub(r'href="([0-9][^"]*?)\.md"', r'href="\1.pdf"', html)
        html = html.replace('href="README.md"', 'href="00-indice.pdf"')
    else:
        html = re.sub(r'href="([0-9][^"#]*?)\.md"', r'href="#\1"', html)
        html = html.replace('href="README.md"', 'href="#README"')
    return re.sub(r'href="\.\./\.\./([^"]+)"',
                  r'href="https://github.com/santirdzrmz/CasaMonarca/blob/main/\1"', html)


def page(title, body):
    return (f"<!doctype html><html lang='es'><head><meta charset='utf-8'><title>{title}</title>"
            f"<style>{CSS}</style></head><body><div class='portada'>Casa Monarca · Manuales de usuario</div>"
            f"{body}</body></html>")


def to_pdf(html_text, name):
    source = TMP / f"{name}.html"
    source.write_text(html_text, encoding="utf-8")
    pdf = OUT / f"{name}.pdf"
    pdf.unlink(missing_ok=True)
    subprocess.run([BROWSER, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--no-first-run",
                    f"--user-data-dir={TMP / ('profile-' + name)}", f"--print-to-pdf={pdf}", source.as_uri()],
                   check=True, capture_output=True, timeout=120)
    for _ in range(60):  # Edge puede salir antes de terminar de escribir el archivo
        if pdf.exists() and pdf.stat().st_size > 0:
            break
        time.sleep(1)
    print(pdf.name, pdf.stat().st_size, "bytes")


files = sorted(SRC.glob("*.md"), key=lambda f: (f.stem != "README", f.stem))  # índice primero
combined = []
for f in files:
    name = "00-indice" if f.stem == "README" else f.stem
    text = f.read_text(encoding="utf-8")
    to_pdf(page(text.splitlines()[0].lstrip("# "), fix_links(md(text), True)), name)
    cls = " class='salto'" if combined else ""
    combined.append(f"<section id='{f.stem}'{cls}>{fix_links(md(text), False)}</section>")

to_pdf(page("Manuales de usuario de Casa Monarca", "".join(combined)), "Manual-completo-Casa-Monarca")
shutil.rmtree(TMP, ignore_errors=True)
