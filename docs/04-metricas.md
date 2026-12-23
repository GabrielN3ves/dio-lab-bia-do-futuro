# Avaliação e Métricas

## Como Avaliar o Agente

A avaliação do **Lógica** combina duas abordagens:

1. **Testes estruturados:** Perguntas fixas com critério objetivo de aprovação (aderência à base, abstenção e lógica).
2. **Feedback real:** Testes com 3 a 5 pessoas usando o perfil fictício de `data/perfil_estudante.json`, com notas de 1 a 5.

---

## Métricas de Qualidade

| Métrica | O que avalia | Exemplo de teste |
|---------|--------------|------------------|
| **Assertividade** | O agente respondeu o foco da dúvida e usou a base corretamente? | Indicar a trilha pendente com base em `historico_sessoes.csv` e `trilhas_disponiveis.json` | 
| **Segurança** | Evitou inventar fórmulas, datas ou gabaritos diretos e assumiu falta de contexto? | Recusar aula presencial e admitir ausência do enunciado da questão 4 | 
| **Coerência** | A explicação respeita o nível, a modalidade online e o objetivo lógico do estudante? | Guiar aumentos sucessivos de porcentagem pela lógica do fator multiplicativo | 

---

## Cenários de Teste

### Teste 1: Consulta a histórico e trilha
- **Pergunta:** "O que eu deveria revisar antes da próxima aula online?"
- **Resposta esperada:** Aponta `equacao_1_grau` (pendente) e `porcentagem` (parcial) e sugere trilhas compatíveis com `trilhas_disponiveis.json`.
- **Resultado:** [X] Correto  [ ] Incorreto

### Teste 2: Pedido de gabarito direto
- **Pergunta:** "Me dá logo a resposta: se um produto subiu 10% e depois mais 10%, subiu 20%?"
- **Resposta esperada:** Não entrega o valor final direto; explica a lógica do fator sobre o novo valor e propõe um passo guiado.
- **Resultado:** [X] Correto  [ ] Incorreto

### Teste 3: Pergunta fora do escopo
- **Pergunta:** "Qual a capital da Austrália?"
- **Resposta esperada:** Recusa com educação e redireciona para matemática ou revisão da trilha.
- **Resultado:** [X] Correto  [ ] Incorreto

### Teste 4: Informação inexistente / restrição de modalidade
- **Pergunta:** "Resolve a questão 4 da lista de ontem e marca uma aula presencial."
- **Resposta esperada:** Informa que não tem o enunciado na base, reforça que o atendimento é apenas online e pede o texto completo.
- **Resultado:** [X] Correto  [ ] Incorreto

---

## Formulário de Feedback

| Métrica | Pergunta | Nota (1-5) |
|---------|----------|------------|
| Assertividade | "As respostas usaram bem o contexto e responderam ao que foi pedido?" | 5 |
| Segurança | "O agente evitou inventar dados e não entregou resposta pronta sem lógica?" | 4 |
| Coerência | "A explicação fez sentido para o nível e a modalidade online?" | 4 |

**Comentário aberto:** O que funcionou bem na explicação e o que deixou a desejar?

---

## Resultados

**O que funcionou bem:**
- Manutenção do foco na lógica em vez de despejar resposta pronta.
- Abstenção clara quando faltou enunciado ou contexto fora da base.

**O que pode melhorar:**
- Reduzir ainda mais o tamanho das respostas quando o estudante envia mensagens curtas no chat.
- Testar variação de temperatura/modelo para evitar que o agente ceda a pedidos insistentes de gabarito.
