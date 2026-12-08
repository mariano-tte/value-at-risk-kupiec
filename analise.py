"""Value at Risk (99%, 1 dia) com GARCH e backtesting de Kupiec.

Dados: S&P 500 do pacote arch, sem download.
Observação: o VaR usa os parâmetros do ajuste em amostra completa; o backtest
é, portanto, otimista. Um backtest rigoroso exigiria reajuste em janela móvel.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from arch import arch_model
from arch.data import sp500
from scipy import stats

preco = sp500.load()["Adj Close"]
retorno = 100 * np.log(preco).diff().dropna()
ajuste = arch_model(retorno, vol="GARCH", p=1, q=1, dist="normal").fit(disp="off")

alfa = 0.01
z = stats.norm.ppf(alfa)
sigma = ajuste.conditional_volatility
mu = ajuste.params["mu"]
var = -(mu + z * sigma)                     # VaR positivo = perda potencial em %
violacoes = retorno < -var                  # perda real maior que o VaR

n, x = len(retorno), int(violacoes.sum())
pi_hat = x / n
# Estatística de razão de verossimilhança de Kupiec (cobertura incondicional)
lr = -2 * (
    (n - x) * np.log(1 - alfa) + x * np.log(alfa)
    - ((n - x) * np.log(1 - pi_hat) + x * np.log(pi_hat))
)
p_valor = 1 - stats.chi2.cdf(lr, df=1)

resultado = pd.DataFrame({
    "observacoes": [n],
    "violacoes": [x],
    "taxa_observada_%": [100 * pi_hat],
    "taxa_esperada_%": [100 * alfa],
    "LR_kupiec": [lr],
    "p_valor": [p_valor],
})
print(resultado.T.to_string(header=False))

Path("saidas").mkdir(exist_ok=True)
resultado.to_csv("saidas/backtest_kupiec.csv", index=False)
