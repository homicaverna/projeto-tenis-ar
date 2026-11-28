# Instalação e uso

## Requisitos

- Python 3 (confira com `py --version`)
- cloudflared, opcional, só para abrir o site no celular durante os testes

## Instalação

```
py -m pip install -r requirements.txt
winget install --id Cloudflare.cloudflared
```

O segundo comando é para Windows. Depois de instalar o cloudflared, feche e abra o terminal e confira com `cloudflared --version`.
No macOS use `brew install cloudflared`; no Linux, siga o guia de download da Cloudflare.

## Executando

Abra o terminal dentro da pasta do projeto (a que tem o `index.html`).

**Servidor local** (deixe aberto):

```
py -m http.server 8000
```

Abra `http://localhost:8000` no computador. Os modelos 3D só carregam por um servidor, então abrir o `index.html` com duplo clique não funciona.

**Túnel para o celular** (em outro terminal, deixe aberto):

```
cloudflared tunnel --url http://localhost:8000
```

O terminal mostra um endereço `https://alguma-coisa.trycloudflare.com`. Abra esse endereço no celular. O AR exige HTTPS e só funciona no celular.
O endereço muda toda vez que o túnel é aberto e deixa de funcionar quando o cloudflared é fechado.

**QR codes** (em um terceiro terminal):

```
py gerar_qr.py https://alguma-coisa.trycloudflare.com
```

Os PNGs ficam na pasta `qrs/`, um por produto. Gere os QR codes só depois de definir o endereço final do site, porque o QR guarda o endereço.

## Configuração

### WhatsApp

Em `produtos.json`, troque o número de exemplo pelo da loja, no formato 55 + DDD + número, só com dígitos:

```json
"loja": { "nome": "Sua Loja", "whatsapp": "5511999999999" }
```

### Adicionar um produto

Veja [Arquitetura](arquitetura.md#produtosjson) para todos os campos. Resumo:

1. Coloque o `.glb` em `modelos/`.
2. Acrescente o produto em `produtos.json`:

```json
"tenis-corrida": {
  "nome": "Tênis Corrida 02",
  "preco": 459.9,
  "modelo": "modelos/tenis-corrida.glb",
  "tamanhos": [38, 39, 40, 41, 42]
}
```

3. Gere os QR codes de novo.

### Escolher qual tênis aparece

O tênis exibido é o do parâmetro `p` do endereço: `/?p=tenis-corrida`. Sem o parâmetro, a página mostra o primeiro produto de `produtos.json`.

## Fluxo do cliente

1. Escaneia o QR code e abre o link.
2. Gira o tênis com o dedo e aproxima com o gesto de pinça.
3. Escolhe a cor e o tamanho.
4. Toca em **Ver no meu espaço** e aponta a câmera para o chão ou uma mesa.
5. Toca em **Comprar pelo WhatsApp**, que abre a conversa com a mensagem pronta.

No computador, o botão de AR não aparece e a página avisa para abrir o link no celular.
