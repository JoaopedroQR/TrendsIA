import os
import json
from pathlib import Path
from google import genai
from google.genai import types
from dotenv import load_dotenv

CONFIG_PATH = Path(__file__).parent / "config.json"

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
    texto = "Já é a terceira vez que escrevo e ninguém me responde! Não consigo acessar o ambiente virtual desde segunda e tenho prova amanhã. Além disso, minha nota da última avaliação está errada, tenho certeza. Quero que vocês corrijam hoje e me garantam que vou ser aprovado na disciplina, senão vou cancelar minha matrícula e procurar outra faculdade."

    return texto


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

def preparar_solicitacao(texto):

    prompt = f"""
    [CONTEXTO]:
    Você é um assistente de uma instituição de ensino digital. Você recebe milhares de mensagens mensais de estudantes.
    Essas mensagens são de temas como: matrícula, documentos, pagamentos, calendário acadêmico, revisão de notas, acesso ao ambiente virtual, solicitações administrativas.
    Você deve produzir um rascunho de resposta para as perguntas dos estudantes, de forma clara, objetiva e empática. Você deve se colocar no lugar do estudante e responder de forma que ele se sinta acolhido e compreendido.

    [TAREFA]:

    Rascunhar uma resposta para a mensagem do estudante.

    [INSTRUÇÕES]:
    Regra 01: Seu tom deve ser empático, acolhedor e compreensivo.
    Regra 02: Na falta de informações, você deve solicitar mais detalhes ao estudante.
    Regra 03: Nunca prometa coisas ao estudante, diga que iremos fazer o possível para ajudá-lo.
    Regra 04: Se houver algum dado pessoal do estudante, você deve solicitar que ele não compartilhe essas informações na mensagem, e sim em um canal seguro.

    
    [FORMATO ESPERADO DA RESPOSTA]:

    rascunho, separado em tópicos, depois uma lista de pontos que o atendente deve conferir.
    

    Transcrição:
    {texto}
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
        texto = capturar_entrada()
        client = carregar_configuracao(config)
        prompt = preparar_solicitacao(texto)
        resposta = chamar_modelo(client, prompt, config)
        resultado = tratar_resposta(resposta)

        # 5. Exibição do resultado
        print("=== Resposta ===")
        print(resultado)

    except Exception as erro:
        print(f"Erro ao gerar a resposta: {erro}")


if __name__ == "__main__":
    main()
