# Sintetizador de Reuniões com Gemini

Aplicação de terminal que recebe a transcrição de uma reunião e gera, com a API do Google Gemini, um documento síntese em texto corrido.

## Problema escolhido

Ferramentas de transcrição produzem atas longas, cheias de falas soltas, repetições e idas e vindas. Encontrar o que foi realmente discutido e decidido exige ler tudo. O objetivo **não é separar a reunião em tópicos**, e sim criar um documento síntese que extraia as principais ideias obtidas ao longo das conversas, com as decisões e os encaminhamentos.

## Usuário / público

Pessoas e equipes que registram reuniões com ferramentas de transcrição: participantes, gestores que precisam acompanhar o resultado e quem não pôde comparecer.

## Por que usar um LLM

A transcrição é linguagem natural, informal e sem estrutura fixa. Regras, palavras-chave ou expressões regulares não conseguem relacionar falas diferentes, perceber que uma proposta virou decisão ou redigir um texto coeso. Um LLM interpreta o contexto e escreve a síntese.

## Funcionamento

1. **Parâmetros:** lê o `config.json` e valida a presença das chaves obrigatórias.
2. **Entrada:** pede a transcrição no terminal e rejeita texto vazio.
3. **Acesso ao LLM:** carrega `GEMINI_API_KEY` do `.env` e cria o cliente.
4. **Prompt:** pede um texto coeso, com contexto, ideias principais, decisões e encaminhamentos.
5. **Chamada:** tenta os modelos na ordem configurada. Em caso de timeout ou erro 404, 429, 500, 503 ou 504, passa para o próximo.
6. **Resposta:** rejeita retorno vazio e exibe a síntese.

## Limites do projeto

O projeto **faz** a síntese de uma transcrição já pronta, em texto. Ele **não**:

- grava nem transcreve áudio ou vídeo;
- lê arquivos de transcrição (a entrada é digitada ou colada no terminal);
- salva a síntese em arquivo;
- possui interface gráfica, API web ou histórico;
- verifica automaticamente se a síntese é fiel à transcrição.

## Estrutura

```
.
├── main.py            # Código principal
├── config.json        # Modelos e parâmetros
├── test_sintese.py    # Testes com chamadas simuladas
├── requirements.txt   # Dependências
├── .env.example       # Modelo do arquivo .env
├── .gitignore
├── README.md
└── RELATORIO_EXECUCAO.md
```

## Instalação

Requer Python 3.10 ou superior. Na pasta do projeto:

```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\Activate.ps1       # Windows (PowerShell)
pip install -r requirements.txt
```

## Configuração do acesso ao LLM

1. Gere uma chave no [Google AI Studio](https://aistudio.google.com/apikey).
2. Copie o modelo e preencha a chave:

```bash
cp .env.example .env
```

```env
GEMINI_API_KEY=sua_chave_aqui
```

O `.env` está no `.gitignore` e não deve ser publicado.

### Parâmetros (`config.json`)

| Chave | Descrição | Valor atual |
|---|---|---|
| `modelos` | Modelos em ordem de prioridade | `gemini-3.5-flash`, `gemini-3.5-flash-lite` |
| `timeout_milisegundos` | Timeout do cliente HTTP (ms) | `20000` |
| `timeout_segundos` | Timeout de cada requisição (s) | `20` |
| `temperatura` | Variação do texto gerado | `0.7` |
| `max_output_tokens` | Limite de tokens da resposta | `1000` |

## Execução

```bash
python main.py
```

Cole a transcrição **em uma única linha** e pressione Enter.

## Exemplo de entrada e saída

**Entrada**

```
[00:01] João: Pessoal, precisamos definir a data do lançamento da funcionalidade de relatórios. [00:15] Maria: A equipe de design já entregou as telas, mas o backend ainda precisa de mais 3 dias para ajustar as consultas do banco de dados. [00:40] Carlos: Se o backend precisa de 3 dias, acho seguro movermos a homologação para quinta-feira e o lançamento oficial para a próxima segunda-feira. [01:05] João: De acordo. Maria, você avisa o time de QA sobre a mudança na homologação? [01:15] Maria: Aviso sim. Vou atualizar o card no Jira também.
```

**Saída** (ilustrativa; o texto real varia a cada execução)

```
Testando modelo: gemini-3.5-flash
=== SÍNTESE DA REUNIÃO ===
A reunião tratou da data de lançamento da funcionalidade de relatórios. Embora
as telas de design já estejam entregues, o backend ainda precisa de três dias
para ajustar as consultas ao banco de dados. Diante disso, Carlos propôs levar a
homologação para quinta-feira e o lançamento oficial para a segunda-feira
seguinte, o que João aprovou. Maria ficou responsável por avisar o time de QA e
atualizar o card no Jira.
```

**Entrada vazia**

```
Digite o texto para síntese:
Erro ao gerar a síntese: A entrada não pode estar vazia.
```

## Testes

### Simulados

Os 25 testes de `test_sintese.py` usam *mocks*: não chamam o Gemini, não precisam de chave e não consomem cota. Cobrem configuração, entrada, criação do cliente, prompt, fallback, timeout, tratamento da resposta e fluxo principal.

```bash
pytest test_sintese.py -v
# ou
python -m unittest test_sintese -v
```

### Reais

Não há testes automatizados com a API real. O teste real é manual: configure o `.env`, execute `python main.py` com o exemplo acima e confira se a síntese preserva decisões, prazos e responsáveis.

**Registro do teste real:** _[preencher: data, modelo que respondeu e resultado]_

## Limitações conhecidas

- `input()` lê apenas uma linha; transcrições muito longas podem ser cortadas pelo terminal.
- Com `max_output_tokens` em 1000, sínteses de reuniões longas podem sair incompletas.
- O LLM pode omitir ou inventar informações; revise antes de compartilhar.
- Depende de internet, chave válida e cota da API.
- A transcrição é enviada ao Google; evite dados sigilosos ou pessoais sem autorização.
- A validação do `config.json` confere se as chaves existem, mas não os tipos ou valores.

## Vídeo

https://www.youtube.com/watch?v=LDBcULkak28