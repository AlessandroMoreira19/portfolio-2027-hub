<div align="center">
  <h1>Portfolio 2027 Hub</h1>

  <p>
    Repositório central de governança, arquitetura e validação automatizada do <strong>Roadmap de Engenharia de Software 2027</strong> — 365 dias consecutivos construindo 12 sistemas completos de nível de produção.
  </p>

  <p>
    <img src="https://img.shields.io/badge/Python-3.12+-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.12+" />
    <img src="https://img.shields.io/badge/Linter-Ruff-D7FF64?style=flat-square&logo=ruff&logoColor=black" alt="Ruff" />
    <img src="https://img.shields.io/badge/Testes-unittest-10B981?style=flat-square" alt="Python unittest" />
    <img src="https://img.shields.io/badge/CI-GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions" />
  </p>
</div>

---

## Sobre o Projeto

O **Portfolio 2027 Hub** centraliza o planejamento técnico, o protocolo operacional e a verificação estrutural contínua do ciclo anual de engenharia de software de `01/01/2027` a `31/12/2027` — cobrindo Backend Distribuído, Banco de Dados ACID, Front-End de Alta Performance, Observabilidade, Mobile Offline-First, Tempo Real, IA/RAG, Agentes com Guardrails, Segurança, Open Source, IaC/DevOps e Micro-SaaS.

> [!NOTE]
> **Mês Ativo (Janeiro / 2027):** [`ledger-api-2027`](https://github.com/AlessandroMoreira19/ledger-api-2027) — API de Ledger Financeiro com Idempotência (PostgreSQL, ACID, locks de concorrência, chaves de idempotência e webhooks). Kickoff concluído e 31 issues técnicas em andamento.

Para impedir desvios de escopo, links quebrados ou inconsistências de status ao longo das atualizações diárias, o repositório conta com um validador próprio em **Python 3.12** (biblioteca padrão) executado automaticamente a cada push e Pull Request via **GitHub Actions**.

---

## Funcionalidades Principais

- **Matriz anual auditável ([`ROADMAP-2027.md`](./ROADMAP-2027.md)):** cronograma técnico dos 12 projetos mensais, escopo arquitetural, histórico de fases e registro de contingências e ADRs.
- **Protocolo operacional estrito ([`AGENTS.md`](./AGENTS.md)):** regras inegociáveis de governança (commits atômicos semânticos, Draft PRs estruturados, testes obrigatórios antes do push e identidade Git verificada) para as Fases `0` a `4`.
- **Validador estrutural de governança (`scripts/validate_hub.py`):** CLI que verifica cabeçalhos obrigatórios, integridade das 12 linhas mensais, invariantes entre status (`Planejado`, `Em andamento`, `Concluído`) e URLs de repositório, elementos mandatórios do protocolo e resolução em disco de todos os links Markdown relativos.
- **Suíte de testes e CI automatizado (`tests/test_validate_hub.py` e `.github/workflows/ci.yml`):** cobertura de cenários válidos e casos de borda integrada ao linter `Ruff`.

---

## Arquitetura & Decisões Técnicas

- **Validador Zero-Dependency (`stdlib` Python 3.12):** o motor de verificação usa apenas módulos nativos (`pathlib`, `re`, `dataclasses`, `argparse`), garantindo execução determinística e instantânea tanto localmente quanto em runners de CI.
- **Isolamento de testes com fixtures temporárias:** a suíte `unittest` copia os artefatos reais para diretórios temporários (`tempfile.TemporaryDirectory`) para simular corrupções de tabela, status inválidos, links quebrados e ausência de arquivos sem tocar na árvore de trabalho.
- **Ciclo de execução em fases bem definidas:**

```mermaid
flowchart LR
    F0["Fase 0: Preparação Hub (Antes de 01/01/2027)"] --> F1["Fase 1: Kickoff Mensal (Dia 1 do Mês)"]
    F1 --> F2["Fase 2: Entrega Diária (3+ Commits Atômicos + Draft PR)"]
    F2 -->|"Próxima Issue / Polimento"| F2
    F2 --> F3["Fase 3: Fechamento Mensal (Último Dia do Mês)"]
    F3 -->|"Meses 01 a 11"| F1
    F3 -->|"31/12/2027"| F4["Fase 4: Retrospectiva Anual 2027"]
```

---

## Stack Tecnológica

| Camada | Ferramenta / Padrão (`pyproject.toml` & CI) |
| :--- | :--- |
| **Linguagem** | Python `>=3.12` (apenas biblioteca padrão em runtime) |
| **Testes Automatizados** | `unittest` (`python -m unittest discover -s tests -v`) |
| **Linting & Qualidade** | `Ruff` (`target-version = "py312"`, regras `E`, `F`, `I`, `B`, `UP`) |
| **Integração Contínua** | GitHub Actions (`ubuntu-latest`, `actions/setup-python@v5`) |

---

## Estrutura do Projeto

```text
portfolio-2027-hub/
├── ROADMAP-2027.md                 # Matriz anual dos 12 projetos, histórico de fases e ADRs
├── AGENTS.md                       # Regras globais inegociáveis e protocolo diário (Fases 0 a 4)
├── pyproject.toml                  # Metadados Python 3.12+ e configuração do linter Ruff
├── scripts/
│   └── validate_hub.py             # CLI de validação estrutural de tabelas, invariantes e links
├── tests/
│   ├── __init__.py
│   └── test_validate_hub.py        # Testes unitários e de integração do validador
└── .github/workflows/
    └── ci.yml                      # Pipeline GitHub Actions (Ruff + Unittest + Schema Validation)
```

---

## Como Executar Localmente

### Pré-requisitos
- **Python 3.12+**
- **Ruff** (opcional para checagem local de lint: `pip install ruff`)

### Passo a passo

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/AlessandroMoreira19/portfolio-2027-hub.git
   cd portfolio-2027-hub
   ```

2. **Execute a suíte de testes unitários e de casos de borda:**
   ```bash
   python -m unittest discover -s tests -v
   ```

3. **Valide a integridade estrutural dos documentos do hub:**
   ```bash
   python scripts/validate_hub.py
   ```

4. **Execute o linter Ruff (mesma etapa do CI):**
   ```bash
   ruff check scripts tests
   ```

---

## Autor

Desenvolvido por **Alessandro Moreira**

- **Portfólio:** [alessandromoreira19.vercel.app](https://alessandromoreira19.vercel.app)
- **GitHub:** [@AlessandroMoreira19](https://github.com/AlessandroMoreira19)
