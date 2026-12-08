# Value at Risk e backtesting de Kupiec

Cálculo do Value at Risk (VaR) de 1 dia a 99% para o S&P 500 com GARCH(1,1) e teste de cobertura de Kupiec.

## Pergunta

O VaR calculado cobre a frequência de perdas que ele promete cobrir?

## Dados

Série do S&P 500 incluída no pacote `arch`. Não requer download.

## Metodologia

- GARCH(1,1) com inovações normais.
- VaR de 1 dia a 99%: `-(mu + z_0,01 × sigma_t)`.
- Backtesting: contagem de violações (perda real acima do VaR) e teste de razão de verossimilhança de Kupiec.

## Resultados

- Taxa observada de violações: **2,0%**, contra 1% esperado.
- Estatística LR de Kupiec: 39,9 (p < 0,001). **O modelo rejeita a cobertura**: o VaR subestima a cauda das perdas.

## Limitações

- Os parâmetros são estimados na amostra completa, então o backtest é **otimista**. Um backtest rigoroso exigiria reestimar o modelo em janela móvel, o que aumentaria a taxa de violações.
- Distribuição normal subestima caudas pesadas; uma t de Student seria a próxima especificação natural.

## Estrutura

- `analise.py`: script completo.
- `saidas/backtest_kupiec.csv`: resultado do teste.

## Como reproduzir

```bash
pip install -r requirements.txt
python analise.py
```
