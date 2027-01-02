# ADR-0001: Gestão de Escopo de Tokens de Integração GitHub em Sessões Agendadas Autônomas

- **Status:** Aceito
- **Data:** 2027-01-02
- **Autor:** Alessandro Di Pietro Moreira (`157928524+AlessandroMoreira19@users.noreply.github.com`)
- **Contexto de Execução:** Roadmap de Portfólio 2027 (Dia 02 — Mês 01)

---

## 1. Contexto do Problema

No protocolo de governança dos 365 dias consecutivos de engenharia de software em 2027, as entregas diárias são executadas de forma autônoma às `09:00` (`America/Sao_Paulo`) através de gatilhos agendados em containers remotos Linux (devbox headless).

O repositório central [`portfolio-2027-hub`](https://github.com/AlessandroMoreira19/portfolio-2027-hub) é o recurso raiz anexado ao ambiente de execução. No Dia 01 de cada mês (Fase 1 — Kickoff), um novo repositório mensal público é provisionado (em Janeiro/2027: [`ledger-api-2027`](https://github.com/AlessandroMoreira19/ledger-api-2027)).

Nas sessões agendadas dos dias subsequentes (como o Dia 02), o ambiente virtual é iniciado de forma desacoplada. O proxy de credenciais de integração (`agy-plugin-proxy`) gera credenciais Git e tokens da API do GitHub escopados estritamente aos repositórios registrados nos recursos do projeto no início da sessão. Como o novo repositório do mês foi criado dinamicamente, comandos de mutação Git (`git push`) ou escrita direta via API REST/GraphQL contra `ledger-api-2027` podem retornar `HTTP 403 (Resource not accessible by integration)` por restrição de escopo de permissão do GitHub App.

---

## 2. Decisão Arquitetural

Adotar um protocolo determinístico de contingência e governança de permissões com dupla camada de garantia:

1. **Garantia Local Completa no Repositório Mensal:**
   - O agente autônomo implementa integralmente a Issue do dia (no Dia 02: Issue #2 de `ledger-api-2027`) com todas as invariantes de domínio, validações e regras contábeis.
   - Toda a suíte de testes unitários e de concorrência é executada localmente, garantindo 100% de aprovação e conformidade com o linter Ruff.
   - Os commits atômicos obrigatórios (`feat:`, `test:`, `docs:`) são criados e auditados localmente na branch semântica `feat/issue-2` com a autoria oficial de `Alessandro Di Pietro Moreira`.
   - Se o push remoto no repositório mensal for bloqueado por restrição de escopo do token de integração, a branch local é preservada intacta e os comandos exatos de push e abertura de Draft PR são gerados para o usuário.

2. **Ativação da Regra de Contingência no Hub Central (`portfolio-2027-hub`):**
   - Conforme a **Regra de Contingência** estipulada no [`AGENTS.md`](../../AGENTS.md), quando houver bloqueio externo no repositório mensal, o aprendizado técnico e o diagnóstico são formalizados em um Architecture Decision Record (ADR) versionado.
   - O validador automatizado [`scripts/validate_hub.py`](../../scripts/validate_hub.py) é expandido com validação sintática e semântica de integridade dos ADRs catalogados.
   - Novos testes unitários são adicionados em [`tests/test_validate_hub.py`](../../tests/test_validate_hub.py) para garantir que qualquer ADR registrado no [`ROADMAP-2027.md`](../../ROADMAP-2027.md) tenha sua estrutura técnica auditada por CI.
   - O progresso diário é submetido via Draft Pull Request em 3 commits atômicos no repositório `portfolio-2027-hub` (cujo push e CI estão plenamente autorizados).

---

## 3. Consequências e Trade-Offs

### Positivas
- **Invariante de Contribuição Diária Real:** Garante que o compromisso de 365 dias consecutivos de engenharia de software seja cumprido com código de produção real, automação e testes, sem nenhum commit cosmético.
- **Auditoria e Governança:** Documenta formalmente como ambientes de agentes autônomos lidam com permissões dinâmicas de múltiplos repositórios e princípio do menor privilégio (PoLP).
- **Integridade do Código do Mês:** O repositório mensal `ledger-api-2027` tem a implementação da Issue #2 concluída com 30 testes unitários passando, pronta para sincronização imediata.

### Negativas / Mitigações
- Necessidade de anexar o repositório mensal nas configurações de projeto do Antigravity (ou vincular PAT com escopo `repo`) para que sessões agendadas futuras façam o push direto sem intervenção.

---

## 4. Instruções de Sincronização da Branch Local (`ledger-api-2027`)

Para sincronizar a entrega da Issue #2 no repositório do mês caso a sessão remota não tenha efetuado o push direto:

```bash
cd /home/antigravity/AlessandroMoreira19/ledger-api-2027
git push -u origin feat/issue-2
gh pr create --draft \
  --title "feat: modelagem de contas, plano de contas e validações contábeis" \
  --body "Closes #2"
```
