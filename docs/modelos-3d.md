# Modelos 3D

O site usa modelos no formato `.glb`. O modelo de demonstração vem de um repositório público (veja os créditos no README).

## Onde conseguir um modelo

- **Escanear o tênis real** com um app de fotogrametria no celular (descrito abaixo).
- **Modelos prontos**, como os do Sketchfab. Confira a licença antes de usar em uma loja.
- **Modelar no Blender** e exportar em glTF/GLB.

## Apps de escaneamento

| App | Observações |
|---|---|
| KIRI Engine (Android, iPhone e web) | Exporta GLB. O plano grátis limita as exportações por semana. O plano Pro tem um modo para objetos sem textura e superfícies reflexivas |
| Scaniverse | Exporta GLB. Verifique se há versão para o seu celular |
| Polycam | Exporta GLB, mas o plano grátis limita formatos |

Planos e limites mudam com frequência. Faça uma exportação de teste antes de escanear com calma, para confirmar que o `.glb` sai no plano que você usa.

## Como escanear um tênis

Tênis são difíceis de escanear por causa de brilhos, cores lisas (branco ou preto total) e malha.

- Apoie o tênis sobre uma superfície com textura (jornal, pano estampado), longe de sol direto.
- Use luz clara e uniforme, sem flash e sem reflexos.
- Amarre bem os cadarços e encha o tênis com papel para manter a forma.
- Dê a volta completa em três alturas (de cima, na altura do tênis e rente ao chão), devagar. Em geral são 60 a 100 fotos com bastante sobreposição.
- Não mexa no tênis durante a captura.

## Preparar o arquivo

1. Exporte como `.glb`.
2. Confira o resultado em um visualizador 3D (o Visualizador 3D do Windows serve) e corte o chão e os restos em volta pelo próprio app, se ele permitir.
3. Reduza o tamanho. Para abrir rápido no celular, o ideal é ficar abaixo de 5 MB. É preciso ter o Node.js instalado (`winget install OpenJS.NodeJS.LTS`):

```
npx @gltf-transform/cli optimize entrada.glb saida.glb --compress draco --texture-compress webp
```

Se o AR falhar no iPhone com o arquivo otimizado, tente sem `--compress draco`.

4. Salve em `modelos/` e cadastre o produto em `produtos.json`.

## Cores

Um escaneamento tem uma cor só. Para vender o mesmo tênis em outras cores, escaneie cada cor e cadastre como produtos diferentes.

O seletor de cor do site só funciona em modelos que tenham variantes de material (extensão `KHR_materials_variants` do glTF), normalmente criadas no Blender. O modelo de demonstração tem três: `midnight`, `beach` e `street`. Sem variantes, deixe a lista `cores` fora do produto.

## Escala no AR

Apps de fotogrametria podem gerar o modelo sem escala real, e o tênis pode aparecer gigante ou minúsculo no ambiente. Teste no AR com o primeiro modelo. Um tênis adulto tem cerca de 28 a 30 cm de comprimento, e é com essa referência que se confere o tamanho no AR. O projeto ainda não tem ajuste de escala por produto (veja os próximos passos no README).
