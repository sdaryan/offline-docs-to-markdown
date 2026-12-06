# Conversión de documentos a Markdown sin conexión

[Otros idiomas](README.md) · [Descargar para Windows](https://github.com/sdaryan/offline-docs-to-markdown/releases)

## Cuándo resulta útil

Si las normas de seguridad no permiten subir documentos a servicios externos, puedes convertirlos en un equipo local con Windows de 64 bits. No necesitas conexión a internet ni instalar Python por separado.

Para consultar un PDF de texto con Claude, Gemini, Codex, Grok o DeepSeek, prueba a convertirlo primero a Markdown. Revisa el resultado y, si tienes permiso para compartirlo, envía solo los fragmentos necesarios. Así puedes reducir los tokens de entrada y el gasto de créditos; el ahorro depende del documento y de cómo facture el servicio. Conserva el original si la consulta depende de un gráfico o del diseño de la página.

## Cómo usarlo

1. Descarga `MarkItDown-Offline-Win64-v3.zip` y extrae todo su contenido. Deja `Convert.exe` junto a la carpeta `runtime`.
2. Haz doble clic en `Convert.exe`. En la ventana que se abre, selecciona un archivo local y pulsa **Abrir**. También puedes arrastrar el documento sobre `Convert.exe` y soltarlo.
3. Al terminar, un mensaje muestra la ruta completa del archivo guardado, no una vista previa del texto. Ve a la carpeta del documento original y abre el resultado, por ejemplo `report.md`, en un editor de texto. Si el nombre ya existe, se crea `report (1).md`. Necesitas permiso de escritura en esa carpeta.

## Formatos compatibles

PDF con texto, Word (`.docx`), PowerPoint (`.pptx`), Excel (`.xlsx`, `.xls`), CSV, HTML local (`.html`, `.htm`), TXT, EPUB y cuadernos de Jupyter (`.ipynb`). Cada diapositiva ocupa una sección con texto y tablas, sin imágenes ni notas del presentador. No incluye reconocimiento óptico de caracteres (OCR) para páginas escaneadas.

El motor de conversión es [Microsoft MarkItDown](https://github.com/microsoft/markitdown). El lanzador y el código que da formato a las diapositivas son propios de este proyecto. Es de código abierto y la [licencia MIT](LICENSE) permite el uso personal. Puedes proponer mejoras en [Issues](https://github.com/sdaryan/offline-docs-to-markdown/issues); no adjuntes documentos confidenciales.
