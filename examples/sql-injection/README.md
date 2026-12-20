# Exemplo de Laboratório: SQL Injection em Python

Comparação didática entre uma consulta SQL vulnerável (concatenação direta de strings) e uma versão corrigida usando **consultas parametrizadas**, com banco **SQLite em memória** e **dados exclusivamente fictícios**.

> **Aviso:** use apenas em ambiente de laboratório isolado. Nunca aplique o padrão de `vulnerable_app.py` em sistemas reais.

## Arquivos

- `vulnerable_app.py`: monta a consulta usando f-string (`WHERE username = '{username}'`), permitindo que a entrada `' OR '1'='1` altere a lógica SQL em um teste local.
- `secure_app.py`: usa o placeholder `?` (`cursor.execute(query, (username,))`), fazendo o driver do SQLite tratar a entrada exclusivamente como texto literal.

## Como executar localmente

Requer Python 3 instalado (não utiliza bibliotecas externas, apenas o módulo padrão `sqlite3`).

```powershell
python examples\sql-injection\vulnerable_app.py
python examples\sql-injection\secure_app.py
```

## Resultado esperado (comportamento teórico)

- Em `vulnerable_app.py`, a entrada `' OR '1'='1` altera a condição `WHERE` para sempre verdadeira e tende a retornar todos os registros fictícios da tabela.
- Em `secure_app.py`, a mesma entrada é comparada literalmente com a coluna `username` e tende a retornar uma lista vazia `[]`.

## Estado de execução neste ambiente

Estes scripts **não foram executados** durante a criação do projeto porque o interpretador Python não estava instalado neste ambiente no momento da implementação. Execute-os em sua máquina de laboratório antes de registrar evidências de teste.
