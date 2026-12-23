# Base de Conhecimento

## Dados Utilizados

| Arquivo | Formato | Para que serve no Assistente? |
|---------|---------|-------------------------------|
| `historico_sessoes.csv` | CSV | Contextualizar aulas online anteriores e dificuldades já observadas, dando continuidade ao acompanhamento de forma mais eficiente. |
| `perfil_estudante.json` | JSON | Personalizar as explicações conforme o nível atual, ritmo e objetivo de aprendizado do estudante. |
| `trilhas_disponiveis.json` | JSON | Conhecer as sequências recomendadas de revisão e listas de exercícios disponíveis para indicar ao estudante. |
| `ementas_topicos.csv` | CSV | Mapear pré-requisitos, erros comuns e a lógica central de cada tópico para orientar as respostas sem inventar regras. |

---

## Adaptações nos Dados

> Você modificou ou expandiu os dados mockados? Descreva aqui.

Os arquivos originais do exemplo financeiro foram substituídos por dados 100% simulados voltados para **aulas exclusivamente online de matemática**. Tópicos práticos como operações com sinais, porcentagens e interpretação de enunciados foram priorizados na base para refletir dúvidas reais e permitir validar com segurança se o agente explica a lógica por trás das fórmulas em vez de apenas entregar o gabarito.

---

## Estratégia de Integração

### Como os dados são carregados?
> Descreva como seu agente acessa a base de conhecimento.

Os arquivos da pasta `data/` podem ser injetados diretamente no prompt ou carregados via código Python antes da chamada ao modelo, como no exemplo abaixo:

```python
import pandas as pd
import json

perfil = json.load(open('./data/perfil_estudante.json', encoding='utf-8'))
ementas = pd.read_csv('./data/ementas_topicos.csv')
historico = pd.read_csv('./data/historico_sessoes.csv')
trilhas = json.load(open('./data/trilhas_disponiveis.json', encoding='utf-8'))
```

### Como os dados são usados no prompt?
> Os dados vão no system prompt? São consultados dinamicamente?

Para simplificar nesta primeira versão (MVP), os dados são injetados diretamente no prompt antes de enviar a dúvida do estudante ao LLM, garantindo aderência total ao contexto. Em uma evolução futura, a leitura pode ser filtrada dinamicamente por tópico para economizar tokens.

```text
PERFIL DO ESTUDANTE (data/perfil_estudante.json):
{
  "nome": "Lucas Mendes",
  "idade": 16,
  "serie": "2º ano do Ensino Médio",
  "modalidade": "online",
  "nivel_base": "intermediario_com_lacunas",
  "objetivo_principal": "Entender a lógica das fórmulas e destravar em interpretação de enunciados",
  "topicos_prioritarios": ["porcentagem", "equacao_1_grau", "regra_de_sinais"],
  "prefere_explicacao_passo_a_passo": true
}

EMENTAS E TOPICOS (data/ementas_topicos.csv):
topico,pre_requisito,erro_comum,foco_logico
regra_de_sinais,operacoes_basicas,confundir_soma_com_multiplicacao,"Subtrair é somar o oposto; sinais iguais na multiplicação mantêm ou invertem a direção na reta numérica"
porcentagem,fracoes_e_decimais,somar_porcentagens_sucessivas_diretamente,"Aumento/desconto sucessivo aplica o fator sobre o novo valor, não sobre o valor inicial"
equacao_1_grau,regra_de_sinais,passar_para_o_outro_lado_sem_entender_inversao,"Manter a balança equilibrada aplicando a mesma operação nos dois lados"
interpretacao_enunciados,leitura_matematica,aplicar_formula_sem_identificar_variaveis,"Traduzir relações do texto para expressões antes de calcular"

HISTORICO DE SESSOES (data/historico_sessoes.csv):
data,canal,tema,resumo,resolvido
2026-11-10,aula_online,regra_de_sinais,Revisou soma e subtração com números negativos na reta numérica,sim
2026-11-17,aula_online,porcentagem,Acertou desconto simples mas errou dois aumentos sucessivos,parcial
2026-11-24,chat,equacao_1_grau,Travou ao montar a equação a partir de um problema contextualizado,nao

TRILHAS DISPONIVEIS (data/trilhas_disponiveis.json):
[
  {
    "nome": "Destravando Sinais e Frações",
    "nivel": "basico",
    "foco": "Operações com sinais, ordem de resolução e conversão entre fração/decimal",
    "tempo_estimado": "2 sessões online",
    "indicado_para": "Quem erra o sinal no meio da conta ou trava com frações"
  },
  {
    "nome": "Porcentagem sem Decoreba",
    "nivel": "intermediario",
    "foco": "Fatores multiplicativos, aumentos e descontos sucessivos",
    "tempo_estimado": "2 sessões online",
    "indicado_para": "Quem decorou regra de três mas erra problemas com variações acumuladas"
  },
  {
    "nome": "Traduzindo Enunciados para Equações",
    "nivel": "intermediario",
    "foco": "Identificação de incógnitas e montagem de equações do 1º grau",
    "tempo_estimado": "3 sessões online",
    "indicado_para": "Quem sabe resolver a conta pronta mas não sabe montá-la a partir do texto"
  }
]

```

---

## Exemplo de Contexto Montado

> Mostre um exemplo de como os dados são formatados para o agente.

Abaixo está uma versão sintetizada dos dados acima, mantendo apenas o que o agente precisa para responder com precisão e economizar tokens:

```
DADOS DO ESTUDANTE:
- Nome: Lucas Mendes (16 anos, 2º ano EM)
- Modalidade: Online
- Nível: Intermediário com lacunas de base
- Objetivo: Entender a lógica das fórmulas e interpretar enunciados

HISTÓRICO RECENTE:
- Regra de sinais: revisado (ok)
- Porcentagem: acertou desconto simples, errou aumentos sucessivos (parcial)
- Equação do 1º grau: travou na montagem a partir do texto (pendente)

DIRETRIZES DA BASE (EMENTA):
- Regra de sinais: explicar via reta numérica / operação oposta
- Porcentagem: reforçar fator multiplicativo sobre o novo valor
- Equação do 1º grau: usar analogia da balança equilibrada
- Interpretação: traduzir texto para variáveis antes de calcular

TRILHAS DISPONÍVEIS PARA RECOMENDAR:
- Destravando Sinais e Frações (básico)
- Porcentagem sem Decoreba (intermediário)
- Traduzindo Enunciados para Equações (intermediário)

```

