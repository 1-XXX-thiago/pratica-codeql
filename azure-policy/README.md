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

## Iniciativa: pratica-iniciativa
Agrupei duas políticas (Locais permitidos em Canada Central e `exigir-tag-ambiente`) e fiz uma única atribuição a um grupo de recursos.

- **Brazil South, sem marca:** bloqueado.
- **Canada Central, com `ambiente: estudo`:** validação aprovada após digitar a marca novamente.

**Diagnóstico:** um teste com a marca aparentemente preenchida foi bloqueado. No Erro Bruto, `policyDefinitionReferenceId` mostrou que a regra da marca era a responsável.

## Audit e isenção
Atribuí a política `auditar-tag-ambiente` ao grupo `pratica-audit`.

- **Audit:** o grupo de segurança sem a marca foi criado e marcado como fora de conformidade.
- **Isenção (Waiver):** o recurso passou a constar como isento, com data de validade, mas continuou sem a marca.

## Modify e correção
Atribuí a política interna de adicionar marca (`ambiente: estudo`) ao grupo `pratica-modify`, com identidade gerenciada.

- **Recurso novo:** recebeu a marca automaticamente na criação.
- **Recurso antigo:** só foi corrigido após a tarefa de correção.
