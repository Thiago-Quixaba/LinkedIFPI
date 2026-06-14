# Padrão de Commits

Todos os commits do projeto devem seguir o modelo abaixo:

```text
<Título> - <Versão>

Actions:
<Tipo> <Ação>
<Tipo> <Ação>
...
```

## Formatação

### Título

* O título deve utilizar o padrão **Title Case**, ou seja, a primeira letra de cada palavra deve ser maiúscula.

### Ações

* A descrição de cada ação deve começar com letra maiúscula.

## Tipos de ação

| Símbolo | Significado                                                      |
| ------- | ---------------------------------------------------------------- |
| `+`     | Adição de arquivos, funcionalidades ou recursos                  |
| `-`     | Deleção de arquivos, funcionalidades ou recursos                 |
| `~`     | Alteração, refatoração ou modificação de comportamento existente |
| `!`     | Reparo de bugs, falhas ou problemas identificados                |

## Numeração de versão

O projeto utiliza o padrão:

```text
X.Y.Z
```

Onde:

* **X (Major):** Quebras de compatibilidade ou marcos importantes do projeto.
* **Y (Minor):** Adição de novas funcionalidades.
* **Z (Patch):** Correções de bugs e melhorias internas.