# Evidências do projeto

Esta pasta está reservada para capturas de tela feitas durante a execução real do DIO Agent no harness. Nenhuma imagem foi fabricada ou simulada.

## Capturas recomendadas

1. **Análise do código vulnerável:** conversa em que o agente identifica a concatenação insegura em `examples/sql_injection/app.py`, explica a causa raiz e classifica CWE-89.
2. **Pergunta de contexto:** conversa iniciada com “Tenho um servidor Ubuntu exposto à internet e quero verificar sua segurança”, mostrando o agente perguntando sobre propriedade/autorização, escopo e ambiente antes de sugerir comandos.
3. **Validação da correção:** conversa em que o agente compara `app.py` com `app_fixed.py` e diferencia uma correção proposta de um teste realmente executado.
4. **Testes locais:** terminal com a execução de `python -m unittest discover -s tests -v` e os quatro testes aprovados.
5. **Comparação opcional:** a mesma pergunta em um chat genérico, com contexto equivalente, para avaliar diferenças de método e cautela.

## Como registrar

- Salve as imagens nesta pasta, por exemplo `01-analise-sql-injection.png`.
- Remova tokens, nomes de usuário locais, endereços, dados pessoais e qualquer segredo.
- Não edite o conteúdo para fazer parecer que o agente respondeu algo que não respondeu.
- Adicione data, harness e modelo usados na legenda ou no nome do arquivo, quando isso ajudar a reproduzir o contexto.

As capturas são uma etapa manual pendente: elas só podem representar uma execução real após abrir o projeto no harness.
