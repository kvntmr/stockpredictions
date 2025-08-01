import yfinance 
import numpy
from scipy.interpolate import CubicSpline
ticker = "^DJI"
data = yfinance.download(ticker, period="14d", interval="1d")
prices = data["Close"].values
days = numpy.arange(len(prices))
spline = CubicSpline(days, prices)
t0 = days[-1]
f_t0 = float(spline(t0))
f1_t0 = float(spline.derivative(1)(t0))
f2_t0 = float(spline.derivative(2)(t0))
f3_t0 = float(spline.derivative(3)(t0))
print(f"Day: {t0}")
print(f"Price at t0: ${f_t0:.2f}")
print(f"f'(t0) (velocity): {f1_t0:.2f}")
print(f"f''(t0) (acceleration): {f2_t0:.2f}")

h = 0.5 #Any number can go here, but how much would you trust the calculation if h is too high?
predicted_price = f_t0 + f1_t0 * h + (f2_t0 / 2) * h**2

print(f"Predicted price delta t: ${predicted_price:.2f}")
print(f"Expected dollar change: ${predicted_price - f_t0:.2f}")