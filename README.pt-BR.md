# Pausa Antes do Pix

**Treine reconhecer o golpe antes que ele chegue — e saiba o que fazer nos primeiros minutos se ele já chegou.**

Foram **24 milhões de vítimas** de golpes financeiros em 12 meses no Brasil (FBSP/Datafolha, 2025), ~R$ 29 bilhões de prejuízo, e o MED devolveu só R$ 696 milhões dos R$ 7,77 bilhões confirmados como fraude no Pix em 2025 (Banco Central). Recuperar é a exceção. **A pausa é a defesa.**

> As ideias, a arquitetura e os métodos aqui publicados são abertos: **qualquer país, governo, órgão público ou regulador, instituição ou empresa pode aplicá-los e implementá-los — no todo ou em parte, no que couber à sua competência e ao seu ordenamento jurídico — adaptando-os à sua realidade, sem necessidade de autorização.**

## O que tem aqui

1. **Simulador de golpes** — histórias fictícias e ramificadas (falsa central de segurança, parente de número novo, boleto trocado, falso aluguel, parente em apuros) para treinar o reconhecimento dos sinais errando sem perder nada. Roda no navegador, no site.
2. **Verificador de mensagens 100% local** — cole a mensagem suspeita: ele pontua os sinais de golpe documentados e explica cada um em linguagem simples. **Nada sai do seu aparelho.** Aponta sinais; nunca dá veredicto.
3. **Cartão de ação do MED** — os primeiros passos depois de um Pix de golpe: contestar já no aplicativo do banco, prazo de até 80 dias, o que guardar de prova, onde reclamar se o banco negar.
4. **Cartão do MED para a geladeira (PDF)** — o mesmo cartão em uma página A4 para imprimir e colar na geladeira, com campos para preencher à mão (banco, telefone do cartão, protocolo): `assets/med-card-pt.pdf`.
5. **Narração em áudio** — botões grandes de "ouvir" leem os cenários de treino e o cartão do MED em voz alta, nos três idiomas, usando a voz que já está no seu aparelho: nada é gravado, enviado ou baixado.

Desenho pensado para quem mais sofre tentativa de golpe: **letra grande, frases curtas, botões grandes** — acessibilidade como requisito, não enfeite.

## Rodar o verificador (referência em Python)

```bash
PYTHONPATH=src python -m pausa_pix check "central de segurança, urgente, faça um pix de segurança para a conta segura"
PYTHONPATH=src python -m pytest tests/ -q
```

## Limites honestos

Não recupera dinheiro, não fala com bancos, não substitui o MED nem a polícia. O verificador erra nos dois sentidos — por isso fala em **sinais**, nunca em veredito. Detalhes: `docs/design.pt-BR.md`.

## Documentos

- Desenho, evidências e limites: `docs/design.pt-BR.md` · English: `docs/design.md` · Español: `docs/design.es.md`
- Manifesto: `MANIFESTO.pt-BR.md`
- Roteiro: `docs/ROADMAP.md`

## Licença

AGPLv3. Site gerado de `tools/build_site.py`.
