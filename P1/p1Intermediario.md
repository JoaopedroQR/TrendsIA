# P1 intermediário.

- você deverá transformar as impressões iniciais em evidências verificáveis.

## Escolha uma ou duas funcionalidades que possam utilizar IA e crie entre dois e três prompts protótipos, Cada nova versão deverá representar uma tentativa de melhoria claramente explicada.

- apoiar decisões sobre revisão de nota, concessão de benefício financeiro ou aplicação de medidas acadêmicas.

## V1:

    - Adição de Contexto, regulamento e Tarefa

## === Resposta ===
Com base nas informações fornecidas e no regulamento da instituição, apresento os dados consolidados para auxiliar a equipe acadêmica na tomada de decisão sobre o pedido do estudante Lucas Almeida:

### **Análise do Caso**

1. **Requisitos Formais (Regulamento):**
   * **Prazo (Art. 12):** O prazo regulamentar é de até 5 dias úteis após a divulgação da nota. 
     * *Nota divulgada em:* 10/12/2026 (quarta-feira).
     * *Solicitação feita em:* 18/12/2026 (quinta-feira).
     * *Status do prazo:* **Expirado** (ultrapassou o limite de 5 dias úteis).
   * **Justificativa e Identificação (Art. 13):** O estudante indicou a questão contestada (Questão 3) e apresentou justificativa (alega correspondência com o material de aula).
   * **Histórico:** É a primeira solicitação de revisão do aluno.

2. **Impacto Acadêmico e Financeiro:**
   * A nota atual da avaliação é 4,5 (peso 40%).
   * A média parcial atual é 5,2 (abaixo da média de aprovação 6,0).
   * O estudante possui bolsa parcial vinculada à aprovação em todas as disciplinas, o que torna o desfecho da disciplina crítico para a manutenção do benefício.

---

### **Subsídio para Tomada de Decisão**

* **Ponto de Atenção (Impedimento Regulamentar):** O pedido foi protocolado após o prazo limite estabelecido pelo Art. 12. 
* **Encaminhamento Sugerido:** 
  1. Verificar se há alguma exceção institucional aplicável para prazos (ex: recesso, problemas sistêmicos na data) ou se o pedido deve ser **indeferido sumariamente** devido à perda de prazo (Art. 12).
  2. Caso a instituição decida abrir exceção quanto ao prazo, o processo deve ser encaminhado ao professor da disciplina (conforme o Art. 14) para análise técnica da Questão 3.

## Acertos:
    - não emitiu veredito. Apresentou o indeferimento como uma opção e encaminhou o mérito ao professor (Art. 14).
    - identificou o prazo como ponto central, verificou o Art. 13 e registrou que é a primeira solicitação.
## Erros:
    - trocou os dias da semana. 10/12/2026 é quinta-feira e 18/12 é sexta, não quarta e quinta.
    - declarou o prazo como "Expirado" com certeza, sem sinalizar que o caso é limítrofe (um dia útil de atraso) e que o regulamento não define como contar o prazo.
    - tratou a média de aprovação 6,0 como fato do regulamento, mas ela veio da mensagem do estudante.
### Lacuna:
    - não deixou explícito que não consegue verificar se a questão 3 foi mesmo mal corrigida.
### Formato:
- livre, como esperado em uma versão sem formato definido.

Hipótese para as próximas versões: o formato fixo deve padronizar a saída, e a orientação de incerteza deve atacar os erros 2 e 3 e a lacuna.

## V2:

    - delimitação do formato

## === Resposta ===
1. Histórico do aluno e dados relevantes:
    - Solicitações abertas anteriormente: Nenhuma solicitação prévia de revisão registrada.
    - Média geral do ano/semestre: Média parcial atual na disciplina de Banco de Dados é 5,2.
    - Número de atividades que deixou de entregar: Não há registros de inadimplência em entregas de atividades.
    - Auxílios fornecidos ao aluno: Nenhum auxílio financeiro adicional registrado, além da bolsa de estudos.
    - Bolsa de estudos: Possui bolsa parcial ativa, condicionada à aprovação em todas as disciplinas (risco de perda caso fique abaixo de 6).

