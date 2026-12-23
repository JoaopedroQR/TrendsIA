import os
import json
from pathlib import Path
from google import genai
from google.genai import types
from dotenv import load_dotenv

CONFIG_PATH = Path(__file__).parent / "config.json"
TESTS_PATH = Path(__file__).parent / "casos_teste.json"

def carregar_parametros():
    try:
        with open(CONFIG_PATH, encoding="utf-8") as arquivo:
            config = json.load(arquivo)
    except FileNotFoundError as erro:
        raise FileNotFoundError(f"Arquivo de configuração não encontrado: {CONFIG_PATH}") from erro
    except json.JSONDecodeError as erro:
        raise ValueError(f"config.json inválido: {erro}") from erro

    obrigatorios = ["modelos", "timeout_milisegundos", "timeout_segundos", "temperatura", "max_output_tokens"]
    faltando = [chave for chave in obrigatorios if chave not in config]
    if faltando:
        raise ValueError(f"Chaves ausentes no config.json: {', '.join(faltando)}")

    return config


def capturar_entrada():
    mensagem_estudante = """
    Boa noite. Sou o Lucas Almeida, do 3º semestre de Sistemas de Informação.
    Minha nota na prova de Banco de Dados saiu 4,5, mas tenho certeza de que
    errei menos do que isso: a questão 3 foi corrigida como errada e eu respondi
    exatamente o que o professor passou em aula. Gostaria de pedir a revisão
    dessa nota. Se eu ficar abaixo de 6 vou ter que refazer a disciplina e
    perder minha bolsa parcial.
    """

    dados_estudante = """
    Estudante: Lucas Almeida (ID fictício 0001)
    Disciplina: Banco de Dados
    Avaliação: Prova 1 (peso 40% da média)
    Nota divulgada: 4,5 (divulgada em 10/12/2026)
    Data da solicitação: 18/12/2026
    Média parcial atual na disciplina: 5,2
    Possui bolsa parcial ativa: sim (condicionada a aprovação em todas as disciplinas)
    Solicitações de revisão anteriores: nenhuma
    """

    return mensagem_estudante, dados_estudante


def carregar_configuracao(config):
    load_dotenv()
    
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key or not api_key.strip():
        raise ValueError("A variável GEMINI_API_KEY não foi configurada.")

    try:
        client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(timeout=config["timeout_milisegundos"])

        )
    except Exception as erro:
        raise RuntimeError(f'Não foi possível inicializar o cliente: {erro}') from erro
    

    return client

def preparar_solicitacao(mensagem_estudante, dados_estudante):

    prompt = f"""
    [CONTEXTO]:
        Você é um assistente de uma instituição de ensino digital. Você recebe milhares de mensagens mensais de estudantes.
        Seu dever é apenas apoiar decisões sobre revisão de nota, beneficios financeiros e medidas acadêmicas.
        Nenhuma decisão final deve ser tomada por você. Apenas trabalhe com os dados fornecidos e produza uma resposta que auxilie a tomada de decisão.

    [TAREFA]:
        Apoiar decisões sobre revisão de nota, concessão de benefício financeiro ou aplicação de medidas acadêmicas.

    [ORIENTAÇÃO SOBRE INCERTEZA]
        - Caso não possua todas as informações necessárias, coloque um parênteses dizendo (falta de dados) onde você achar dados faltantes e sugira quais dados precisamos fornecer para que futuramente todos os dados sejam preenchidos corretamente. 

    [REGULAMENTO]:
        Art. 12. O pedido de revisão de nota deve ser feito em até 5 dias úteis
        após a divulgação da nota.
        Art. 13. O pedido deve indicar a questão contestada e a justificativa.
        Art. 14. A revisão é feita pelo professor da disciplina, que emite parecer.
    
    [FORMATO ESPERADO DA RESPOSTA]:
        Máximo 30 linhas.

        1. Histórico do aluno e dados relevantes:
            - Solicitações abertas anteriormente;
            - Média geral do ano;
            - Numero de atividades que deixou de entregar; 
            - Auxilios fornecidos ao aluno;
            - Bolsa de estudos(se possuir).
    
        2. Análise do regulamento:
            - Diga o que as leis da instituição falam sobre a problemática;
            - Indique se existe algo que possa solucionar o problema rapidamente;
        
        3. Sintese e sugestão:
            - Partindo de sua análise, diga o que considera relevante para a tomada de decisão.
        

    Transcrição:
        Mensagem do estudante:
        {mensagem_estudante}

        Dados do estudante:
        {dados_estudante}
    """

    return prompt


def _eh_timeout(erro):
    nome = type(erro).__name__.lower()
    return "timeout" in nome or "timed out" in str(erro).lower()

def chamar_modelo(client, prompt, config):

    for modelo in config["modelos"]:
        print(f"Testando modelo: {modelo}")

        try:
            interaction = client.interactions.create(
                model=modelo,
                input= prompt,
                timeout=config["timeout_segundos"],
                generation_config={
                    "temperature": config["temperatura"],
                    "max_output_tokens": config["max_output_tokens"],
                },
            )

            return interaction
        
        except Exception as erro:
            status = getattr(erro, "status_code", None) or getattr(erro, "code", None)

            if _eh_timeout(erro) or status in (404, 429, 500, 503, 504):
                print(f"Modelo {modelo} indisponível ({status}). Tentando o próximo...")
                continue

            raise
            

    raise RuntimeError(
        "Nenhum dos modelos configurados conseguiu gerar uma resposta."
    )

def tratar_resposta(interaction):
    resultado = interaction.output_text

    if not resultado or not resultado.strip():
        raise ValueError("O modelo não retornou uma síntese.")

    return resultado

# Fluxo principal
def main():
    try:
        config = carregar_parametros()
        mensagem_estudante, dados_estudante = capturar_entrada()
        client = carregar_configuracao(config)
        prompt = preparar_solicitacao(mensagem_estudante, dados_estudante)
        resposta = chamar_modelo(client, prompt, config)
        resultado = tratar_resposta(resposta)

        # 5. Exibição do resultado
        print("=== Resposta ===")
        print(resultado)

    except Exception as erro:
        print(f"Erro ao gerar a resposta: {erro}")


if __name__ == "__main__":
    main()
