# Vinil do Meu Prezado — V16.3

Acervo musical pessoal: inventário sequencial de discos de vinil (#001–#685),
com busca, filtros, fotos das capas, backup em JSON e sincronização em tempo real (Supabase).

## Publicação

Site publicado no GitHub Pages: https://vinildomeuprezado.github.io/vinil-do-meu-prezado/

## Conteúdo

- `index.html` — aplicativo (PWA)
- `manifest.webmanifest` / `sw.js` — manifesto e service worker (cache `vinil-do-meu-prezado-v16.3`)
- `icons/` — ícones 192 e 512 com o logo do gramofone
- `assets/covers/` — 336 capas de discos
- `assets/logo-gramofone.*` — logo do gramofone 3D
- `backup/` — backup JSON com os 685 registros
- `gerar-qr.py` — gera os cartões de QR code para o endereço publicado

## QR code

O endereço antigo dos cartões (`celebrated-piroshki-4bdf64.netlify.app`) não
existe mais. Para gerar os QRs novos:

    python3 gerar-qr.py https://vinildomeuprezado.github.io/vinil-do-meu-prezado/
