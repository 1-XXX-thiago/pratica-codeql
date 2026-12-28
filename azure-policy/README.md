# Prática: Azure Policy

## Objetivo
Permitir recursos somente em Canada Central no grupo `pratica-policy`, com a atribuição `pratica-locais`.

## Resultados
- **Brazil South:** bloqueado pela `pratica-locais`.
- **East US:** com a minha regra ainda permitindo East US, foi bloqueado por uma política de regiões da assinatura.
- **Canada Central:** após ajustar minha regra, a validação foi aprovada.

## Aprendizado
Um recurso precisa atender a todas as políticas aplicáveis, incluindo as herdadas da assinatura.

## Política como código (Azure CLI)
Equivalente ao que fiz pelo portal (este comando não foi executado):

```bash
SCOPE=$(az group show --name pratica-policy --query id -o tsv)

az policy assignment create \
  --name pratica-locais \
  --scope "$SCOPE" \
  --policy e56962a6-4747-49cd-b67b-bf8b01975c4c \
  --params '{"listOfAllowedLocations":{"value":["canadacentral"]}}'
```

## Política personalizada: exigir marca
Criei a regra [exigir-tag-ambiente.json](exigir-tag-ambiente.json) e atribuí ao grupo `pratica-tag`.

- **Sem a marca `ambiente`:** validação bloqueada.
- **Com `ambiente: estudo`:** validação aprovada.
