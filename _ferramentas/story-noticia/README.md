# Story "<viu essa?>" da Zuelli

Modelo de story único (1080x1920) para compartilhar uma notícia recente que faça sentido para donos de pequenos negócios.

## Quando postar (precisa passar nos três)
1. A notícia afeta o dono de negócio: como ele é encontrado, como vende ou como atende online.
2. Tem fonte confiável: veículo conhecido ou anúncio oficial (Google, Meta/WhatsApp/Instagram, Sebrae, governo).
3. Dá para completar a frase "e o que isso muda para você é...".

No máximo uma por semana. Semana sem notícia boa = não posta.

## Regras de texto
- Título reescrito com palavras próprias (nunca copiar a manchete ou colar print da matéria).
- Sempre citar a fonte e a data.
- Nada de tom alarmista, nada de preços.
- Sem figurinha de interação por enquanto (poucos seguidores). O story fecha com um convite para o direct.
- Publicação: domingo às 9h.

## Gerar
    python3 gerar.py exemplo.json saida.png

Campos: titulo, fonte, data, muda, fechamento (opcional), fundo (escuro, turquesa ou claro).

Esta pasta não é publicada no site (ver .vercelignore).
