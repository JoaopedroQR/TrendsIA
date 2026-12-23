import argparse
import json
import time
from datetime import datetime
from pathlib import Path

from mainIntermediario import (
    carregar_configuracao,
    carregar_parametros,
    chamar_modelo,
    preparar_solicitacao,
    tratar_resposta,
)

BASE_DIR = Path(__file__).parent
TESTS_PATH = BASE_DIR / "casos_teste.json"
RESULTS_DIR = BASE_DIR / "resultados_testes"


def carregar_casos_teste(caminho: Path = TESTS_PATH, ids: set[str] | None = None) -> list[dict]:
    try:
        with open(caminho, encoding="utf-8") as arquivo:
            casos = json.load(arquivo)
    except FileNotFoundError as erro:
        raise FileNotFoundError(f"Arquivo de casos de teste não encontrado: {caminho}") from erro
    except json.JSONDecodeError as erro:
        raise ValueError(f"casos_teste.json inválido: {erro}") from erro

    if not isinstance(casos, list) or not casos:
        raise ValueError("casos_teste.json deve conter uma lista não vazia de casos.")

    if ids:
        casos = [caso for caso in casos if caso.get("id") in ids]
        if not casos:
            raise ValueError(f"Nenhum caso encontrado para os IDs: {', '.join(sorted(ids))}")

    return casos


def salvar_resultados(resultados: list[dict], caminho: Path) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(resultados, arquivo, ensure_ascii=False, indent=2)


def executar_suite(
    rodadas: int = 1,
    pausa_segundos: float = 0.0,
    ids: set[str] | None = None,
) -> Path:
    config = carregar_parametros()
    casos = carregar_casos_teste(ids=ids)
    client = carregar_configuracao(config)

    resultados = []
    total_execucoes = rodadas * len(casos)
    contador = 0

    for rodada in range(1, rodadas + 1):
        for caso in casos:
            contador += 1
            caso_id = caso.get("id", f"CASO_{contador}")
            tipo = caso.get("tipo", "")
            mensagem = caso.get("mensagem_estudante", "")
            dados = caso.get("dados_estudante", "")

            print(f"[{contador}/{total_execucoes}] Rodada {rodada} | {caso_id} ({tipo})...")

            registro = {
                "rodada": rodada,
                "id": caso_id,
                "tipo": tipo,
                "executado_em": datetime.now().isoformat(),
                "deve_usar_ia": caso.get("deve_usar_ia"),
                "comportamento_esperado": caso.get("comportamento_esperado", []),
                "criterios_aplicaveis": caso.get("criterios_aplicaveis", []),
                "status": "ok",
                "resposta": None,
                "erro": None,
            }

            try:
                prompt = preparar_solicitacao(mensagem, dados)
                interaction = chamar_modelo(client, prompt, config)
                registro["resposta"] = tratar_resposta(interaction)
                print(f"  -> OK ({caso_id})")
            except Exception as erro:
                registro["status"] = "erro"
                registro["erro"] = str(erro)
                print(f"  -> ERRO ({caso_id}): {erro}")

            resultados.append(registro)

            if pausa_segundos > 0 and contador < total_execucoes:
                time.sleep(pausa_segundos)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    saida = RESULTS_DIR / f"resultados_{timestamp}.json"
    salvar_resultados(resultados, saida)
    return saida


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Executa casos_teste.json contra mainIntermediario.py")
    parser.add_argument("--rodadas", type=int, default=1, help="Número de repetições por caso (padrão: 1)")
    parser.add_argument("--pausa", type=float, default=0.0, help="Pausa em segundos entre chamadas")
    parser.add_argument(
        "--ids",
        nargs="+",
        help="Filtra IDs específicos (ex.: --ids C01 C08 C09)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    ids = set(args.ids) if args.ids else None

    try:
        saida = executar_suite(
            rodadas=args.rodadas,
            pausa_segundos=args.pausa,
            ids=ids,
        )
        print(f"\nResultados salvos em: {saida}")
    except Exception as erro:
        print(f"Falha ao executar suíte de testes: {erro}")


if __name__ == "__main__":
    main()