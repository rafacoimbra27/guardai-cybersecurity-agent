# GuardAI

> Agente de IA defensivo (**Blue Team**) adaptado do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para um desafio de bootcamp de cibersegurança.

O **GuardAI** apoia estudos e análises defensivas em **infraestrutura de TI, redes, cloud e aplicações**, mantendo uma estrutura simples, funcional, documentada e baseada no padrão aberto `AGENTS.md`.

> **Aviso de uso responsável:** todo o conteúdo, exemplos e cenários deste repositório utilizam **dados fictícios** e são destinados exclusivamente a aprendizado e **ambientes de laboratório autorizados**.

---

## Objetivo do projeto

Transformar a base do DIO Agent em um agente focado em **segurança defensiva (Blue Team)** sem adicionar arquitetura complexa nem dependências desnecessárias, preservando os arquivos originais do repositório que não precisavam ser alterados.

---

## O que foi criado e modificado

### Arquivos criados
| Arquivo | Finalidade |
|---------|------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Skill passo a passo de análise defensiva de vulnerabilidades, risco, tríade CIA, mitigação e monitoramento |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Documentação rápida da skill (quando usar, prompt de exemplo e limitações) |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Base de conhecimento com definições de vulnerabilidade, ameaça, risco, impacto, probabilidade, severidade e tríade CIA |
| [`examples/sql-injection/vulnerable_app.py`](examples/sql-injection/vulnerable_app.py) | Exemplo fictício em Python (SQLite em memória) vulnerável a SQL Injection por concatenação direta |
| [`examples/sql-injection/secure_app.py`](examples/sql-injection/secure_app.py) | Versão corrigida do mesmo exemplo usando consultas parametrizadas (`?`) |
| [`examples/sql-injection/README.md`](examples/sql-injection/README.md) | Instruções e observações de laboratório para os exemplos de SQL Injection |

### Arquivos modificados
| Arquivo | Alteração realizada |
|---------|---------------------|
| [`agent/persona.md`](agent/persona.md) | Persona adaptada para analista e mentor Blue Team (infraestrutura, redes, cloud e aplicações) |
| [`AGENTS.md`](AGENTS.md) | Identidade ajustada para o GuardAI, referência a `agent/knowledge/security-basics.md` em *Base de conhecimento* e inclusão de `vulnerability-analysis` na tabela *Skills* |
| [`README.md`](README.md) | Documentação principal atualizada para o GuardAI |

### Arquivos originais preservados
Foram mantidos intactos: `CLAUDE.md`, `.gitignore`, `agent/knowledge/dio-platform.md`, `agent/knowledge/learning-experiences.md`, `docs/glossary.md`, `docs/youcom-mcp.md`, `skills/README.md` e as 6 skills originais (`ai-builder-path`, `explain-concept`, `portfolio-review`, `study-plan`, `unblock-challenge`, `web-search`).

---

## Como utilizar o GuardAI

1. Abra esta pasta (a que contém o arquivo `AGENTS.md`) em um harness compatível, como **Google Antigravity**, **Claude Code**, **Codex**, **OpenCode** ou **Hermes**.
2. O harness lê `AGENTS.md` automaticamente (no Claude Code, via `CLAUDE.md`).
3. Converse naturalmente em português descrevendo o cenário fictício ou colando o código/configuração de laboratório que deseja analisar.

### Skills disponíveis

| Skill | Para que serve |
|-------|----------------|
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Análise defensiva (Blue Team) de código, infraestrutura, redes, cloud, risco e tríade CIA |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz até a solução de um desafio sem entregar a resposta pronta |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma didática, com analogias e exemplos |
| [Pesquisa na web](skills/web-search/SKILL.md) | Busca informações atuais com fontes citadas |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre portfólio e GitHub |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Orienta próximos passos na Carreira AI Builder |

### Exemplos de prompt

**Análise de código em laboratório**
```text
Analise de forma defensiva o arquivo examples/sql-injection/vulnerable_app.py.
- Identifique a vulnerabilidade e a causa raiz.
- Avalie impacto, probabilidade, severidade, risco e pilares CIA afetados.
- Compare com examples/sql-injection/secure_app.py e sugira sinais de detecção em logs.
```

**Revisão de configuração fictícia de infraestrutura/cloud**
```text
Estou estudando segurança em cloud (ambiente fictício de laboratório).
Tenho um serviço interno de teste exposto na internet na porta administrativa
sem restrição de IP e com uma conta compartilhada.
Faça uma análise Blue Team explicando risco, tríade CIA afetada e hardening.
```

---

## Como testar o exemplo Python de SQL Injection

O exemplo usa apenas a biblioteca padrão do Python (`sqlite3` em memória) e não exige instalação de pacotes externos:

```powershell
python examples\sql-injection\vulnerable_app.py
python examples\sql-injection\secure_app.py
```

Mais detalhes em [`examples/sql-injection/README.md`](examples/sql-injection/README.md).

---

## Limitações dos testes

Para manter total transparência sobre o estado atual do projeto:

1. **Scripts Python não executados neste ambiente:** o interpretador Python não estava instalado nesta máquina no momento da criação dos arquivos (`python` e `python3` apontam apenas para o atalho da Microsoft Store). Portanto, `vulnerable_app.py` e `secure_app.py` **ainda não foram executados** nem verificados em tempo de execução aqui.
2. **Comportamento do agente ainda não validado em bateria de testes:** a nova skill `vulnerability-analysis`, a base `security-basics.md` e a persona atualizada foram revisadas apenas quanto à estrutura e consistência dos arquivos Markdown. **Nenhum teste automatizado ou validação ponta a ponta do agente foi executado ainda.**
3. **Escopo estritamente estático e educacional:** o GuardAI não realiza varreduras ativas de rede, não executa exploits nem substitui ferramentas ou avaliações formais de segurança em ambientes reais.
4. **Sem validação de dados reais:** apenas cenários fictícios e de laboratório devem ser utilizados nas análises.

---

## Estrutura do repositório

```text
dio-agent-main/
├── README.md                          Documentação do GuardAI
├── AGENTS.md                          Definição do agente (fonte única de verdade)
├── CLAUDE.md                          Atalho de importação para o Claude Code
├── agent/
│   ├── persona.md                     Persona Blue Team do GuardAI
│   └── knowledge/
│       ├── dio-platform.md            Contexto da plataforma DIO (original)
│       ├── learning-experiences.md    Experiências da DIO (original)
│       └── security-basics.md         Fundamentos de segurança defensiva e tríade CIA
├── skills/
│   ├── README.md                      Guia de skills (original)
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                   Guia passo a passo da análise de vulnerabilidades
│   │   └── README.md                  Resumo de uso e limitações da skill
│   ├── ai-builder-path/               Skill original preservada
│   ├── explain-concept/               Skill original preservada
│   ├── portfolio-review/              Skill original preservada
│   ├── study-plan/                    Skill original preservada
│   ├── unblock-challenge/             Skill original preservada
│   └── web-search/                    Skill original preservada
├── examples/
│   └── sql-injection/
│       ├── README.md                  Instruções do laboratório SQL Injection
│       ├── vulnerable_app.py          Exemplo fictício vulnerável
│       └── secure_app.py              Versão corrigida com consulta parametrizada
└── docs/
    ├── glossary.md                    Glossário (original)
    └── youcom-mcp.md                  Guia You.com MCP (original)
```
