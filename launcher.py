"""Windows console edition of Offline Docs to Markdown."""
import ctypes
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
EXTS = set('.pdf .docx .pptx .xlsx .xls .csv .html .htm .txt .epub .ipynb'.split())
HELP = '''  PDF           .pdf             Text-based PDFs only (no OCR)
  Office        .docx .pptx      Word documents and presentations
  Data          .xlsx .xls .csv  Excel workbooks and CSV tables
  Web / Books   .html .htm .epub Local pages and e-books
  Other         .txt .ipynb      Plain text and Jupyter notebooks

Folders include subfolders. Output: UTF-8 .md beside each source.
Existing files are never overwritten. Use trusted local files only.'''


def setup():
    print('>_ Offline Docs to Markdown  /  CMD', flush=True)
    if not (3, 10) <= sys.version_info[:2] <= (3, 14):
        raise RuntimeError('Install Python 3.10 through 3.14 and try again.')
    if sys.prefix != sys.base_prefix or hasattr(sys, 'real_prefix'):
        raise RuntimeError('Deactivate the virtual environment and run START.bat with system Python.')
    print('[SETUP] Python:', sys.executable, flush=True)


def dependencies():
    print('[SETUP] Checking required libraries...', flush=True)
    try:
        import markitdown, mammoth, pdfminer.high_level, pdfplumber, pptx, xlrd, openpyxl, pandas
        import rich.live, rich.progress_bar, rich.spinner
        from importlib.metadata import version
        if version('markitdown') == '0.1.10' and 13 <= int(version('rich').split('.')[0]) < 15:
            return
    except ImportError:
        pass
    if os.environ.get('OFFLINEDOCS_RECHECK'):
        raise RuntimeError('Library check failed. Run python -s -m pip check with the Python shown above.')
    print('[SETUP] Installing into the selected Python installation. Internet access may be needed.', flush=True)
    try:
        subprocess.check_call([sys.executable, '-s', '-m', 'pip', '--isolated', 'install',
                               '--no-user', '--disable-pip-version-check', '-r', str(ROOT / 'requirements.txt')])
    except subprocess.CalledProcessError as exc:
        raise RuntimeError('Global installation failed. Check pip, network and write permissions. See README.md.') from exc
    # Reload dependencies in a fresh process after installation.
    os.environ['OFFLINEDOCS_RECHECK'] = '1'
    sys.exit(subprocess.call([sys.executable, '-s', str(Path(__file__).resolve()), *sys.argv[1:]]))


def offline(event, args):
    if event in {'socket.connect', 'socket.sendto', 'socket.getaddrinfo', 'subprocess.Popen', 'os.system'}:
        raise PermissionError('Offline mode')


def paths(line):
    line = line.strip()
    if line.count('"') % 2:
        raise ValueError('Missing closing double quote.')
    if '"' not in line and not line.startswith('\\\\') and Path(line).exists():
        return [line]
    return [a or b for a, b in re.findall(r'"([^"]+)"|([^\s"]+)', line)]


def local(p):
    if os.name == 'nt' and (p.drive.startswith('\\') or
            ctypes.windll.kernel32.GetDriveTypeW(str(p.anchor)) not in (2, 3, 5, 6)):
        raise ValueError('Only local drives are accepted.')


def collect(names):
    found = {}
    def report(error):
        print('[SKIP]', error)
    for name in names:
        try:
            p = Path(name).expanduser().absolute()
            local(p)
            p = p.resolve(strict=True)
            local(p)
            if p.is_dir():
                for base, dirs, files in os.walk(p, onerror=report):
                    dirs[:] = sorted(d for d in dirs if d not in {'.venv', '.git'} and
                                     not getattr((Path(base)/d).lstat(), 'st_file_attributes', 0) & 1024)
                    for item in sorted(files):
                        f = Path(base) / item
                        if f.suffix.lower() in EXTS and not item.startswith('~$') and not f.is_symlink() and f.is_file():
                            found[f] = None
            elif p.is_file() and p.suffix.lower() in EXTS:
                found[p] = None
            else:
                print('[SKIP] Unsupported input:', p)
        except (ValueError, OSError) as exc:
            report(exc)
    return list(found)


def save(path, text):
    if not text.strip():
        raise ValueError('No readable text found. Scanned documents require OCR.')
    for n in range(10000):
        target = path.with_name(path.stem + (f' ({n})' if n else '') + '.md')
        try:
            stream = target.open('x', encoding='utf-8')
        except FileExistsError:
            continue
        try:
            with stream:
                stream.write(text)
        except BaseException:
            target.unlink(missing_ok=True)
            raise
        return target
    raise FileExistsError('No free output name.')


def batch(files, engine, ui):
    count = len(files)
    failed = 0
    for i, path in enumerate(files):
        try:
            with ui.live(path, i, count) as live:
                with path.open('rb') as stream:
                    if not stream.read(1):
                        raise ValueError('Empty file.')
                live.update(ui.view(path, i, count, 1), refresh=True)
                if path.suffix.lower() == '.pptx':
                    from runtime.clean_pptx import clean_pptx
                    text = clean_pptx(path)
                else:
                    text = engine.convert_local(str(path)).text_content
                live.update(ui.view(path, i, count, 2), refresh=True)
                output = save(path, text)
        except Exception as exc:
            failed += 1
            ui.result(path, i, count, error=exc)
        else:
            ui.result(path, i, count, output=output)
    ui.finish(count, failed)
    return int(bool(failed))


def main():
    if not sys.flags.no_user_site:
        return subprocess.call([sys.executable, '-s', str(Path(__file__).resolve()), *sys.argv[1:]])
    setup()
    dependencies()
    from runtime.dashboard import Dashboard
    ui = Dashboard()
    os.environ['EXIFTOOL_PATH'] = ''
    sys.addaudithook(offline)
    from markitdown import MarkItDown
    engine = MarkItDown(enable_plugins=False, exiftool_path='')
    ui.welcome(HELP)
    direct = bool(sys.argv[1:])
    while True:
        if direct:
            names = sys.argv[1:]
        else:
            line = ui.prompt()
            if line.lower() in ('q', 'quit', 'exit'):
                return 0
            if not line:
                continue
            try:
                names = paths(line)
            except ValueError as exc:
                print('[ERROR]', exc)
                continue
        files = collect(names)
        if files:
            result = batch(files, engine, ui)
        else:
            print('[INFO] No supported files found.')
            result = 1
        if direct:
            return result


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (KeyboardInterrupt, EOFError):
        print('\nStopped.')
        sys.exit(130)
    except Exception as exc:
        print('[ERROR]', exc)
        sys.exit(1)
