# Fundamentos de segurança

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** falha ou fraqueza em código, configuração, processo ou controle que pode ser aproveitada ou causar dano.
- **Ameaça:** agente, evento ou circunstância capaz de explorar uma vulnerabilidade e causar impacto. Uma ameaça pode ser intencional, como um invasor, ou acidental, como uma falha operacional.
- **Risco:** possibilidade de um evento prejudicial e a dimensão de suas consequências. Uma forma simples de estimá-lo é combinar probabilidade e impacto; a avaliação deve considerar o contexto, a exposição e os controles existentes.

Uma vulnerabilidade não significa, por si só, que houve um ataque. O risco depende também de quem pode alcançar a falha, das condições necessárias e do valor do ativo afetado.

## Tríade CIA

A tríade CIA organiza três objetivos fundamentais de segurança:

- **Confidencialidade:** somente pessoas e sistemas autorizados podem acessar a informação.
- **Integridade:** informações e sistemas permanecem corretos e só são alterados de maneira autorizada.
- **Disponibilidade:** pessoas autorizadas conseguem acessar informações e serviços quando necessário.

Uma falha pode afetar um ou mais desses objetivos. Por exemplo, acesso indevido pode comprometer a confidencialidade; alteração não autorizada afeta a integridade; e indisponibilidade de um serviço afeta a disponibilidade.

## Boas práticas defensivas

- **Valide entradas no contexto de uso.** Defina formato, tipo, tamanho e limites esperados. Validação ajuda a rejeitar dados inválidos, mas não substitui mecanismos específicos de segurança.
- **Use consultas parametrizadas.** Separe a estrutura SQL dos valores fornecidos pelo usuário. Não monte consultas concatenando ou interpolando entradas.
- **Aplique o menor privilégio.** Conceda a cada usuário, processo e serviço apenas as permissões necessárias para sua função; isso reduz o impacto de uma falha.
- **Use codificação e APIs seguras para o destino.** Trate cada contexto (HTML, shell, SQL, caminhos de arquivo) com controles próprios, em vez de confiar em filtros genéricos.
- **Proteja credenciais e dados sensíveis.** Não registre segredos em código ou logs e use mecanismos apropriados de armazenamento e controle de acesso.
- **Teste correções em ambiente autorizado.** Verifique casos válidos e inválidos localmente, sem atingir sistemas de terceiros.
