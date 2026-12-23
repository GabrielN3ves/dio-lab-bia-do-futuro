# Lógica — Assistente Virtual para Aulas Online de Matemática

Projeto desenvolvido no Lab **Construa Seu Assistente Virtual Com Inteligência Artificial** (DIO), adaptado para apoio a aulas **exclusivamente online** de matemática com foco em entender a lógica por trás das fórmulas e evitar respostas inventadas.

## Estrutura do Repositório

- `data/` — Base de conhecimento fictícia (`perfil_estudante.json`, `trilhas_disponiveis.json`, `historico_sessoes.csv`, `ementas_topicos.csv`).
- `docs/` — Documentação (`01-documentacao-agente.md` a `05-pitch.md`).
- `src/app.py` — Aplicação CLI que carrega `data/`, injeta o contexto e consulta o LLM.

## Como Executar

```bash
pip install google-genai pandas
export GEMINI_API_KEY="sua_chave_aqui"
python src/app.py

