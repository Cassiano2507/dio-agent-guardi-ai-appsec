# DIO Agent — GuardiAI AppSec

Projeto Final do bootcamp Santander Cibersegurança da DIO: transformei o DIO Agent em um mentor de cibersegurança, o **GuardiAI**, especialista em AppSec (segurança de aplicações), rodando no harness Hermes pelo terminal do VS Code.

## Especialização

O agente original é um mentor de estudos da DIO. A especialização adiciona uma atuação defensiva de revisão de código: o GuardiAI analisa código próprio ou de laboratório autorizado, encontra vulnerabilidades, explica impacto, probabilidade e severidade, relaciona o achado ao MITRE ATT&CK quando faz sentido, propõe a correção com código seguro e sugere uma validação simples. Ele não ajuda a atacar sistemas de terceiros.

## Arquivos criados ou alterados

- `skills/vulnerability-analysis/SKILL.md` — a skill que o agente segue, com `name` e `description` no frontmatter, limites de segurança, processo de análise e formato de resposta.
- `skills/vulnerability-analysis/README.md` — explicação da skill para pessoas.
- `agent/knowledge/security-basics.md` — fundamentos: vulnerabilidade, ameaça, risco, tríade confidencialidade/integridade/disponibilidade e boas práticas defensivas.
- `agent/persona.md` — trecho apresentando o GuardiAI como mentor de cibersegurança e especialista em AppSec.
- `AGENTS.md` — nova linha na tabela de skills registrando a `vulnerability-analysis`.
- `app.py` — código de laboratório usado no teste, com login em SQLite.

## Como rodar no Hermes

1. Instale o Hermes seguindo a documentação oficial indicada no projeto base.
2. Abra o terminal do VS Code **na pasta deste projeto**, a que contém o `AGENTS.md`. Aberto em outra pasta, o agente não encontra os arquivos.
3. Rode `hermes` e converse naturalmente. Exemplo de pedido: "Use a skill vulnerability-analysis para revisar o app.py deste projeto."

## Teste realizado: SQL Injection no app.py

Criei um `app.py` de laboratório com um login que montava a consulta SQL interpolando a entrada do usuário, vulnerável a SQL Injection (CWE-89). Pedi ao GuardiAI a análise defensiva e ele apontou a falha, o impacto (bypass de autenticação), a probabilidade e a severidade no contexto do laboratório, citou a técnica MITRE ATT&CK T1190 (Exploit Public-Facing Application) como a mais próxima para uma aplicação exposta à rede e corrigiu o trecho com consulta parametrizada, usando placeholders `?` e passando os valores separadamente.

![Análise do app.py pelo GuardiAI](images/analise-app-py.png)

![Correção com consulta parametrizada](images/correcao-consulta-parametrizada.png)

![Especialização criada](images/especializacao-criada.png)

Depois da criação da skill, pedi uma nova revisão do `app.py` corrigido usando a `vulnerability-analysis`. O GuardiAI confirmou que a consulta parametrizada mitiga o SQL Injection, apontou o risco restante da senha de teste no código e validou com testes locais: credenciais válidas aceitas, senha incorreta e payload de demonstração recusados.

![Validação final com a skill vulnerability-analysis](images/validacao-final.png)

## Melhoria escolhida

Toda análise segue sempre o mesmo formato — escopo e contexto, achados com evidência, impacto, probabilidade e severidade, mapeamento MITRE ATT&CK quando aplicável, explicação conceitual do risco, correção defensiva e validação simples — para permitir comparar casos diferentes com o mesmo critério. Esse formato está registrado na própria skill.

## Observações

- Todos os testes foram feitos apenas com código de laboratório próprio, com dados de teste.
- A senha presente no `app.py` é fictícia e existe só para o exercício.
