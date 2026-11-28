# Tênis em 3D e Realidade Aumentada

Catálogo de tênis em 3D com realidade aumentada, acessado por QR code. O cliente escaneia o código,
vê o tênis no navegador do celular, gira o produto, escolhe cor e tamanho, coloca o tênis no ambiente
pela câmera e fecha a compra pelo WhatsApp. Não precisa instalar nenhum app.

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
2. A página `index.html` lê o código do endereço (`?p=tenis-demo`) e carrega o modelo, as cores e os tamanhos desse produto. Sem o parâmetro, mostra o primeiro produto da lista.
3. O `gerar_qr.py` cria um QR code por produto, apontando para o endereço do site.

## Requisitos

- Python 3 (confira com `py --version`)
- cloudflared, opcional: necessário para abrir o site no celular durante os testes

## Instalação

```
py -m pip install -r requirements.txt
winget install --id Cloudflare.cloudflared
```

O segundo comando é para Windows. No macOS use `brew install cloudflared`. Depois de instalar, feche e abra o terminal.

## Como executar

Com o terminal dentro da pasta do projeto:

```
py -m http.server 8000
```

Abra `http://localhost:8000`. Os modelos 3D só carregam por um servidor, então não abra o `index.html` com duplo clique.

O AR só funciona no celular e exige HTTPS. Para testar no celular sem publicar, use um túnel temporário, em outro terminal:

```
cloudflared tunnel --url http://localhost:8000
```

O terminal mostra um endereço `https://alguma-coisa.trycloudflare.com`. Abra esse endereço no celular.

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

## Substituindo o modelo de um tênis

1. Coloque o novo `.glb` em `modelos/` com um nome diferente do antigo (por exemplo, `tenis-demo-v2.glb`), para o navegador não mostrar a versão antiga guardada em cache.
2. Em `produtos.json`, mude só o campo `modelo` do produto.
3. Se o modelo novo não tiver variantes de cor, remova a lista `cores` do produto. Se tiver, o campo `variante` de cada cor precisa ter o mesmo nome que está dentro do `.glb`.
4. Remova o arquivo antigo (`git rm modelos/tenis-demo.glb`) e envie as alterações.

O código do produto não muda, então o QR code continua valendo.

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
