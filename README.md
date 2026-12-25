# pratica-codeql

Meu Repositório de estudo de segurança no desenvolvimento (DevSecOps).

## O que foi praticado

- **CodeQL:** detectou uma injeção de SQL no `app.py`, corrigida com consulta parametrizada.
- **Dependabot:** abriu 4 alertas para o Flask 0.12.2, resolvidos com um pull request de atualização.
- **GitHub Actions:** o workflow `sca.yml` verifica as dependências com `pip-audit`.
- **Proteção de branch:** o merge no `main` exige que essa verificação passe.

## Teste realizado

Criei um pull request que voltava ao Flask 0.12.2, que falhou na verificação, teve o merge bloqueado e depois foi fechado.

> Projeto somente para estudo, não usei em produção.
