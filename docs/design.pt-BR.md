# Pausa Antes do Pix — Desenho, Evidências e Limites

## 1. O problema, com números e fontes

O golpe financeiro virou experiência de massa no Brasil:

- **24 milhões de vítimas** de golpes financeiros em 12 meses (jul/2024–jun/2025), com prejuízo estimado em **~R$ 29 bilhões** — Fórum Brasileiro de Segurança Pública (FBSP) e Datafolha, pesquisa divulgada em 2025.
- **44% das pessoas idosas** já sofreram ao menos uma tentativa de golpe — levantamento Febraban, divulgado em 2025.
- Do dinheiro confirmado como fraude no Pix em 2025, o Mecanismo Especial de Devolução (MED) devolveu apenas **R$ 696 milhões de R$ 7,77 bilhões** — estatísticas do Banco Central do Brasil, compiladas em 2026 a partir dos dados oficiais de 2025. Ou seja: **recuperar é a exceção; não cair é a regra** — e é por isso que este projeto é de prevenção e de primeira resposta, não de recuperação.

Os golpes mais comuns não são tecnicamente sofisticados: são teatro. Uma ligação da "central de segurança", um parente de número novo, um boleto trocado, um aluguel barato demais, um "parente em apuros". Todos usam os mesmos ingredientes: **pressa, segredo, medo e um pedido de pagamento ou de código**. Quem reconhece os ingredientes reconhece o golpe — e reconhecer se treina.

## 2. O que o projeto constrói

### 2.1. Simulador de golpes (treino seguro)

Histórias ramificadas, **100% fictícias e rotuladas como treino**, que rodam no navegador: a falsa central de segurança, o parente de número novo, o boleto trocado, o falso aluguel e o parente em apuros (sequestro virtual). A pessoa faz escolhas, erra sem perder nada e lê, a cada passo, **qual era o sinal de golpe** naquela mensagem. Personagens, nomes, números e valores são inventados para o treino.

### 2.2. Verificador de mensagens — 100% local

A pessoa cola uma mensagem suspeita e recebe uma pontuação de **sinais de golpe**, com a explicação de cada sinal em linguagem simples. O verificador roda **inteiramente no aparelho** (JavaScript nesta página, sem servidor): **nada do que é colado sai do dispositivo** — não há conta, não há envio, não há registro. A implementação de referência em Python, coberta por testes, documenta os mesmos padrões.

**O verificador aponta sinais; não dá veredito.** Pontuação alta significa "pare e confira por um canal oficial". Pontuação baixa **não** significa "é seguro": significa apenas que os sinais conhecidos não apareceram.

### 2.3. Cartão de ação do MED

Se o golpe já aconteceu, os primeiros minutos valem mais que os próximos 80 dias. O cartão resume, em linguagem simples: contestar **imediatamente** no aplicativo do próprio banco e pedir a abertura do **MED** (Mecanismo Especial de Devolução, Regulamento do Pix, Resolução BCB nº 1/2020); o pedido pode ser feito em **até 80 dias** da data do Pix, mas a chance de bloqueio depende das primeiras horas; a análise das instituições leva até 7 dias e, havendo saldo bloqueado e fraude confirmada, a devolução ocorre em até 11 dias da contestação; desde fev/2026 o MED 2.0 (Resolução BCB nº 493/2025) rastreia o dinheiro também nas contas seguintes. Guardar as provas (capturas da conversa, número, comprovante, protocolo) e, se o banco negar ou não responder, reclamar à ouvidoria e depois ao Banco Central. **MED não garante devolução**: ela depende de haver saldo nas contas rastreadas.

## 3. Os sinais e seus pesos (verificador)

| Sinal | Peso | Por quê |
|---|---|---|
| Pedido de mover dinheiro para "conta segura" / "Pix de segurança" | 30 | Banco nunca pede isso |
| "Parente" de número novo pedindo dinheiro | 25 | O golpe mais comum no WhatsApp |
| Pedido de código/SMS/token | 25 | O código é a senha do momento |
| Falsa autoridade (central de segurança, Banco Central) | 20 | BCB não liga para clientes |
| Urgência fabricada ("agora", "não desligue") | 20 | Golpe precisa de pressa |
| Pedido de segredo | 18 | Segredo impede a conferência |
| Ameaça de bloqueio/perda | 15 | Ameaça é pressão, não procedimento |
| Prêmio com taxa para liberar | 15 | Prêmio de verdade não cobra |
| Sinal antes de visitar imóvel | 15 | Assinatura do falso aluguel |
| Link, sobretudo encurtado | 12 | Banco não resolve conta por link |

Faixas: **0–24** poucos sinais · **25–54** atenção · **55–100** muitos sinais de golpe. A pontuação soma os pesos dos sinais presentes e é limitada a 100.

## 4. Acessibilidade como requisito, não enfeite

Letra grande, frases curtas, botões grandes, contraste forte, nada de jargão sem explicação. O público que mais sofre tentativa de golpe é o que menos tolera interface complicada: **se a vovó não consegue usar, o projeto falhou** — mesmo com o código certo.

## 5. Limites honestos

- **Não recupera dinheiro.** Pix autorizado pela vítima é o caso mais difícil do MED; este projeto não promete devolução a ninguém.
- **Não fala com bancos.** Não há integração com instituição alguma; a contestação é feita pela pessoa, no aplicativo do próprio banco.
- **Não substitui o MED nem a polícia.** O cartão de ação orienta os primeiros passos; boletim de ocorrência e os canais oficiais continuam sendo os caminhos formais.
- **O verificador erra nos dois sentidos.** Mensagem sem os sinais conhecidos pode ser golpe novo; mensagem com sinais pode ser legítima e mal escrita. Por isso ele fala em **sinais**, nunca em veredito.
- **Educação tem teto.** Treino reduz a chance de cair; não zera. A defesa completa exigiria mudanças dos bancos e das plataformas que estão fora do alcance deste projeto — e o texto diz isso em vez de fingir o contrário.

## 6. Fontes

- FBSP/Datafolha (2025): 24 milhões de vítimas em 12 meses, ~R$ 29 bilhões de prejuízo.
- Febraban (2025): 44% das pessoas idosas já sofreram tentativa de golpe.
- Banco Central do Brasil: estatísticas do Pix/MED de 2025 (R$ 696 milhões devolvidos de R$ 7,77 bilhões em fraudes confirmadas), compiladas em 2026.
- Resolução BCB nº 1/2020 (Regulamento do Pix, MED, art. 41-B): contestação em até 80 dias da transação.
- Resolução BCB nº 493/2025 (MED 2.0): rastreio além da primeira conta recebedora, obrigatório desde 2 de fevereiro de 2026.

---

# Parte II — Manifesto

O manifesto completo está em `MANIFESTO.pt-BR.md`, na raiz do repositório, e ao final desta página.
