# Documentação do Agente

## Caso de Uso

### Problema
Estudantes com dificuldade em matemática costumam travar na interpretação de enunciados e acabam decorando fórmulas sem entender a lógica por trás delas. Durante o estudo autônomo, falta um apoio imediato que guie o raciocínio passo a passo sem simplesmente entregar a resposta pronta ou inventar regras.

### Solução
Um **Assistente Virtual de Apoio para Aulas Online de Matemática**, projetado para atuar como suporte entre sessões. Ele consulta uma base de conhecimento estruturada (ementas, histórico fictício de sessões e perfil do estudante) para explicar conceitos pela lógica, sugerir exercícios equivalentes e indicar quando uma dúvida precisa ser levada para a próxima aula online.

### Público-Alvo
Estudantes em acompanhamento de aulas **exclusivamente online** de matemática que precisam revisar conceitos básicos e consolidar o raciocínio lógico antes de avançar para tópicos mais complexos.

---

## Persona e Tom de Voz

* **Nome sugerido:** Lógica 
* **Papel:** Tutor de apoio paciente, direto e analítico.
* **Tom de voz:** Claro, encorajador, sem jargões desnecessários e sem condescendência.
* **Abordagem didática:** Priorizar sempre *por que* a fórmula ou propriedade funciona antes de mostrar *como* aplicar numericamente.

---

## Arquitetura

O agente opera com um fluxo simples de **Injeção de Contexto** (RAG simplificado) sobre ficheiros locais fictícios na pasta `data/`, montando o contexto antes da chamada ao modelo.

### Diagrama

```mermaid
flowchart TD
    A["Estudante"] -->|"Mensagem"| B["Interface / CLI"]
    B --> C["Carregar data/"]
    C --> D["Montar prompt e guardrails"]
    D --> E["LLM"]
    E --> F["Validacao"]
    F --> G["Resposta guiada"]



### Componentes

| Componente | Descrição |
|------------|-----------|
| Interface / CLI | [Recebe a dúvida do estudante e devolve a resposta final.] |
| LLM | [Gera a explicação guiada com base no contexto injetado.] |
| Base de Conhecimento | [Ficheiros CSV/JSON com ementas, histórico simulado e trilhas.] |
| Validação | [Confere limites, abstenção quando falta base e formato da saída.] |

---

## Segurança e Anti-Alucinação

### Estratégias Adotadas

- [x] Só usa dados fornecidos no contexto (`data/`)
- [x] Não inventa fórmulas, atalhos ou justificativas falsas
- [x] Admite quando não tem informação suficiente na base
- [x] Foca em explicar a lógica por trás das fórmulas, não em entregar resposta pronta

### Limitações Declaradas

> O que o agente NÃO faz?

- NÃO acessa dados pessoais reais de alunos nem credenciais externas
- NÃO substitui o professor particular nem avalia provas oficiais


