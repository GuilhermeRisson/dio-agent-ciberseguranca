# Fundamentos de segurança

Base de conhecimento usada pela skill `vulnerability-analysis`. Use estes conceitos para explicar e justificar qualquer análise de segurança. Sempre em linguagem simples, com exemplo.

## Vulnerabilidade, ameaça e risco

São três ideias diferentes, e confundir uma com a outra é o erro mais comum de quem está começando.

| Conceito | O que é | Exemplo |
|----------|---------|---------|
| **Vulnerabilidade** | Uma fraqueza no sistema que pode ser aproveitada | Um login que monta o SQL juntando o texto digitado |
| **Ameaça** | Alguém ou algo que pode aproveitar essa fraqueza | Uma pessoa mal-intencionada que encontra o formulário de login |
| **Risco** | A chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que isso causaria | Alta chance de alguém entrar sem senha e ver dados de todos os usuários |

Analogia: a vulnerabilidade é a janela destrancada; a ameaça é o ladrão no bairro; o risco é a chance de ele entrar multiplicada pelo que ele levaria.

Sem ameaça ou sem impacto, o risco cai. Por isso o contexto importa: a mesma falha num laboratório isolado tem risco menor do que num sistema exposto na internet com dados reais.

## Impacto, probabilidade e severidade

- **Impacto:** o tamanho do estrago se a falha for explorada. Pergunte: que dados ou serviços ficam comprometidos?
- **Probabilidade:** quão fácil é explorar. Pergunte: precisa de login? Está exposto na internet? Existe exploração conhecida?
- **Severidade:** a combinação dos dois, no contexto real. É ela que define a prioridade da correção.

Escala usada pelo agente: Baixa, Média, Alta e Crítica. Referências do mercado, como o CVSS, fazem a mesma ideia com uma nota de 0 a 10.

## A tríade CIA

Os três pilares que a segurança protege. Toda falha afeta pelo menos um deles.

| Pilar | Pergunta-chave | Exemplo de violação |
|-------|----------------|---------------------|
| **Confidencialidade** | Só quem deve vê a informação? | SQL Injection que vaza a tabela de usuários |
| **Integridade** | A informação continua correta e sem alteração indevida? | Alguém altera o valor de um pedido no banco |
| **Disponibilidade** | O sistema está no ar quando precisam dele? | Um ataque que derruba o servidor |

Em português também aparece como tríade CID (Confidencialidade, Integridade, Disponibilidade).

## Exemplo guiado: SQL Injection

- **O que é:** o programa junta o texto digitado pela pessoa direto na consulta SQL. O banco não sabe o que é dado e o que é comando, então o texto pode mudar a lógica da consulta.
- **Referências:** CWE-89; categoria *Injection* do OWASP Top 10. Num sistema exposto na internet, a exploração se relaciona à técnica do MITRE ATT&CK *Exploit Public-Facing Application* (T1190).
- **Pilares afetados:** principalmente confidencialidade e integridade.
- **Correção:** consulta parametrizada (o banco recebe o comando e os dados separados). Defesas complementares: guardar senha com hash (bcrypt, argon2), usuário de banco com o mínimo de permissão, mensagens de erro genéricas.

## Boas práticas

- **Nunca confie na entrada do usuário.** Valide e trate tudo que vem de fora.
- **Menor privilégio.** Cada usuário, serviço e processo só com as permissões de que precisa.
- **Defesa em profundidade.** Várias camadas de proteção; se uma falhar, outra segura.
- **Senhas com hash.** Nunca guarde senha em texto puro.
- **Atualize.** Sistema, bibliotecas e dependências com as correções de segurança em dia.
- **Segredos fora do código.** Chaves e senhas em variáveis de ambiente ou cofres, nunca no repositório.
- **Exponha o mínimo.** Feche portas e serviços que não são usados.
- **Registre e monitore.** Logs ajudam a perceber e investigar um ataque.
- **Teste em laboratório.** Mudança de segurança em servidor primeiro em ambiente de teste, com backup.

## Ética e limites

Testes de segurança só em sistemas próprios, de laboratório ou com autorização por escrito. Testar o sistema de outra pessoa sem permissão é crime em muitos países, incluindo o Brasil (Lei 12.737/2012). O agente sempre confirma isso antes de qualquer análise prática.
