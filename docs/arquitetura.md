# Arquitetura

O projeto é um site estático: não tem servidor próprio nem banco de dados. Tudo roda no navegador do cliente, e os dados dos produtos ficam em um arquivo JSON.

## Fluxo

```mermaid
flowchart LR
  A["Cliente escaneia o QR code"] --> B["Navegador abre o link com ?p=codigo"]
  B --> C["index.html lê produtos.json"]
  C --> D["model-viewer carrega o modelo .glb"]
  D --> E["Cliente gira o tênis, escolhe cor e tamanho"]
  E --> F["Ver no meu espaço (AR)"]
  E --> G["Comprar pelo WhatsApp"]
```

## Componentes

| Arquivo | Função |
|---|---|
| `index.html` | Página única: visualizador 3D, seletores de cor e tamanho, botões de AR e WhatsApp |
| `produtos.json` | Dados da loja e dos produtos |
| `modelos/` | Modelos 3D em `.glb` |
| `gerar_qr.py` | Gera um QR code (PNG) para cada produto |

## Dependências externas

| Dependência | Uso | Como é carregada |
|---|---|---|
| `<model-viewer>` 3.5.0 (Google) | Visualizador 3D e AR | Script via CDN (jsDelivr) |
| Archivo (Google Fonts) | Tipografia da página | Folha de estilo do Google Fonts |
| `qrcode[pil]` | Geração dos QR codes | `pip`, via `requirements.txt` |

Sem acesso à internet, a página não carrega o visualizador.

## produtos.json

```json
{
  "loja": { "nome": "Sua Loja", "whatsapp": "5511999999999" },
  "produtos": {
    "tenis-demo": {
      "nome": "Tênis Urbano 01",
      "preco": 399.9,
      "modelo": "modelos/tenis-demo.glb",
      "cores": [
        { "nome": "Midnight", "variante": "midnight", "hex": "#1d2433" }
      ],
      "tamanhos": [37, 38, 39, 40]
    }
  }
}
```

| Campo | Tipo | Descrição |
|---|---|---|
| `loja.nome` | texto | Nome da loja (reservado; a página ainda não o exibe) |
| `loja.whatsapp` | texto | Número com 55 + DDD + número, só dígitos |
| `produtos.<código>` | objeto | O código vira o parâmetro do link (`?p=código`). Use minúsculas, sem espaços e sem acentos |
| `nome` | texto | Nome exibido e usado na mensagem do WhatsApp |
| `preco` | número | Valor em reais, formatado como moeda na página |
| `modelo` | texto | Caminho do arquivo `.glb` |
| `cores` | lista (opcional) | Cada cor tem `nome`, `variante` (nome da variante de material dentro do `.glb`) e `hex` (cor da amostra) |
| `tamanhos` | lista (opcional) | Tamanhos disponíveis |

Se `cores` ou `tamanhos` forem omitidos, o seletor correspondente some da página.

## Comportamento da página

- **Escolha do produto:** lê o parâmetro `p` do endereço. Sem ele, usa o primeiro produto. Se o código não existir, mostra "Produto não encontrado".
- **Cor:** a primeira cor da lista vem selecionada. Ao trocar, a página aplica a variante de material correspondente no modelo (`variantName`).
- **Tamanho:** nenhum vem selecionado. Se o cliente escolher, o tamanho entra na mensagem do WhatsApp.
- **WhatsApp:** o botão abre `https://wa.me/<número>?text=<mensagem>`, com a mensagem "Olá! Quero o *nome*, cor *cor*, tamanho *tamanho*." (cor e tamanho aparecem só se escolhidos).
- **AR:** depois que o modelo carrega, a página verifica se o aparelho suporta AR. Se sim, mostra o botão **Ver no meu espaço**; se não, mostra o aviso para abrir o link no celular. O `<model-viewer>` usa WebXR e Scene Viewer no Android e Quick Look no iPhone.
- **Acessibilidade:** a rotação automática é desligada para quem pede redução de movimento no sistema, e os seletores são navegáveis pelo teclado.

## gerar_qr.py

Lê os códigos de `produtos.json` e, para cada um, gera `qrs/<código>.png` apontando para `<endereço>/?p=<código>`. O endereço é passado na linha de comando.

## Decisões de projeto

- **Web em vez de app:** o cliente escaneia e já vê o produto, sem instalar nada. Para venda, menos atrito significa mais gente chegando ao produto.
- **Site estático com JSON:** não precisa de servidor, o que simplifica a hospedagem e reduz custo. A contrapartida é que o lojista edita o JSON à mão.
- **Um link por produto:** o QR pode ficar na caixa, na etiqueta ou na vitrine de cada tênis.
