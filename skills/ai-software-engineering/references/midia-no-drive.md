# PDFs e imagens no Google Drive

A pasta [Ebooks Software AI](https://drive.google.com/drive/folders/1kXYY8p2CgxOV67vHevCSnIixUnqzHPfj) guarda os PDFs originais por nome de arquivo. Cada livro tem os recortes na pasta [Imagens](https://drive.google.com/drive/folders/1jFxhGVJzjyF8SSg6qRYRaDLVTtfzsRFO), em `Imagens/<livro>/<arquivo>`. Os capítulos e relatórios indicam esses nomes. Nos relatórios de revisão, os campos `drive_source` e `drive_asset` dão os caminhos atuais, e os campos antigos preservam a trilha da extração. Abra o arquivo só quando a evidência exigir conferir a edição, a página ou a disposição visual.

Com o Drive para computador, o localizador detecta o Meu Drive no macOS e procura Meu Drive ou My Drive nas letras de unidade do Windows. No Windows, use o mesmo ambiente Python disponível para a busca. Se o Drive estiver espelhado numa pasta personalizada ou houver duas bibliotecas montadas, defina `AI_SOFTWARE_ENGINEERING_DRIVE` para a pasta **Ebooks Software AI** dessa máquina. O caminho é uma configuração local.

Da raiz da skill, o localizador retorna o caminho absoluto existente para abrir em seguida:

```text
python scripts/localizar_midia.py designing-interfaces-en.pdf
python scripts/localizar_midia.py Imagens/designing-interfaces/p0467-01.png
```

Se o Drive estiver indisponível, use o Markdown e os índices para a parte que eles cobrem e indique qualquer detalhe que dependa do arquivo visual. Pelo navegador, os links abrem os arquivos ou as pastas no Drive com a conta autorizada. O fluxo de busca textual funciona com a mídia desconectada.
