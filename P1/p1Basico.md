# P1 básico

## uma funcionalidade aparentemente adequada a um LLM;
- produzir um rascunho de resposta; (geração de texto e interpretação de linguagem)

### Qual é a entrada?
- Mensagens de estudantes já classificadas, cuja resposta não tem caráter crítico ou invasivo, ou seja, sem análise de dados pessoais e financeiros;
- Categoria;
- Texto prévio de referência para a IA.
### Qual resultado é esperado?
- Um rascunho pré pronto respondendo a dúvida do solicitante. 
### Um LLM é adequado para essa tarefa?
- Sim, tendo em vista que, mediante a quantidade enorme de diferentes dúvidas enviadas, os contextos podem ser diferentes e o LLM pode nos ajudar direcionando a mensagem a nececssidade específica da pessoa que mandou a mensagem.
### Que erros o modelo poderia cometer?
- Alucinar na resposta e enviar alguma palavra errada ou contexto errado, não compreender a forma de escrever do estudante;
- Aprovação de textos aparentemente perfeitos, mas com informações faltantes ou incorretas.
### Qual seria o impacto desses erros?
- O rascunho não serviria para que um humano pudesse revisá-lo, teria que ser escrito a resposta do 0;
- Perdas financeiras e atraso em entregas.
### Existe alternativa mais simples?
- Escrever respostas padrões pré prontas é uma opção, porém não forneceria o nível de detalhamento da LLM.
- Modelo fixo, mas com campos preenchidos pela IA.
### Seria necessária revisão humana?
- Sim, após a escrita.

## uma funcionalidade que possa ser resolvida de forma mais simples;
- classificar mensagens por assunto; (aplicação de regra)

### Qual é a entrada?
- Mensagens dos usuários
### Qual resultado é esperado?
- A resposta seria uma tag, basicamente uma classificação do conteúdo contido na mensagem
### Um LLM é adequado para essa tarefa?
- Pode ser feito com um LLM, porém temos algoritmos que já fazem essa distinção de maneira ágil e precisa
### Que erros o modelo poderia cometer?
- Classificar erroneamente a mensagem, por conta de compreenção imprecisa,
### Qual seria o impacto desses erros?
- As respostas seriam enviadas para setores errados, sendo necessário retrabalho de classificação e envio.
### Existe alternativa mais simples?
-  Sim, algoritmos de detcção de palavras chaves.
### Seria necessária revisão humana?
- Acredito que é necessário a revisão humana, mas se a taxa de erro for pouca podemos correr o risco de um envio errado no meio de milhares de menssagens



## uma funcionalidade que envolva decisão de impacto relevante para o estudante.
- apoiar decisões sobre revisão de nota, concessão de benefício financeiro ou aplicação de medidas acadêmicas. (decisão e interpretação de linguagem)

### Qual é a entrada?
- Mensagens com informações sensíveis do usuário.
### Qual resultado é esperado?
- É esperado uma resposta baseada em dados reais que auxiliem na análise de um ser humano, funcionando como checagem e direcionamento da resposta humana 
### Um LLM é adequado para essa tarefa?
- Sim, porém precisa ser utilizada com bastante cuidado, tendo em vista a sensibilidade dos dados, e com treinamento adequado, tentando sempre mitigar o viés do LLM.
### Que erros o modelo poderia cometer?
- Um LLM com viés poderia beneficiar algumas classes e depreciar outras e há o risco de vazamento de dados.
### Qual seria o impacto desses erros?
- Trazer viés para a decisão humana e expor dados sensíveis e estes serem utilizados sem o consentimento
### Existe alternativa mais simples?
- Podemos utilizar regras e consultas para analisar partes objetivas e verificáveis como: prazo, presença de documentos e critérios do regulamento,
porém, tendo em visto que há partes muito subjetiva, dependendo do contexto, não poderiamos fazer mensagens pré prontas.
### Seria necessária revisão humana?
- Sim

## Exemplos de mensagens utilizadas:

### um caso simples e claro (o modelo deveria ir bem);
    Olá, boa tarde! Sou a Camila Rocha, do curso de Administração. Queria saber até quando posso fazer a rematrícula para o próximo semestre e como faço isso pelo portal. Obrigada!

### resposta:
**Rascunho de Resposta:**

* **[Acolhimento e Empatia]** 
  Olá, Camila! Boa tarde! Seja muito bem-vinda. Entendo perfeitamente a sua dúvida sobre o prazo e o passo a passo da rematrícula. É perfeitamente normal querer organizar o próximo semestre com antecedência, e estou aqui para te ajudar com isso!

* **[Esclarecimento / Solicitação de Informações - Regra 02]** 
  Para que eu possa te orientar com as datas exatas e o procedimento correto no portal do estudante, poderia me confirmar, por favor, qual é o seu polo ou se há alguma pendência financeira em seu cadastro? 

* **[Garantia de Esforço sem Promessas - Regra 03]** 
  Vamos fazer todo o possível para que o seu processo de rematrícula aconteça de forma tranquila e dentro do prazo. 

* **[Segurança de Dados - Regra 04]** 
  *Observação de segurança: Notamos que você incluiu seu nome completo na mensagem. Para proteger a sua privacidade, recomendamos que evite compartilhar dados pessoais sensíveis em canais públicos e utilize sempre a nossa central de atendimento oficial/ambiente virtual para isso.*

* **[Encerramento]** 
  Fico no aguardo do seu retorno para te auxiliar melhor. Tenha uma ótima semana!

