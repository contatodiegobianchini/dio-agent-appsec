# Laboratório local: SQL Injection

Este exercício demonstra uma falha de SQL Injection e a mitigação por consultas parametrizadas. Tudo roda em SQLite `:memory:`: nenhum servidor é iniciado, nenhum arquivo de banco é criado e nenhuma conexão de rede é aberta.

## Arquivos

- `app.py`: implementação intencionalmente vulnerável. A entrada é concatenada diretamente à consulta.
- `app_fixed.py`: implementação corrigida. Os valores são passados separadamente usando parâmetros.
- `tests/test_sql_injection.py`: quatro testes para comparar o comportamento.

## Requisitos

Python 3.10 ou superior. Não são necessárias dependências externas: o exemplo utiliza apenas a biblioteca padrão.

## Executar a demonstração

No terminal, a partir da raiz do repositório:

```bash
cd examples/sql_injection
python app.py
python app_fixed.py
```

O exemplo vulnerável demonstra o login legítimo e uma entrada manipulada. A versão corrigida deve aceitar o login legítimo e rejeitar a mesma entrada manipulada.

## Executar os testes

Ainda dentro de `examples/sql_injection`:

```bash
python -m unittest discover -s tests -v
```

Resultado esperado: quatro testes aprovados. Os testes não precisam de conta, servidor, banco externo ou acesso à internet.

## O que observar

O problema está na concatenação de dados controlados pelo usuário à estrutura SQL. A correção usa placeholders `?` do SQLite e entrega os valores em uma tupla separada. Assim, o conteúdo de entrada é tratado como dado, não como parte da instrução SQL.

Classificação principal: **CWE-89 — SQL Injection**.

Não associe automaticamente o trecho à técnica **MITRE ATT&CK T1190**. Essa técnica descreve exploração de uma aplicação exposta publicamente para obter acesso inicial; o código vulnerável isolado demonstra uma fraqueza, não a exploração de um serviço exposto.

## Limitações

A senha está armazenada em texto simples apenas para isolar o assunto SQL Injection. Esse desenho não é adequado para autenticação real. Um sistema de produção precisa armazenar senhas com algoritmo apropriado de derivação, salt individual, parâmetros robustos e controles adicionais.

Use somente este laboratório ou outro ambiente próprio e autorizado.
