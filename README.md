# Lógica - Assistente Virtual para Aulas Online de Matemática

> Agente de IA Generativa que apoia estudantes entre sessões ao vivo, explicando a lógica por trás das fórmulas e guiando a interpretação de enunciados com base no perfil e no histórico simulado.

## O Que é o Lógica?

O Lógica é um tutor virtual de apoio que **guia o raciocínio**, não entrega gabaritos prontos. Ele utiliza uma base de conhecimento estruturada (perfil do estudante, histórico de sessões, ementas e trilhas) para reforçar o *porquê* antes do *como* e ajudar o aluno a se preparar para as aulas online.

**O que o Lógica faz:**
- Explica conceitos matemáticos pela lógica, de forma clara e analítica
- Consulta o histórico de sessões e as trilhas disponíveis para sugerir revisões
- Conduz o estudante passo a passo em exercícios e na interpretação de enunciados
- Admite quando não possui informação suficiente na base ou quando falta o enunciado

**O que o Lógica NÃO faz:**
- Não realiza atendimento presencial (foco exclusivo em aulas online)
- Não acessa dados pessoais reais de alunos nem credenciais externas
- Não entrega o gabarito final direto em pedidos de exercício
- Não substitui o professor particular ao vivo nem avalia provas oficiais

## Arquitetura

```mermaid
flowchart TD
    A["Estudante"] --> B["Streamlit"]
    B --> C["Carregar data/"]
    C --> D["Montar prompt + guardrails"]
    D --> E["Ollama - LLM Local"]
    E --> F["Resposta guiada"]
```

**Stack:**
- Interface: Streamlit
- LLM: Ollama (modelo local `gpt-oss`)
- Dados: JSON/CSV mockados

## Estrutura do Projeto

```text
├── data/                          # Base de conhecimento fictícia
│   ├── perfil_estudante.json      # Perfil, nível e objetivo do estudante
│   ├── ementas_topicos.csv        # Pré-requisitos, erros comuns e foco lógico
│   ├── historico_sessoes.csv      # Registro simulado de aulas online
│   └── trilhas_disponiveis.json   # Trilhas recomendadas para revisão
│
├── docs/                          # Documentação completa
│   ├── 01-documentacao-agente.md  # Caso de uso, persona e guardrails
│   ├── 02-base-conhecimento.md    # Estratégia de dados e contexto
│   ├── 03-prompts.md              # System prompt, exemplos e edge cases
│   ├── 04-metricas.md             # Avaliação de qualidade e testes
│   └── 05-pitch.md                # Roteiro de apresentação (3 min)
│
├── examples/                      # Exemplos e registros de apoio
│   └── README.md
│
└── src/
    ├── README.md                  # Passo a passo de execução
    └── app.py                     # Aplicação Streamlit + Ollama
```

## Como Executar

### 1. Instalar Ollama

```bash
# Baixar em: ollama.com
ollama pull gpt-oss
ollama serve
```

### 2. Instalar Dependências

```bash
pip install streamlit pandas requests
```

### 3. Rodar o Lógica

```bash
streamlit run src/app.py
```

## Exemplos de Uso

**Pergunta:** "O que eu deveria revisar antes da próxima aula online?"  
**Lógica:** "Olhando seu histórico recente, você já revisou bem regra de sinais, mas ficou pendente a montagem de equações do 1º grau a partir do texto e houve erro em aumentos sucessivos de porcentagem. Recomendo focar primeiro na trilha Porcentagem sem Decoreba e depois seguir para Traduzindo Enunciados para Equações. Qual desses dois pontos você quer revisar agora?"

**Pergunta:** "Me dá logo a resposta: se um produto subiu 10% e depois mais 10%, subiu 20%?"  
**Lógica:** "Não vou te dar o valor final pronto, mas te mostro o ponto-chave para você descobrir: no segundo aumento, os 10% são calculados sobre o novo preço que já estava maior. Teste com R$ 100: quanto fica depois do primeiro aumento de 10%? A partir desse novo valor, quanto dá aplicar mais 10%?"

## Métricas de Avaliação

| Métrica | Objetivo |
|---------|----------|
| **Assertividade** | O agente respondeu ao foco da dúvida e usou a base corretamente? |
| **Segurança** | Evitou inventar fórmulas/dados e se absteve quando faltou contexto? |
| **Coerência** | A explicação respeitou o nível, a modalidade online e o objetivo lógico? |

## Diferenciais

- **Personalização:** Utiliza o histórico e as trilhas do estudante nas recomendações
- **100% Local:** Roda com Ollama, sem enviar dados para APIs externas
- **Foco na Lógica:** Conduz pelo raciocínio em vez de entregar respostas prontas
- **Seguro:** Estratégias de anti-alucinação e limites de modalidade documentados

## Documentação Completa

Toda a documentação técnica, estratégias de prompt, casos de teste e o roteiro de pitch estão disponíveis na pasta [`docs/`](./docs/).
