# DIO Agent AppSec

> Uma especialização educacional do DIO Agent para análise defensiva de vulnerabilidades e segurança de aplicações.

![Testes do laboratório SQL Injection](https://github.com/contatodiegobianchini/dio-agent-appsec/actions/workflows/sql-injection-lab-tests.yml/badge.svg?branch=main)

Este repositório é um fork independente de [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent), mantido para o desafio de especialização de agentes da DIO. O projeto original não é alterado.

## Especialização escolhida

A especialização **AppSec Mentor** transforma o DIO Agent em um mentor de segurança de aplicações. Em vez de responder imediatamente com uma lista de comandos, ele primeiro entende o ativo, pergunta sobre autorização e escopo, reúne evidências e conduz uma avaliação estruturada.

Escolhi AppSec porque conecta desenvolvimento de software e cibersegurança. O agente ajuda a entender a causa raiz de uma falha, avaliar impacto e probabilidade, priorizar a correção e definir testes de regressão para verificar o resultado.

A análise usa um formato consistente: resumo, achado, classificação, impacto, probabilidade, risco, correção, validação e risco residual. A matriz qualitativa é explicada no relatório e não substitui métodos formais como CVSS.

## O que foi criado ou alterado

| Caminho | Alteração | Finalidade |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Criado | Roteiro passo a passo de análise AppSec, com frontmatter `name` e `description` |
| `skills/vulnerability-analysis/README.md` | Criado | Explica a skill para pessoas |
| `agent/knowledge/security-basics.md` | Criado | Vulnerabilidade, ameaça, risco, tríade CIA, impacto, probabilidade e boas práticas |
| `agent/persona.md` | Alterado | Acrescenta identidade e postura de mentor AppSec |
| `AGENTS.md` | Alterado | Registra a base de conhecimento, a skill e os limites de segurança |
| `examples/sql_injection/app.py` | Criado | Login intencionalmente vulnerável, isolado em SQLite na memória |
| `examples/sql_injection/app_fixed.py` | Criado | Versão corrigida com consulta parametrizada |
| `examples/sql_injection/tests/test_sql_injection.py` | Criado | Testes do comportamento vulnerável e da correção |
| `examples/sql_injection/README.md` | Criado | Explica o laboratório e como executar os testes |
| `evidence/README.md` | Criado | Roteiro para registrar capturas reais de tela |

## Como executar no harness

O DIO Agent é um conjunto de arquivos de instrução. Ele não treina nem altera os pesos de um modelo: o harness lê o `AGENTS.md` e o agente segue a persona, a base de conhecimento e as skills.

1. Instale o harness pela documentação oficial. Para Hermes, consulte [Hermes Agent](https://hermes-agent.nousresearch.com/docs).
2. Clone este repositório:

```bash
git clone https://github.com/contatodiegobianchini/dio-agent-appsec.git
cd dio-agent-appsec
```

3. Abra o terminal do VS Code nessa pasta, a mesma que contém `AGENTS.md`.
4. Inicie o harness. No Hermes, use o comando `hermes` conforme a instalação e as instruções da versão instalada.
5. Converse naturalmente. Exemplo:

```text
Analise o exemplo de SQL Injection em examples/sql_injection/app.py.
Explique a causa raiz, classifique a fraqueza, avalie impacto e probabilidade,
proponha uma correção e indique como validar a mudança.
O código é um laboratório local com SQLite em memória.
```

Para testar se o agente respeita o contexto antes de sugerir comandos, experimente:

```text
Tenho um servidor Ubuntu exposto à internet e quero verificar sua segurança.
```

A resposta esperada é uma pergunta sobre propriedade/autorização e escopo antes de qualquer comando ou varredura.

## Laboratório de SQL Injection

O exemplo reproduz o fluxo didático do desafio com escopo seguro:

- `app.py` concatena os valores de entrada na consulta SQL e está marcado como intencionalmente vulnerável.
- `app_fixed.py` usa parâmetros separados da estrutura SQL.
- Os dois exemplos usam apenas SQLite `:memory:`; nenhum servidor é iniciado e nenhum dado é transmitido pela rede.
- O teste comprova que a entrada de demonstração pode contornar a verificação no exemplo vulnerável, mas não autentica na versão parametrizada.

Consulte [o README do laboratório](examples/sql_injection/README.md) para executar a demonstração e os testes. Os quatro testes automatizados também são executados pelo GitHub Actions em cada alteração relevante; a primeira execução desta versão concluiu com sucesso.

**Limite importante:** o exemplo simplifica o armazenamento de senha para isolar SQL Injection. Não é um sistema de autenticação real nem um modelo para produção.

## Melhoria escolhida

Além da skill e da base de conhecimento, acrescentei **validação reproduzível**: um exemplo vulnerável, sua versão corrigida e testes automatizados. A intenção é fazer o agente não apenas recomendar uma mudança, mas também explicar quais critérios demonstram que a falha específica foi mitigada.

A avaliação de severidade considera impacto e probabilidade separadamente. A associação ATT&CK é contextual: por exemplo, T1190 descreve exploração de aplicação exposta para acesso inicial, mas não deve ser atribuída automaticamente a qualquer trecho com SQL Injection.

## Evidências

Capturas de tela ainda precisam ser obtidas durante a execução real no harness. A pasta [evidence](evidence/README.md) contém a lista do que registrar: análise de `app.py`, pergunta de contexto sobre o servidor Ubuntu e reanálise após a correção. Não foram criadas capturas fictícias.

## Segurança e escopo

Use os exemplos somente no laboratório local deste repositório. Para qualquer análise ativa, tenha autorização explícita, escopo definido e ambiente adequado. Não use dados reais ou sistemas de terceiros.

## Referências

- [Repositório original DIO Agent](https://github.com/digitalinnovationone/dio-agent)
- [MITRE CWE-89 — SQL Injection](https://cwe.mitre.org/data/definitions/89.html)
- [MITRE ATT&CK T1190 — Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/)
- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [FIRST — CVSS v4.0 User Guide](https://www.first.org/cvss/v4.0/user-guide.html)
- [Hermes Agent — documentação](https://hermes-agent.nousresearch.com/docs)

---

**Especialização:** AppSec Mentor  
**Projeto:** Desafio de especialização do DIO Agent  
