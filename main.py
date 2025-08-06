{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "59989281-d0ef-4439-9cf3-43036cea337c",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "📊 Average Daily Returns:\n",
      "Stocks: -0.016%\n",
      "Bonds: -0.028%\n",
      "ETF: -0.024%\n",
      "\n",
      "📉 Risk (Std Dev of Daily Returns):\n",
      "Stocks: 1.912%\n",
      "Bonds: 0.500%\n",
      "ETF: 1.495%\n",
      "\n",
      "🔗 Correlation Matrix:\n",
      "[[ 1.         -0.07343554 -0.1215584 ]\n",
      " [-0.07343554  1.          0.02690929]\n",
      " [-0.1215584   0.02690929  1.        ]]\n",
      "\n",
      "💰 Final Portfolio Value: $9376.45\n"
     ]
    }
   ],
   "source": [
    "import numpy as np\n",
    "\n",
    "np.random.seed(7)\n",
    "days = 252 #stock market year\n",
    "\n",
    "stock_returns = np.random.normal(loc = 0.0005, scale = 0.02, size = days)\n",
    "bond_returns = np.random.normal(loc = 0.0002, scale = 0.005, size = days)\n",
    "etf_returns = np.random.normal(loc = 0.0004, scale = 0.015, size = days)\n",
    "\n",
    "returns_all = np.array([stock_returns,bond_returns,etf_returns])\n",
    "\n",
    "mean_returns = np.mean(returns_all, axis=1)\n",
    "std_returns = np.std(returns_all, axis=1)\n",
    "correlation_matrix = np.corrcoef(returns_all)\n",
    "\n",
    "\n",
    "assets = [\"Stocks\", \"Bonds\", \"ETF\"]\n",
    "\n",
    "print(\"📊 Average Daily Returns:\")\n",
    "for asset, mean in zip(assets, mean_returns):\n",
    "    print(f\"{asset}: {mean*100:.3f}%\")\n",
    "\n",
    "print(\"\\n📉 Risk (Std Dev of Daily Returns):\")\n",
    "for asset, std in zip(assets, std_returns):\n",
    "    print(f\"{asset}: {std*100:.3f}%\")\n",
    "\n",
    "print(\"\\n🔗 Correlation Matrix:\")\n",
    "print(correlation_matrix)\n",
    "\n",
    "# Simulation of portfolio value with equal capital division\n",
    "initial_investment = 10000\n",
    "weights = np.array([0.4, 0.3, 0.3])  # share of each asset in portfolio\n",
    "daily_portfolio_returns = np.dot(weights, returns_all)\n",
    "portfolio_value = initial_investment * np.cumprod(1 + daily_portfolio_returns)\n",
    "\n",
    "print(f\"\\n💰 Final Portfolio Value: ${portfolio_value[-1]:.2f}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "e8dfe92e-c6ae-4732-a904-06bd430d6e2a",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.12.11"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
