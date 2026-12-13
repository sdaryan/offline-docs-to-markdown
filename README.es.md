# Offline Docs to Markdown · Windows CMD

[English](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Español](README.es.md) · [Հայերեն](README.hy.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md)

Convierte documentos y carpetas locales a Markdown UTF-8 desde CMD de Windows sin servicios en la nube.

![Demostración animada del inicio y la conversión de PDF a Markdown](assets/console-demo.gif)

**Windows x64** · **Python 3.10–3.14** · **[MarkItDown 0.1.10](https://pypi.org/project/markitdown/0.1.10/)**

## Descarga e instalación

1. En la rama de GitHub que contiene `START.bat`, selecciona **Code → Download ZIP**. Extrae todo de modo que `START.bat` quede directamente en `C:\OfflineDocs`. No ejecutes desde el ZIP.
2. Instala [Python para Windows](https://www.python.org/downloads/windows/) de 64 bits, de 3.10 a 3.14, con pip y el lanzador. Activa **Add Python to PATH**. Sal del entorno virtual y abre otra ventana de CMD.
3. Haz doble clic en `START.bat`. Se prueba `py -3` y después `python` si hace falta. Se comprueban las bibliotecas y MarkItDown 0.1.10. Si es necesario, pip instala las dependencias por Internet y el programa se reinicia.

> [!IMPORTANT]
> No se crea `.venv`. Los paquetes se comparten en el intérprete elegido, no entre todas las versiones. Pueden cambiar las dependencias de otros programas. Para compartirlos entre cuentas, instala Python para todos los usuarios.

## Conversión

Arrastra archivos o carpetas a CMD y pulsa Enter. También puedes pegar rutas separadas por espacios, entre comillas dobles si contienen espacios. Se incluyen subcarpetas. Escribe `Q` y pulsa Enter para salir.

```text
Drag and drop files or folders here, then press ENTER.
Or type a local path (Q to quit) > "C:\My Docs\Report.pdf" "D:\Data 2026"
```

`PDF` · `DOCX` · `PPTX` · `XLSX` · `XLS` · `CSV` · `HTML` · `HTM` · `EPUB` · `TXT` · `IPYNB` → `.md`

El porcentaje mide apertura, conversión y guardado de cada archivo, no páginas. Los fallos cuentan como procesados. El resultado se guarda junto al original sin sobrescribir archivos.

```text
Report.pdf  →  Report.md  →  Report (1).md
```

## Instalación manual y solución de problemas

Comandos opcionales de CMD. Si falta `py`, sustituye `py -3` por `python`. Usa el intérprete mostrado al iniciar. El último comando convierte dos entradas y termina.

```bat
cd /d C:\OfflineDocs
py -3 -V
py -3 -s -m pip --isolated install --no-user -r requirements.txt
py -3 -s -m pip check
py -3 -s launcher.py "C:\My Docs\Report.pdf" "D:\Data 2026"
```

Si se deniega el acceso, pide a un administrador que ejecute solo la instalación con ese intérprete. Convierte sin privilegios elevados. Si falta pip, usa `py -3 -m ensurepip --upgrade`. Si falla la descarga, comprueba Internet.

> [!NOTE]
> Usa solo archivos locales de confianza. Los PDF escaneados requieren OCR externo. Las tablas y el diseño pueden cambiar. Las restricciones de red no proporcionan aislamiento de seguridad.

---

[START.bat](START.bat) · [launcher.py](launcher.py) · [requirements.txt](requirements.txt) · [MIT](LICENSE) · [Microsoft MarkItDown](LICENSE-MarkItDown.txt) · [Third-party notices](ThirdPartyNotices.md)