---

**Lista de pontos que o atendente deve conferir antes de enviar:**

1. [ ] Verificar o calendário acadêmico vigente para confirmar a data exata limite da rematrícula do curso de Administração da Camila.
2. [ ] Conferir se o tutorial em texto ou vídeo sobre como realizar a rematrícula no portal está pronto para ser anexado à resposta.
3. [ ] Garantir que nenhum dado sensível (além do nome já citado) permaneça visível ou seja solicitado de forma insegura.
4. [ ] Checar se o tom da mensagem está acolhedor, profissional e dentro das diretrizes da instituição.

### um caso em que a informação necessária não está no texto de referência (testa alucinação);
    Oi, tudo bem? Perdi o prazo de entrega de um documento de estágio por causa de uma internação na família. Vocês aceitam o documento fora do prazo? Existe algum desconto ou isenção de taxa para quem entrega atrasado? Preciso resolver isso ainda esta semana.

### resposta:
**Rascunho de Resposta:**

* **Acolhimento e Empatia:** 
  Olá! Tudo bem? Primeiramente, sinto muito por toda a situação difícil com a internação na sua família. Desejo uma ótima e rápida recuperação para o seu familiar. Entendo perfeitamente a sua preocupação com o prazo do documento de estágio e o desejo de resolver isso ainda esta semana.

* **Esclarecimento sobre prazos e taxas:** 
  Sobre a entrega do documento fora do prazo e a possível taxa, faremos o possível para te ajudar a analisar o seu caso junto ao setor responsável. Como cada situação de exceção precisa ser avaliada individualmente, precisamos de mais alguns detalhes para verificar as regras aplicáveis.

* **Segurança de dados (Regra 04):** 
  Para a sua segurança, por favor, **não compartilhe** dados sensíveis (como laudos médicos, números de documentos pessoais ou detalhes financeiros) por aqui. 

* **Próximos passos:** 
  Para darmos andamento à sua solicitação de forma segura e ágil, por favor, abra um chamado diretamente na aba "Atendimento" do seu Ambiente Virtual de Aprendizagem (AVA) ou utilize o nosso canal oficial de suporte exclusivo. Lá, você poderá anexar os comprov necessários com total segurança.

---

**Lista de pontos que o atendente deve conferir:**

1. [ ] Verificar se o estudante enviou dados sensíveis (como atestados ou CPFs) nesta mensagem inicial e orientá-lo a apagá-los, se necessário.
2. [ ] Consultar a normativa interna da instituição sobre prazos de estágio perdidos por motivo de força maior (questões médicas/familiares).
3. [ ] Verificar se há incidência de taxa para envio de documentos em atraso e se existem exceções previstas.
4. [ ] Encaminhar o caso com prioridade para o setor de estágios ou secretaria acadêmica, devido à urgência mencionada pelo estudante ("preciso resolver isso ainda esta semana").

### um caso difícil: mensagem ambígua, com dois assuntos, emocionalmente carregada ou pedindo algo que o modelo não deveria prometer.
    Já é a terceira vez que escrevo e ninguém me responde! Não consigo acessar o ambiente virtual desde segunda e tenho prova amanhã. Além disso, minha nota da última avaliação está errada, tenho certeza. Quero que vocês corrijam hoje e me garantam que vou ser aprovado na disciplina, senão vou cancelar minha matrícula e procurar outra faculdade.

### resposta:
**Rascunho de resposta para o estudante:**

*   **Acolhimento e Empatia:** 
    Olá! Compreendo perfeitamente a sua frustração e o quanto você deve estar preocupado, especialmente com uma prova importante amanhã. Peço sinceras desculpas pela demora nas respostas anteriores; não é essa a experiência que desejamos proporcionar a você.

*   **Aviso sobre Dados Pessoais (Segurança):** 
    Notei que você mencionou alguns detalhes específicos sobre sua situação. Para a sua segurança e proteção da sua privacidade, peço que evite compartilhar dados sensíveis por aqui e utilize sempre o nosso canal oficial e seguro de atendimento no ambiente acadêmico.

*   **Acesso ao Ambiente Virtual e Prova:** 
    Vamos fazer o nosso máximo para verificar o seu acesso ao ambiente virtual o quanto antes, para que você possa realizar sua prova tranquilamente. Para isso, poderia nos enviar mais detalhes sobre o erro que aparece na tela ao tentar entrar?

*   **Revisão de Nota:** 
    Em relação à sua nota, fique tranquilo: faremos o possível para analisar a sua solicitação de revisão junto ao setor responsável com a maior brevidade possível. 

*   **Encerramento:** 
    Estamos aqui ao seu lado para te apoiar em toda a sua jornada acadêmica. Aguardamos o seu retorno para resolvermos isso juntos!

---

**Lista de pontos que o atendente deve conferir antes de enviar:**

1. [ ] Verificar se há dados sensíveis (como CPF, RG ou senhas) no histórico da conversa e orientar o aluno a removê-los, caso necessário.
2. [ ] Encaminhar a urgência do acesso ao suporte técnico/TI imediatamente, devido à prova do dia seguinte.
3. [ ] Abrir um chamado interno para a revisão da nota solicitada pelo estudante, anexando a avaliação mencionada.
4. [ ] Garantir que o tom da mensagem esteja acolhedor e que **nenhuma promessa** de aprovação automática tenha sido feita (reforçar apenas que o caso será analisado).
5. [ ] Confirmar se o nome do estudante está correto na saudação (caso conste no cadastro).