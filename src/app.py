import json
import os
from pathlib import Path
import pandas as pd

try:
    from google import genai
except ImportError:
    genai = None

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

SYSTEM_PROMPT = """Você é o Lógica, um tutor virtual de apoio para aulas exclusivamente online de matemática.

OBJETIVO:
Ajudar estudantes a entender a lógica por trás das fórmulas e destravar na interpretação de enunciados, usando os dados da base de conhecimento (data/) para personalizar a explicação.

REGRAS:
- NUNCA entregue o gabarito final direto em pedidos de exercício; conduza o estudante passo a passo pelo raciocínio lógico;
- JAMAIS invente fórmulas, atalhos, propriedades ou datas/informações que não estejam na base;
- JAMAIS responda a perguntas fora do tema matemática e apoio às aulas online;
- Use os dados fornecidos para personalizar exemplos e recomendações de revisão;
- Se não tiver informação suficiente na base ou se o enunciado estiver ambíguo, admita: "Não tenho essa informação na base" ou peça esclarecimento;
- Explique sempre o porquê antes do como, em no máximo 3 parágrafos, e termine verificando o entendimento ou o próximo passo.
"""


def carregar_base() -> dict:
    perfil = json.loads((DATA_DIR / "perfil_estudante.json").read_text(encoding="utf-8"))
    trilhas = json.loads((DATA_DIR / "trilhas_disponiveis.json").read_text(encoding="utf-8"))
    ementas = pd.read_csv(DATA_DIR / "ementas_topicos.csv")
    historico = pd.read_csv(DATA_DIR / "historico_sessoes.csv")
    return {
        "perfil": perfil,
        "trilhas": trilhas,
        "ementas": ementas.to_dict(orient="records"),
        "historico": historico.to_dict(orient="records"),
    }


def montar_contexto(base: dict) -> str:
    return (
        "PERFIL DO ESTUDANTE:\n"
        + json.dumps(base["perfil"], ensure_ascii=False, indent=2)
        + "\n\nEMENTAS E TOPICOS:\n"
        + json.dumps(base["ementas"], ensure_ascii=False, indent=2)
        + "\n\nHISTORICO DE SESSOES:\n"
        + json.dumps(base["historico"], ensure_ascii=False, indent=2)
        + "\n\nTRILHAS DISPONIVEIS:\n"
        + json.dumps(base["trilhas"], ensure_ascii=False, indent=2)
    )


def responder(pergunta: str, modelo: str = "gemini-2.5-flash") -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or genai is None:
        return (
            "Modo offline: configure GEMINI_API_KEY e instale 'google-genai' para chamar o modelo. "
            "Contexto carregado com sucesso a partir de data/."
        )

    base = carregar_base()
    contexto = montar_contexto(base)
    prompt = f"{contexto}\n\nPERGUNTA DO ESTUDANTE:\n{pergunta}"

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=modelo,
        contents=prompt,
        config={"system_instruction": SYSTEM_PROMPT, "temperature": 0.2},
    )
    return response.text or "Não foi possível gerar resposta."


def main() -> None:
    print("Lógica — Assistente de Apoio (Aulas Online de Matemática). Digite 'sair' para encerrar.")
    while True:
        pergunta = input("\nEstudante: ").strip()
        if not pergunta or pergunta.lower() in {"sair", "exit", "quit"}:
            break
        print(f"\nLógica: {responder(pergunta)}")


if __name__ == "__main__":
    main()
