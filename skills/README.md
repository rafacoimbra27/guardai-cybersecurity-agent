# Skills do GuardAI

## O que é uma skill

Uma **skill** é um guia passo a passo que orienta o agente na execução de uma tarefa específica. Em vez de deixar o agente improvisar, a skill fornece um processo estruturado para seguir.

Cada skill fica em uma pasta própria, contendo um arquivo `SKILL.md`, seguindo o padrão aberto de skills para agentes. O que permite ao GuardAI identificar e utilizar uma skill é o registro correspondente no `AGENTS.md`.

## Como o agente usa as skills

O usuário não precisa chamar uma skill diretamente. Basta conversar de forma natural. O agente identifica a necessidade apresentada e aplica a skill adequada conforme as instruções e os critérios definidos.

Por exemplo, quando o usuário solicita uma análise de vulnerabilidade, o GuardAI pode utilizar a skill `vulnerability-analysis` para orientar a identificação da falha, avaliar possíveis riscos e apresentar recomendações de mitigação.

A lista de skills disponíveis e as orientações sobre quando utilizá-las ficam na seção **Skills** do [`AGENTS.md`](../AGENTS.md).

## Como criar uma nova skill

1. Crie uma pasta dentro de `skills/` com um nome curto em inglês (ex.: `vulnerability-analysis`).
2. Adicione um arquivo `SKILL.md` com o cabeçalho (`name`, igual ao nome da pasta, e `description`, que define quando utilizar a skill) e o processo passo a passo. Utilize as skills existentes como referência.
3. Registre a nova skill na tabela da seção **Skills** do `AGENTS.md`, para que o agente saiba quando utilizá-la.
4. Atualize a documentação principal do projeto, quando necessário, para apresentar a nova funcionalidade.

Mantenha as skills curtas e objetivas. Como o conteúdo é consultado pelo agente durante sua utilização, instruções claras e diretas ajudam a evitar informações desnecessárias e o consumo excessivo de tokens.