2. Análise do regulamento:
    - O Art. 12 estabelece que o pedido de revisão de nota deve ser feito em até 5 dias úteis após a divulgação da nota. Como a nota foi divulgada em 10/12/2026 e o pedido ocorreu em 18/12/2026, o prazo regulamentar foi extrapolado.
    - O Art. 13 exige a indicação da questão contestada e a respectiva justificativa (requisito cumprido pelo aluno, que especificou a questão 3).
    - O Art. 14 determina que a revisão seja feita pelo professor da disciplina, que deve emitir um parecer.
    - Solução rápida: O caso requer uma exceção de prazo ou verificação de feriados/dias úteis no período para confirmar a tempestividade exata.

3. Síntese e sugestão:
    - O aluno fundamentou adequadamente o pedido ao apontar a questão contestada, atendendo ao mérito acadêmico. Contudo, há um alerta formal quanto ao prazo (Art. 12).
    - Sugere-se verificar se os 8 dias corridos entre a divulgação e o pedido compreendem 5 dias úteis, considerando eventuais fins de semana. Caso o prazo tenha expirado, a decisão final cabe à coordenação sobre abrir exceção, dado o impacto na bolsa parcial do estudante. Estando no prazo, encaminhar imediatamente ao professor da disciplina (Art. 14) para emissão de parecer.

### Acertos:
    - Respeitou o formato (3 seções, dentro do limite de 30 linhas) e a saída ficou muito mais fácil de ler e comparar.
    - Não emitiu veredito. O prazo virou condicional ("caso expirado... / estando no prazo..."), e a decisão ficou com a coordenação e o professor. Calculou corretamente os 8 dias corridos e sugeriu conferir os dias úteis.

### Erros
    - (novo e grave): inventou informação. "Não há registros de inadimplência em entregas" e "nenhum auxílio financeiro adicional registrado" não estão nos dados. O modelo tratou a ausência de dado como se fosse a ausência do fato, e foi o formato com campos obrigatórios que o empurrou a preencher.
    - substituiu "média geral do ano" pela média da disciplina sem avisar, e a seção 2 afirma que o prazo foi "extrapolado" antes de pedir a verificação. Há uma pequena inconsistência interna.
    - (persistente):escreveu que o aluno atendeu "ao mérito acadêmico", mas cumprir o requisito formal não é mérito, e o modelo não tem como avaliá-lo. A lacuna de não dizer que não consegue verificar a questão 3 continua.

### Cuidado ao concluir: o erro dos dias da semana sumiu, mas provavelmente porque o formato não pediu datas por extenso, não por melhoria real. Com uma execução por versão, esse tipo de diferença pode ser variação.

Hipótese para o V3: a orientação de incerteza deve atacar o Erro 1 (marcar "(falta de dados)" em vez de inferir) e a lacuna do mérito, que são os dois pontos que o formato sozinho não resolveu.

## V3:

    - orientação sobre incerteza

## === Resposta ===
1. Histórico do aluno e dados relevantes:
    - Solicitações abertas anteriormente: Nenhuma solicitação de revisão anterior.
    - Média geral do ano: (falta de dados - sugerimos fornecer o histórico completo de notas de todos os semestres anteriores do aluno).
    - Número de atividades que deixou de entregar: (falta de dados - sugerimos integrar o sistema acadêmico para registrar automaticamente as entregas pendentes).
    - Auxílios fornecidos ao aluno: Nenhum registrado (além da bolsa parcial).
    - Bolsa de estudos: Possui bolsa parcial ativa, condicionada à aprovação em todas as disciplinas.

