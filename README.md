# Chatwoot pt-BR — Tradução Completa (100%)

Pacote de tradução **pt-BR (Português do Brasil)** completo para o
[Chatwoot](https://github.com/chatwoot/chatwoot) — testado na **v3.16.0**.

## Status

| Métrica | Valor |
|---|---|
| Cobertura vs EN | **100%** (3.442/3.442 chaves do dashboard) |
| Arquivos de locale | 38 JSONs + `index.js` |
| Licença | MIT |

O pt-BR oficial (Crowdin) tinha **563 chaves faltando (16,4%)** na v3.16.0 — telas inteiras
ficavam em inglês (Contatos, Central de Ajuda, Campanhas, papéis personalizados etc).
Este pacote completa tudo e ainda corrige placeholders quebrados que existem até no EN
(`MERGE_CONTACTS.SEARCH.ERROR`) e adiciona a família `CSAT_REPORTS.*`, ausente no upstream.

## Instalação

Copie os arquivos para o seu Chatwoot e recompile os assets (locales são compilados dentro
do bundle JS — copiar sozinho não basta):

```bash
cp locale/pt_BR/*.json <seu-chatwoot>/app/javascript/dashboard/i18n/locale/pt_BR/
cp locale/pt_BR/index.js <seu-chatwoot>/app/javascript/dashboard/i18n/locale/pt_BR/
cd <seu-chatwoot> && bundle exec rails assets:precompile   # requer node+pnpm
```

## Validação

```bash
python validate.py --en-dir /caminho/do/chatwoot/app/javascript/dashboard/i18n/locale/en
```

Exit code 0 quando a cobertura está 100%. A tabela completa por arquivo fica em
`COBERTURA.md`.
