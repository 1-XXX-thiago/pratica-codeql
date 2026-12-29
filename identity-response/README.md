# Prática: resposta a conta comprometida (simulação)

Exercício no Microsoft Entra ID com um usuário de teste. Não usei o Defender para Identidade.

## Ações
1. Desabilitei a conta.
2. Revoguei as sessões.
3. Tentei redefinir a senha.
4. Conferi as ações nos logs de auditoria.
5. Excluí o usuário de teste.

## Resultado
O portal recusou a redefinição de senha, mesmo com a conta habilitada para o teste. A conta voltou a ser desabilitada.

## Aprendizado
Num incidente real, não reativaria a conta sem avaliar o risco e escalaria a troca de senha para quem tem permissão.
