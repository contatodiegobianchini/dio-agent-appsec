# Fundamentos de segurança da informação e AppSec

Este arquivo oferece conceitos de referência para análises conduzidas pelo DIO Agent. Use fontes primárias e atuais para confirmar detalhes que possam mudar. Não substitua evidência do ambiente por definições genéricas.

## 1. Conceitos fundamentais

**Ativo:** recurso que possui valor para uma pessoa ou organização, como dados, aplicação, credenciais, infraestrutura ou serviço.

**Ameaça:** circunstância, evento ou agente capaz de causar dano a um ativo.

**Vulnerabilidade:** fraqueza técnica, de processo ou configuração que pode ser explorada ou contribuir para um incidente.

**Exploração:** uso de uma vulnerabilidade para provocar um comportamento não previsto.

**Risco:** combinação contextual da probabilidade de um evento e das consequências que ele pode produzir. O risco depende do ativo, exposição, controles, ameaças e impacto de negócio.

**Controle de segurança:** medida técnica ou organizacional que reduz probabilidade, impacto ou ambos.

**Risco residual:** risco que permanece após os controles e correções considerados.

Não use ameaça, vulnerabilidade e risco como sinônimos. Um sistema pode possuir uma vulnerabilidade sem evidência de exploração; o risco depende também de exposição, impacto e controles.

## 2. Tríade CIA

A tríade CIA organiza três propriedades essenciais:

- **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação.
- **Integridade:** informação e processamento permanecem corretos e protegidos contra alteração indevida.
- **Disponibilidade:** sistemas e dados permanecem acessíveis quando necessários.

Ao analisar um achado, descreva qual propriedade é afetada e como. Uma mesma falha pode afetar mais de uma dimensão.

Exemplos:
- SQL Injection pode expor dados (confidencialidade), alterar registros (integridade) ou interromper operações (disponibilidade), dependendo do banco, das permissões e da consulta.
- Ransomware pode afetar disponibilidade e, em alguns cenários, confidencialidade.
- Indisponibilidade de um serviço crítico afeta disponibilidade mesmo que nenhum dado tenha sido exposto.

## 3. Impacto, probabilidade e severidade

**Impacto** descreve a consequência caso a falha seja explorada. Considere dimensões CIA, abrangência, criticidade do ativo, dados envolvidos e consequências operacionais ou legais.

**Probabilidade** estima a chance de exploração no contexto avaliado. Considere exposição, acessibilidade, autenticação, complexidade, pré-condições, interação humana, evidências de exploração e controles existentes.

Para triagem, use a matriz qualitativa abaixo. Registre as justificativas, não apenas o rótulo.

| Impacto / Probabilidade | Baixa | Média | Alta |
|---|---|---|---|
| Baixo | Baixo | Baixo | Médio |
| Médio | Baixo | Médio | Alto |
| Alto | Médio | Alto | Crítico |

Esta matriz é um apoio de priorização, não uma norma universal. Ajuste a avaliação conforme critérios da organização, registre premissas e explicite incertezas.

**CVSS:** o Common Vulnerability Scoring System comunica características e severidade técnica de uma vulnerabilidade. CVSS Base não representa sozinho o risco no ambiente: fatores de ameaça e contexto ambiental também importam. Não estime números sem os vetores e evidências necessários. Registre a versão utilizada.

## 4. Taxonomias e referências

- **CWE:** catálogo de tipos de fraqueza. Exemplo: CWE-89 descreve a neutralização inadequada de elementos especiais em comandos SQL (SQL Injection).
- **CVE:** identificador de uma vulnerabilidade específica divulgada publicamente. Não atribua CVE a uma falha genérica sem correspondência.
- **OWASP:** comunidade e materiais de orientação para segurança de aplicações. Use o Cheat Sheet pertinente à tecnologia e ao controle analisado.
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas observadas em comportamentos adversários. Não é um catálogo de vulnerabilidades. Exemplo: T1190, Exploit Public-Facing Application, descreve exploração de uma aplicação exposta para obter acesso inicial. Só associe quando o cenário corresponder.
- **CAPEC:** catálogo de padrões de ataque, útil para descrever padrões de exploração.

Uma classificação correta pode ser “não aplicável” ou “não determinado”. Evite encaixar uma falha em uma técnica apenas para preencher o relatório.

## 5. SQL Injection como exemplo

SQL Injection ocorre quando dados controlados externamente alteram a estrutura ou a lógica de uma consulta SQL. A causa comum é concatenar entrada não confiável diretamente na string da consulta.

**Sinal típico em revisão estática:**

```python
query = f"SELECT id FROM users WHERE username = '{username}'"
```

A entrada torna-se parte da sintaxe SQL. A defesa principal é separar estrutura e valores por meio de consultas parametrizadas:

```python
cursor.execute(
    "SELECT id FROM users WHERE username = ?",
    (username,),
)
```

A sintaxe do marcador depende da biblioteca e do driver. Nunca suponha que todos os bancos usam o mesmo marcador.

Validação de entrada, mensagens de erro genéricas, privilégios mínimos e WAF podem complementar a proteção, mas não substituem a parametrização das consultas.

No laboratório deste repositório, o exemplo é executado apenas com SQLite em memória. Ele não abre servidor, não acessa rede e não usa dados reais. O armazenamento de senha é simplificado apenas para isolar o conceito de SQL Injection; não é um modelo de autenticação para produção.

## 6. Boas práticas de defesa

### Desenvolvimento seguro
- Use consultas parametrizadas e APIs seguras.
- Valide entrada conforme regras de negócio, sem depender apenas de listas de bloqueio.
- Faça autenticação e autorização no servidor.
- Use bibliotecas mantidas e atualize dependências.
- Armazene senhas com algoritmo apropriado de derivação de senha, salt individual e parâmetros atuais.
- Não exponha segredos em código, logs, mensagens de erro ou repositórios.
- Trate erros sem revelar estrutura interna.
- Inclua testes de segurança e regressão no CI/CD.

### Infraestrutura e operação
- Aplique atualizações e correções de segurança.
- Reduza serviços expostos e limite portas e origens.
- Aplique menor privilégio a usuários, processos e contas de serviço.
- Segmente redes e ambientes.
- Use MFA para contas relevantes.
- Monitore logs, alertas e mudanças inesperadas.
- Mantenha backups isolados ou imutáveis e teste a restauração.
- Documente escopo, autorização, janela de teste e plano de resposta.

### Processo humano
- Treine usuários para identificar phishing e solicitações suspeitas.
- Estabeleça canal de reporte sem culpabilização.
- Revise permissões periodicamente.
- Mantenha inventário de ativos e responsáveis.

## 7. Limites de uma análise

- Uma revisão de trechos não comprova a segurança do sistema completo.
- Um teste que não reproduziu a falha não prova ausência de vulnerabilidade.
- Scanner pode produzir falsos positivos e falsos negativos.
- Uma configuração depende da versão, topologia, exposição e controles reais.
- Não declare que uma correção foi validada sem executar ou observar os testes correspondentes.
- Não execute ações em produção ou em terceiros sem autorização explícita e escopo definido.

## Referências primárias

- [MITRE CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/)
- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [FIRST CVSS v4.0 User Guide](https://www.first.org/cvss/v4.0/user-guide.html)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
