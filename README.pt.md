# Converter documentos para Markdown sem ligação à Internet

[Outros idiomas](README.md) · [Transferir para Windows](https://github.com/sdaryan/offline-docs-to-markdown/releases)

## Quando utilizar

Se as regras de segurança não permitirem enviar documentos para serviços externos, pode convertê-los num computador local com Windows de 64 bits. A conversão não requer ligação à Internet nem a instalação separada do Python.

Para fazer perguntas sobre um PDF de texto no Claude, Gemini, Codex, Grok ou DeepSeek, experimente convertê-lo primeiro para Markdown. Reveja o texto e, se tiver autorização para o partilhar, envie apenas os excertos necessários. Desta forma, pode reduzir o número de tokens de entrada e o consumo de créditos; a poupança depende do documento e da faturação do serviço. Guarde o original se a pergunta depender de gráficos ou da disposição dos elementos na página.

## Como utilizar

1. Transfira `MarkItDown-Offline-Win64-v3.zip` e extraia todo o conteúdo. Mantenha `Convert.exe` junto da pasta `runtime`.
2. Faça duplo clique em `Convert.exe`. Na janela de seleção, escolha um ficheiro local e clique em **Abrir**. Em alternativa, arraste o documento e largue-o sobre `Convert.exe`.
3. No final, uma mensagem apresenta o caminho completo do ficheiro guardado, não uma pré-visualização do texto. Abra a pasta do documento original e consulte o resultado, por exemplo `report.md`, num editor de texto. Se o nome já existir, será criado `report (1).md`. A pasta deve permitir a escrita.

## Formatos suportados

PDF com texto, Word (`.docx`), PowerPoint (`.pptx`), Excel (`.xlsx`, `.xls`), CSV, HTML local (`.html`, `.htm`), TXT, EPUB e cadernos Jupyter (`.ipynb`). Cada diapositivo dá origem a uma secção com texto e tabelas, sem imagens nem notas do apresentador. Não inclui reconhecimento ótico de carateres (OCR) para páginas digitalizadas.

O motor de conversão é o [Microsoft MarkItDown](https://github.com/microsoft/markitdown). O programa de arranque e o código de formatação dos diapositivos foram desenvolvidos para este projeto. O código é aberto e a [licença MIT](LICENSE) permite a utilização pessoal. Pode propor melhorias na [secção Issues](https://github.com/sdaryan/offline-docs-to-markdown/issues), sem anexar documentos confidenciais.
