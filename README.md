# Tênis em 3D e Realidade Aumentada

Catálogo de tênis em 3D com realidade aumentada, acessado por QR code. O cliente escaneia o código,
vê o tênis no navegador do celular, gira o produto, escolhe cor e tamanho, coloca o tênis no ambiente
pela câmera e fecha a compra pelo WhatsApp. Não precisa instalar nenhum app.

<!-- Depois de publicar, adicione aqui o link da demonstração e uma captura de tela:
     ![Captura de tela](docs/captura.png) -->

## Sobre o trabalho

Projeto da disciplina de Realidade Virtual e Aumentada – Ciência da Computação.

**Professor(a):** Everton Simões da Motta

**Integrantes:**

- Bryan Pollo Ricci - RA: 638308
- Geison Rubieltno Nunes de Souza - RA: 634999
- Luís Fernando Moyses Vílas Boas - RA: 634557
- Luís Henrique dos Santos Fedochenco Alves - RA: 638229
- Luiz Felipe Gomes de Mendonça - RA: 634557

## Funcionalidades

- Visualizador 3D interativo (girar e aproximar o produto)
- Realidade aumentada ("Ver no meu espaço") em celulares compatíveis
- Seleção de cor e tamanho
- Botão de compra pelo WhatsApp com a mensagem pronta (produto, cor e tamanho)
- Um link e um QR code para cada produto
- Catálogo configurado em um único arquivo (`produtos.json`)
- Gerador de QR codes em Python

## Tecnologias

- HTML, CSS e JavaScript
- [`<model-viewer>`](https://modelviewer.dev/) (Google) para o 3D e o AR
- Modelos 3D no formato `.glb`
- Python com a biblioteca `qrcode` para gerar os QR codes

## Como funciona

1. Cada tênis tem um código em `produtos.json` (por exemplo, `tenis-demo`).
2. A página `index.html` lê o código do endereço (`?p=tenis-demo`) e carrega o modelo, as cores e os tamanhos desse produto.
3. O `gerar_qr.py` cria um QR code por produto, apontando para o endereço do site.

## Como executar

Requisito: Python 3.

```
py -m pip install -r requirements.txt
py -m http.server 8000
```

Abra `http://localhost:8000`. Os modelos 3D só carregam por um servidor, então não abra o `index.html` com duplo clique.

O AR só funciona no celular e exige HTTPS. Para testar no celular sem publicar, use um túnel temporário:

```
cloudflared tunnel --url http://localhost:8000
```

### Gerar os QR codes

```
py gerar_qr.py https://endereco-do-site
```

Os arquivos ficam na pasta `qrs/`. Gere os QR codes só depois de definir o endereço final do site.

## Documentação

- [Instalação e uso](docs/instalacao-e-uso.md)
- [Arquitetura](docs/arquitetura.md)
- [Modelos 3D](docs/modelos-3d.md)
- [Solução de problemas](docs/solucao-de-problemas.md)

## Estrutura do projeto

```
.
├── index.html        # página do site
├── produtos.json     # dados da loja e dos tênis
├── gerar_qr.py       # gerador de QR codes
├── requirements.txt  # dependências do Python
├── modelos/          # modelos 3D (.glb)
├── docs/             # documentação
├── LICENSE
└── README.md
```

## Adicionando um tênis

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

3. Gere os QR codes de novo. O produto abre em `?p=tenis-corrida`.

Se o modelo não tiver variantes de cor, deixe a lista `cores` de fora e o seletor de cor não aparece.

## Modelos 3D

Os modelos podem ser criados escaneando o tênis real com apps de fotogrametria (como KIRI Engine,
Scaniverse ou Polycam) e exportando em `.glb`. Para abrir rápido no celular, o ideal é manter cada
arquivo abaixo de 5 MB.

## Limitações

- O AR depende de celular e navegador compatíveis, e de HTTPS.
- A troca de cor só funciona em modelos com variantes de material.
- No Android, o AR pode abrir com a cor padrão.
- Modelos escaneados podem precisar de ajuste de escala para aparecer no tamanho real.

## Créditos

- Modelo de demonstração: *MaterialsVariantsShoe*, do repositório
  [Khronos glTF Sample Assets](https://github.com/KhronosGroup/glTF-Sample-Assets)
  (licença CC-BY 4.0, confira a licença no repositório).
- [`<model-viewer>`](https://modelviewer.dev/), do Google.

## Licença

Código sob licença MIT (veja `LICENSE`). O modelo de demonstração segue a licença própria indicada acima.
