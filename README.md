# O meu pai me disse — site da Aline Alves

Site do livro infantil *O meu pai me disse*, de Aline Alves. No ar em https://aline-alves-qxb.pages.dev

## Como está organizado

- `_fonte/index.html` — a página inteira: HTML, CSS e JavaScript (GSAP + ScrollTrigger, carregados por CDN).
- `_fonte/img/` — as imagens do site.
- `_fonte/montar.py` — gera o arquivo final `index.html` (na pasta acima de `_fonte`) com as imagens embutidas, num arquivo só.

## Editar e publicar

1. Edite `_fonte/index.html`.
2. Rode `python3 _fonte/montar.py` para gerar o `index.html` final.
3. Publique o `index.html` gerado (hoje no Cloudflare Pages, projeto `aline-alves`).

## Pendências

- Loja: o preço R$ 49,90 é de exemplo e o pagamento ainda não está ligado. O carrinho tem ganchos em `window.LOJA` para integrar Melhor Envio (frete) e InfinitePay (pagamento).
