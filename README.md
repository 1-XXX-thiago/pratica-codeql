Meu Repositório de estudo de segurança no desenvolvimento (DevSecOps).

## O que foi praticado

- **CodeQL:** detectou uma injeção de SQL no `app.py`, corrigida com consulta parametrizada.
- **Dependabot:** abriu 4 alertas para o Flask 0.12.2, resolvidos com um pull request de atualização.
- **GitHub Actions:** o workflow `sca.yml` verifica as dependências com `pip-audit`.
- **Proteção de branch:** o merge no `main` exige que essa verificação passe.
- **Licenças:** verificação das licenças das dependências com `pip-licenses`.
- **Contêineres:** análise de imagens Python 3.8 e 3.13 com Trivy.
- **Segredos:** em uma branch de prática, usei um valor falso com GitHub Secrets, que apareceu mascarado (`***`) no log.
- **IaC:** em uma branch de prática, o Trivy detectou um contêiner rodando como root (DS-0002), corrigido com um usuário sem privilégios.
- **Azure Policy:** restringi regiões, criei uma política que exige a marca `ambiente` e agrupei as duas em uma iniciativa, testando bloqueios e liberações no portal. [Ver a prática](azure-policy/README.md).
- **Bloqueios de recursos:** testei os tipos Excluir e Somente leitura em um grupo de recursos. [Ver a prática](resource-locks/README.md).
- **Resposta a incidentes:** simulei a contenção de uma conta comprometida no Microsoft Entra ID, com um usuário de teste. [Ver a prática](identity-response/README.md).
- **Aprovação de publicação:** criei o ambiente `producao` com revisor obrigatório no GitHub Actions.
- **DAST:** em uma branch de prática, testei um app em execução com o OWASP ZAP e corrigi cabeçalhos de segurança ausentes.
- **Defender para Nuvem:** analisei as recomendações do CSPM gratuito e configurei notificações de alertas por email, sem ativar planos pagos.
  
## Testes realizados
- **Dependências:** Criei um pull request que voltava ao Flask 0.12.2, que falhou na verificação, teve o merge bloqueado e depois foi fechado.
- **Segredos:** um valor falso apareceu mascarado (`***`) no log.
- **IaC:** o Trivy reprovou o Dockerfile que rodava como root e aprovou a versão corrigida.
- **Azure Policy:** o portal bloqueou região não permitida e recurso sem a marca `ambiente`, e aprovou a validação com a configuração correta.
- **Bloqueios:** o tipo Excluir impediu apagar o grupo, e o Somente leitura impediu criar um recurso nele.
- **Identidade:** desabilitei a conta de teste, revoguei as sessões e conferi as ações nos logs de auditoria. A redefinição de senha foi recusada pelo portal.
- **Audit e isenção:** um recurso sem a marca foi criado, apareceu fora de conformidade e depois como isento.
- **Aprovação:** o job só executou após minha aprovação, em uma publicação simulada.
- **DAST:** os avisos do ZAP caíram de 7 para 1, sem falhas. O aviso restante vem do `Cache-Control: no-store`.
- **Modify:** a política adicionou a marca a um recurso novo e, com uma tarefa de correção, a um recurso já existente.
  
## Evidências

### Segredo mascarado
![Segredo mascarado no log](imagens/01-segredo-mascarado.png)

### Trivy: contêiner como root
![Alerta DS-0002 do Trivy](imagens/02-trivy-iac.png)

### Aprovação de publicação
![Job aprovado no ambiente producao](imagens/03-aprovacao.png)

### DAST: antes e depois
![ZAP com 7 avisos](imagens/04-zap-antes.png)
![ZAP com 1 aviso](imagens/05-zap-depois.png)

### Modify: marca adicionada
![Marca ambiente no nsg-antigo](imagens/06-modify-marca.png)

### Azure Policy: região bloqueada
![Região bloqueada pela política](imagens/07-policy-bloqueio.png)

### Bloqueios de recursos
![Exclusão bloqueada](imagens/08-lock-excluir.png)
![Grupo somente leitura](imagens/09-lock-somente-leitura.png)

### Audit: recurso fora de conformidade
![Conformidade da política de auditoria](imagens/10-policy-audit.png)

### Iniciativa: diagnóstico de um bloqueio
![Bloqueio pela iniciativa](imagens/11-iniciativa-bloqueio.png)

### Identidade: logs de auditoria
![Ações na conta de teste](imagens/12-identidade-logs.png)

### CodeQL: injeção de SQL corrigida
![Alerta de injeção de SQL corrigido](imagens/13-codeql-sql-corrigido.png)

### Dependabot: 4 alertas corrigidos
![Alertas do Dependabot fechados](imagens/14-dependabot-fechados.png)

### pip-audit: versão vulnerável reprovada
![Pull request com Flask 0.12.2 e pip-audit com falha](imagens/15-pip-audit-falhou.png)

### Trivy: análise de imagens
Pacotes Python com alertas altos nas duas imagens.

![Trivy na imagem python:3.8-slim](imagens/16-trivy-python38.png)
![Trivy na imagem python:3.13-slim](imagens/17-trivy-python313.png)

### Licenças: pip-licenses
![Licenças das dependências do Flask](imagens/18-pip-licenses.png)

### Defender para Nuvem: notificações de alertas
![Notificações por email configuradas](imagens/19-defender-notificacoes.png)
  
 
> Projeto somente para estudo, não usei em produção.
