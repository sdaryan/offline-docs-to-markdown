# Offline Docs to Markdown · Windows CMD

[English](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Español](README.es.md) · [Հայերեն](README.hy.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md)

Converta documentos e pastas locais em Markdown UTF-8 no CMD do Windows sem serviços de nuvem.

![Demonstração animada da execução e conversão de PDF em Markdown](assets/console-demo.gif)

**Windows x64** · **Python 3.10–3.14** · **[MarkItDown 0.1.10](https://pypi.org/project/markitdown/0.1.10/)**

## Download e instalação

1. Na ramificação do GitHub que contém `START.bat`, selecione **Code → Download ZIP**. Extraia tudo de modo que `START.bat` fique diretamente em `C:\OfflineDocs`. Não execute dentro do ZIP.
2. Instale o [Python para Windows](https://www.python.org/downloads/windows/) de 64 bits, versão 3.10 a 3.14, com pip e o inicializador. Marque **Add Python to PATH**. Saia do ambiente virtual e abra uma nova janela do CMD.
3. Clique duas vezes em `START.bat`. O programa tenta `py -3` e depois `python` se necessário. Ele verifica as bibliotecas e o MarkItDown 0.1.10. Se necessário, instala as dependências pela internet com pip e reinicia.

> [!IMPORTANT]
> Não é criada uma pasta `.venv`. Os pacotes são compartilhados no interpretador escolhido, não em todas as versões. Isso pode alterar dependências de outros programas. Para compartilhar entre contas, instale o Python para todos os usuários.

## Conversão

Arraste arquivos ou pastas para o CMD e pressione Enter. Também é possível colar caminhos separados por espaços, usando aspas duplas em cada caminho que contenha espaços. As subpastas são incluídas. Digite `Q` e pressione Enter para sair.

```text
Drag and drop files or folders here, then press ENTER.
Or type a local path (Q to quit) > "C:\My Docs\Report.pdf" "D:\Data 2026"
```

`PDF` · `DOCX` · `PPTX` · `XLSX` · `XLS` · `CSV` · `HTML` · `HTM` · `EPUB` · `TXT` · `IPYNB` → `.md`

A porcentagem considera abertura, conversão e gravação de cada arquivo, não páginas. Falhas contam como itens processados. A saída fica ao lado do original sem substituir arquivos existentes.

```text
Report.pdf  →  Report.md  →  Report (1).md
```

## Instalação manual e solução de problemas

Comandos opcionais no CMD. Se `py` não estiver disponível, troque `py -3` por `python`. Use o interpretador mostrado na inicialização. O último comando converte duas entradas e encerra.

```bat
cd /d C:\OfflineDocs
py -3 -V
py -3 -s -m pip --isolated install --no-user -r requirements.txt
py -3 -s -m pip check
py -3 -s launcher.py "C:\My Docs\Report.pdf" "D:\Data 2026"
```

Se o acesso for negado, peça ao administrador que execute apenas o comando de instalação com o mesmo interpretador. Converta sem privilégios elevados. Se faltar pip, use `py -3 -m ensurepip --upgrade`. Se o download falhar, verifique a conexão.

> [!NOTE]
> Use apenas arquivos locais confiáveis. PDFs digitalizados exigem OCR externo. Tabelas e layout podem mudar. As restrições de rede não garantem isolamento.

---

[START.bat](START.bat) · [launcher.py](launcher.py) · [requirements.txt](requirements.txt) · [MIT](LICENSE) · [Microsoft MarkItDown](LICENSE-MarkItDown.txt) · [Third-party notices](ThirdPartyNotices.md)
