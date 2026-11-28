# Solução de problemas

## `No module named 'qrcode'`

A biblioteca do QR code não está instalada, ou o Python que a instalou é diferente do que roda o script. Use o mesmo comando para instalar e rodar:

```
py -m pip install -r requirements.txt
py gerar_qr.py https://endereco-do-site
```

## A página abre em branco ou o tênis não carrega

O `index.html` foi aberto com duplo clique. Use o servidor local (`py -m http.server 8000`) ou o endereço publicado.

## O botão "Ver no meu espaço" não aparece

Possíveis causas:

- Está abrindo no computador (o AR só funciona no celular).
- O celular ou o navegador não suporta AR. Teste no Chrome (Android) ou no Safari (iPhone).
- O endereço não é HTTPS. Use o túnel do cloudflared ou um site publicado.

## O QR code parou de funcionar

O endereço mudou, o que é comum com o túnel do cloudflared. Gere o QR de novo com o endereço atual.

## "Produto não encontrado"

O código depois de `?p=` não existe em `produtos.json`. Confira se está escrito igual, com as mesmas letras minúsculas e sem acentos.

## O tênis troca de cor no computador, mas não no AR do Android

O AR do Android pode abrir com a cor padrão do modelo. No iPhone, a cor escolhida vai junto para o AR.

## A página demora para abrir no celular

O modelo 3D está pesado. Reduza o arquivo para menos de 5 MB (veja [Modelos 3D](modelos-3d.md#preparar-o-arquivo)).

## O botão de compra abre o WhatsApp com número errado

O número em `produtos.json` ainda é o de exemplo, ou está fora do formato. Use 55 + DDD + número, só com dígitos.

## O túnel não inicia (cloudflared)

Confirme que o servidor local está rodando na porta 8000 em outro terminal e que a instalação funcionou (`cloudflared --version`). Se o `cloudflared` não for reconhecido, feche e abra o terminal depois de instalar.
