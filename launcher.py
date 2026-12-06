import ctypes as C
from ctypes import wintypes as W
import os
import sys
from pathlib import Path

TITLE = 'تبدیل فایل به Markdown'
EXTS = 'pdf docx pptx xlsx xls csv html htm txt epub ipynb'.split()
class OpenFile(C.Structure):
    _fields_ = [('lStructSize', W.DWORD), ('hwndOwner', W.HWND), ('hInstance', W.HINSTANCE), ('lpstrFilter', W.LPCWSTR), ('lpstrCustomFilter', W.LPWSTR), ('nMaxCustFilter', W.DWORD), ('nFilterIndex', W.DWORD), ('lpstrFile', W.LPWSTR), ('nMaxFile', W.DWORD), ('lpstrFileTitle', W.LPWSTR), ('nMaxFileTitle', W.DWORD), ('lpstrInitialDir', W.LPCWSTR), ('lpstrTitle', W.LPCWSTR), ('Flags', W.DWORD), ('nFileOffset', W.WORD), ('nFileExtension', W.WORD), ('lpstrDefExt', W.LPCWSTR), ('lCustData', C.c_ssize_t), ('lpfnHook', C.c_void_p), ('lpTemplateName', W.LPCWSTR), ('pvReserved', C.c_void_p), ('dwReserved', W.DWORD), ('FlagsEx', W.DWORD)]

def choose():
    buf = C.create_unicode_buffer(32768)
    d = OpenFile(lStructSize=C.sizeof(OpenFile), lpstrFile=C.cast(buf,W.LPWSTR), nMaxFile=len(buf), lpstrTitle='فایل محلی را انتخاب کنید', lpstrFilter='Documents\0'+';'.join('*.'+x for x in EXTS)+'\0\0', Flags=0x190c)
    if C.windll.comdlg32.GetOpenFileNameW(C.byref(d)):
        return buf.value
    err = C.windll.comdlg32.CommDlgExtendedError()
    if err: raise OSError(f'File dialog: {err:#x}')

def offline(event, args):
    if event in {'socket.connect', 'socket.sendto','socket.getaddrinfo','subprocess.Popen','os.system'}:
        raise PermissionError('Offline mode')

def main():
    name = sys.argv[1] if len(sys.argv)>1 else choose()
    if not name: return
    path = Path(name).absolute()
    if not path.drive or path.drive.startswith('\\') or C.windll.kernel32.GetDriveTypeW(str(path.anchor)) not in (2,3,5,6):
        raise ValueError('فایل را از دیسک محلی انتخاب کنید.')
    if path.suffix.lower()[1:] not in EXTS: raise ValueError('این قالب در این بسته پشتیبانی نمی‌شود.')
    sys.addaudithook(offline)
    os.environ['EXIFTOOL_PATH']=''
    if path.suffix.lower() == '.pptx':
        from clean_pptx import clean_pptx
        text = clean_pptx(path)
    else:
        from markitdown import MarkItDown
        text = MarkItDown(enable_plugins=False, exiftool_path='').convert_local(str(path)).text_content
    if not text.strip(): raise ValueError('متنی استخراج نشد. این نسخه OCR ندارد.')
    for n in range(10000):
        output = path.with_name(path.stem + (f' ({n})' if n else '') + '.md')
        try: f = output.open('x', encoding='utf-8')
        except FileExistsError: continue
        try:
            with f: f.write(text)
        except BaseException:
            output.unlink(missing_ok=True)
            raise
        break
    else: raise FileExistsError('نام آزاد برای خروجی پیدا نشد.')
    C.windll.user32.MessageBoxW(None, 'فایل Markdown ذخیره شد:\n'+str(output), TITLE, 0x40)

try:
    sys.stdout = sys.stderr = open(os.devnull, 'w', encoding='utf-8')
    main()
except Exception as e:
    C.windll.user32.MessageBoxW(None, 'تبدیل انجام نشد:\n'+str(e)[:2500], TITLE, 0x10)
