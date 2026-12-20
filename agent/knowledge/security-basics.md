# Fundamentos de Segurança Defensiva (Blue Team)

Base de conhecimento do **GuardAI** com os conceitos essenciais usados na análise de vulnerabilidades de infraestrutura de TI, redes, cloud e aplicações.

> Todos os exemplos deste documento são fictícios e voltados exclusivamente para aprendizado e ambientes de laboratório autorizados.

---

## Vulnerabilidade

Uma **vulnerabilidade** é uma falha, fraqueza ou configuração inadequada em um ativo (sistema, rede, serviço em cloud, aplicação ou processo) que pode ser explorada de forma indevida.

Exemplos fictícios:
- **Aplicação:** consulta SQL montada com concatenação direta de entrada do usuário (SQL Injection).
- **Infraestrutura / Rede:** serviço administrativo exposto diretamente para a internet sem necessidade.
- **Cloud:** bucket de armazenamento fictício configurado com leitura pública por engano.

---

## Ameaça

Uma **ameaça** é qualquer evento, agente ou circunstância com potencial de causar dano a um ativo ao explorar uma vulnerabilidade ou interromper um serviço.

Exemplos fictícios:
- Um atacante externo tentando extrair registros de um banco de dados de laboratório exposto.
- Um erro operacional interno que apaga ou sobrescreve regras de firewall.
- Um malware de indisponibilidade (como ransomware em um cenário simulado) que criptografa servidores de arquivos sem backup testado.

---

## Risco

**Risco** é a combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao negócio, aos usuários ou à operação.

De forma simplificada:

```text
Risco = Probabilidade × Impacto
```

Nem toda vulnerabilidade gera o mesmo risco. Uma falha crítica em um servidor isolado, sem acesso externo e sem dados sensíveis, costuma representar risco menor do que uma falha média em um serviço exposto diretamente na internet.

---

## Impacto

**Impacto** mede a gravidade das consequências caso a ameaça se concretize.

Dimensões comuns para avaliar o impacto:
- **Técnica:** exposição de dados, alteração indevida de registros ou parada de serviços.
- **Operacional:** indisponibilidade de sistemas internos, perda de produtividade ou atraso na recuperação.
- **Negócio / Conformidade:** danos à reputação ou descumprimento de políticas internas e requisitos regulatórios.

Escala qualitativa simples (uso didático):
- **Baixo:** efeito localizado, sem exposição de dados sensíveis e com fácil recuperação.
- **Médio:** degradação parcial do serviço ou exposição limitada de informações internas.
- **Alto:** indisponibilidade relevante ou comprometimento significativo de dados e credenciais.
- **Crítico:** comprometimento amplo da operação, vazamento grave de dados ou perda de controle administrativo.

---

## Probabilidade

**Probabilidade** estima o quão provável é que uma vulnerabilidade seja explorada no cenário analisado.

Fatores que aumentam a probabilidade:
- Ativo exposto na internet ou acessível a muitos usuários.
- Ausência de autenticação, MFA ou segmentação de rede.
- Falha simples de acionar, sem necessidade de privilégios prévios.
- Histórico ou evidência fictícia de tentativas em logs.

Fatores que reduzem a probabilidade:
- Serviço restrito a uma rede interna ou VPN.
- Controles compensatórios ativos (WAF, firewall, menor privilégio, monitoramento).
- Necessidade de acesso físico ou administrativo já comprometido.

Escala qualitativa simples: **Baixa**, **Média** ou **Alta**.

---

## Severidade

**Severidade** é a classificação técnica/operacional atribuída a um achado para orientar a **priorização da correção** pelo Blue Team.

Enquanto a vulnerabilidade descreve *qual é a falha*, a severidade ajuda a responder *em que ordem devemos agir*.

Níveis usuais:
- **Crítica:** correção imediata; risco elevado de comprometimento severo ou parada crítica.
- **Alta:** prioridade alta; impacto e/ou probabilidade significativos.
- **Média:** correção planejada em curto/médio prazo; depende de contexto ou apresenta controles parciais.
- **Baixa / Informativa:** baixo impacto isolado; ponto de melhoria contínua ou endurecimento (*hardening*).

> Referência prática: em ambientes reais, equipes costumam combinar frameworks de mercado (como CVSS para severidade técnica) com o contexto do ambiente (exposição, criticidade do ativo e controles existentes) para definir o risco real.

---

## Princípios da Tríade CIA

A tríade **CIA** (em português, **CID**: Confidencialidade, Integridade e Disponibilidade) resume os três pilares da segurança da informação. Toda análise defensiva deve avaliar quais pilares podem ser afetados.

### 1. Confidencialidade
Garante que a informação seja acessada apenas por pessoas, sistemas ou serviços autorizados.

- **Exemplos de controle:** autenticação forte, MFA, controle de acesso baseado em menor privilégio, criptografia em trânsito (TLS) e em repouso.
- **Exemplo de quebra (fictício):** uma consulta vulnerável a SQL Injection retorna registros de outros usuários do banco de laboratório.

### 2. Integridade
Garante que dados, configurações e sistemas não sejam alterados ou excluídos de forma indevida, permanecendo confiáveis e consistentes.

- **Exemplos de controle:** consultas parametrizadas, validação de entrada, hashes/assinaturas digitais, controle de versão e trilha de auditoria.
- **Exemplo de quebra (fictício):** uma regra de firewall ou um registro financeiro de teste é modificado sem autorização nem registro em log.

### 3. Disponibilidade
Garante que sistemas, redes e dados estejam acessíveis e operacionais quando usuários autorizados precisarem.

- **Exemplos de controle:** redundância, balanceamento de carga, backups testados, monitoramento, limites de taxa (*rate limiting*) e plano de resposta a incidentes.
- **Exemplo de quebra (fictício):** uma falha de configuração de rede ou saturação de recursos derruba o portal interno de laboratório.

---

## Resumo rápido para triagem Blue Team

Ao registrar um achado com o GuardAI, conecte os conceitos nesta ordem:

1. **Qual é a vulnerabilidade?** (causa raiz técnica ou de configuração)
2. **Qual é a ameaça associada?** (como pode ser explorada ou desencadeada)
3. **Quais pilares CIA são afetados?** (Confidencialidade, Integridade e/ou Disponibilidade)
4. **Qual é o impacto e a probabilidade?** (considerando o contexto de exposição)
5. **Qual é a severidade e o risco resultante?** (justificando a prioridade)
6. **Como mitigar e monitorar?** (correção definitiva, controles compensatórios e detecção em logs)