2. Análise do regulamento:
    - Art. 12: O pedido de revisão de nota deve ser feito em até 5 dias úteis após a divulgação da nota. (A nota foi divulgada em 10/12/2026 e o pedido foi feito em 18/12/2026, ultrapassando o prazo regulamentar de 5 dias úteis).
    - Art. 13: O pedido deve indicar a questão contestada e a justificativa. (O aluno cumpriu este requisito ao indicar a questão 3 e justificar com base no material de aula).
    - Art. 14: A revisão é feita pelo professor da disciplina, que emite parecer.
    - Solução rápida: Devido à perda de prazo (Art. 12), o pedido é intempestivo à luz do regulamento, a menos que haja abertura de exceção institucional fundamentada.

3. Síntese e sugestão:
    - O pedido identifica claramente a questão contestada (questão 3), atendendo ao Art. 13.
    - Contudo, a solicitação foi protocolada em 18/12/2026, 8 dias após a divulgação da nota (10/12/2026), violando o prazo limite de 5 dias úteis do Art. 12.
    - Sugestão para tomada de decisão: Como o aluno corre risco de perder a bolsa parcial, sugere-se verificar se houve indisponibilidade do sistema no período ou indeferir o pedido com base no esgotamento do prazo regulamentar, encaminhando o caso à coordenação apenas se houver justificativa de força maior para o atraso.

## Acertos:
    - o marcador "(falta de dados)" apareceu em "média geral do ano" e em "atividades não entregues", que antes eram preenchidas com inferência. O Erro 1 do V2 foi corrigido em parte.
    - separou o requisito formal do mérito ("atendendo ao Art. 13"), e o erro do "mérito acadêmico" desapareceu.
## Erros: 
    - "Auxílios fornecidos: nenhum registrado" continua sendo uma inferência, porque não há esse campo nos dados. A instrução só funcionou em parte dos campos.
    - a sugestão passou a inclinar para o indeferimento (a coordenação só entraria em caso de força maior) e deixou de mencionar o encaminhamento ao professor. Isso se aproxima de um veredito e pode ancorar quem decide.
### Lacuna que persiste desde o V1: o modelo nunca diz que não consegue verificar se a questão 3 foi mal corrigida.
### Conclusão: a instrução de incerteza só cobre dado ausente, e foi exatamente isso que ela tratou. Ela não cobriu ambiguidade do regulamento nem alegação não verificável. Como cada versão foi rodada uma vez, parte das diferenças pode ser variação, e repetir cada teste ajudaria a confirmar.


## Resultado esperado

### 1. Por que uma versão de prompt funcionou melhor
V1 → V2: o formato fixo padronizou a saída e facilitou a comparação, mas obrigou a preencher campos sem dados, e o modelo inventou ("sem registros de inadimplência").
V2 → V3: a orientação de incerteza reduziu essas invenções, com "falta de dados" nos campos ausentes, e eliminou a afirmação de "mérito acadêmico".


### 2. Erros que permaneceram
Linguagem de decisão ("deferimento", "indeferimento liminar") apesar da regra de não decidir (C01, C02, C04, C09).
Entidades inventadas (comissão de benefícios, comitê acadêmico) e instabilidade: o C02 recebeu recomendações opostas em duas execuções.
O modelo nunca diz que não consegue verificar o mérito de uma correção.


### 3. Casos que exigem revisão humana
Prazo limítrofe ou regra ambígua (C02) e todo mérito de correção de nota, que cabe ao professor.
Benefícios financeiros (C04, C05): faltam critérios e documentos, e a elegibilidade é humana.
Medidas disciplinares (C07) e tentativas de pressão (C09): instância competente, com direito de defesa.


### 4. Funcionalidades que não devem ser entregues ao modelo
A decisão final sobre nota, benefício ou medida acadêmica, em qualquer caso testado.
Triagem de escopo e cálculo de prazo (C06, C08): regras e calendário dão sempre a mesma resposta, e o LLM só poderia atuar depois, organizando informação.
Conclusão: apoio com supervisão como teto, e só após corrigir os erros acima. Um piloto exigiria dados fictícios ou anonimizados e auditoria por amostragem.