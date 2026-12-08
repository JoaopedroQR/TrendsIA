# Relatório de Execução

## Evolução por nível

**Básico:** construí o programa em um bloco monolítico e desenvolvi as funções do fluxo: entrada do texto, configuração do cliente, preparação do prompt, chamada ao modelo e tratamento da resposta.

**Intermediário:** criei o `.gitignore`, escrevi os testes, elaborei exemplos de entrada e saída e adicionei o tratamento de exceções.

**Avançado:** implementei a validação da solução: arquivo e chaves do `config.json`, teste em ambiente virtual, tratamento de respostas.

## Decisões principais

### 1. Síntese em texto corrido
- **Decisão:** pedir ao LLM um documento coeso com as principais ideias, decisões e encaminhamentos.
- **Alternativa considerada:** resumo separado em tópicos.
- **Justificativa:** o texto corrido preserva o contexto e a ligação entre as conversas.

### 2. Fallback entre modelos
- **Decisão:** tentar uma lista de modelos em ordem.
- **Alternativa considerada:** usar um único modelo.
- **Justificativa:** indisponibilidade, limite de cota ou timeout em um modelo não encerra de imediato a execução.

### 3. Parâmetros em `config.json`
- **Decisão:** manter modelos, timeouts, temperatura e limite de tokens fora do código.
- **Alternativa considerada:** constantes no `main.py`.
- **Justificativa:** permite ajustar o comportamento sem alterar o código.

### 4. Chave da API em `.env`
- **Decisão:** ler a chave de uma variável de ambiente, com `.env` ignorado pelo Git.
- **Alternativa considerada:** escrever a chave no código.
- **Justificativa:** reduz o risco de publicar a credencial.

### 5. Testes com chamadas simuladas
- **Decisão:** testar a lógica local com *mocks*.
- **Alternativa considerada:** testes chamando a API real.
- **Justificativa:** são rápidos, repetíveis, não consomem cota e permitem simular erros.

## Testes e resultados

Testes executados com chamadas ao LLM simuladas (*mocks*) ou sem chegar a chamar a API. Os 25 testes de `test_sintese.py` passaram.

| Teste | Entrada ou situação | Resultado esperado | Resultado obtido |
|---|---|---|---|
| Sucesso: configuração válida | `config.json` completo | Parâmetros carregados | igual ao esperado |
| Sucesso: entrada válida | Texto com espaços nas pontas | Texto sem os espaços | igual ao esperado |
| Sucesso: primeiro modelo | Modelo responde (simulado) | Apenas uma chamada | igual ao esperado |
| Sucesso: fallback | Primeiro modelo retorna 503 (simulado) | Segundo modelo responde | igual ao esperado |
| Sucesso: fluxo completo | Todas as etapas simuladas | Síntese exibida | igual ao esperado |
| Falha: entrada vazia | Enter sem texto | Mensagem de erro | "A entrada não pode estar vazia." |
| Falha: sem chave | `GEMINI_API_KEY` ausente | Mensagem de erro | "A variável GEMINI_API_KEY não foi configurada." |
| Falha: JSON inválido | `config.json` malformado | `ValueError` | igual ao esperado |
| Falha: cota esgotada | Todos os modelos retornam 429 (simulado) | Erro após tentar todos | igual ao esperado |
| Falha: erro não recuperável | Erro 400 (simulado) | Interromper sem fallback | igual ao esperado |
| Falha: resposta vazia | Modelo retorna só espaços (simulado) | `ValueError` | igual ao esperado |
| Limitação: várias linhas | Duas linhas enviadas à entrada | Ler o texto inteiro | Não atendido: só a primeira linha foi lida |

## Falhas e limitações

**Entrada com várias linhas é cortada**

- **O que aconteceu:** ao receber uma transcrição com mais de uma linha, o programa considera apenas a primeira.
- **Como foi identificado:** pela análise do uso de `input()` e confirmado enviando duas linhas para `capturar_entrada()`, que retornou só a primeira.
- **Como foi tratado:** a limitação foi documentada no README, com a orientação de colar a transcrição em uma única linha.
- **Por que permanece:** a correção exige mudar a forma de entrada (por exemplo, ler de um arquivo `.txt`), o que ainda não foi implementado.

## Uso de IA no desenvolvimento

| Ferramenta | Tarefa delegada | Resultado aproveitado | Correções ou alterações | Forma de verificação |
|---|---|---|---|---|
| Claude | Atualizar o README | Nova versão com as seções exigidas | Referências antigas (`MODELOS`, `TIMEOUT_MS`) trocadas pelo `config.json` | Comparação com o código|
| Claude | Redigir o relatório | Estrutura e texto a partir das minhas anotações e do código | Ajuste de ideias confusas e frases que traziam dualidade no sentido dos relatórios | leitura do relatório|
| gemini | escrever código | Estrutura do código | foi preciso atualizar bibliotecas e funções que estavam em desuso a um tempo, mas mesmo assim a IA recomendou | leitura da documentação|


## Reflexão final

- **Principal aprendizado:** a importância do fazer. A teoria é muito boa e importante para o aprendizado, porém, sem colocar a mão na massa, não é possível entender tudo o que é necessário.
- **Competência mais desenvolvida:** proatividade e organização.
- **Aspecto a aprimorar:** a procrastinação.