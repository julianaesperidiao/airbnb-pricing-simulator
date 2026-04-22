from flask import Flask, render_template, request
import random

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/simular', methods=['POST'])
def simular():
    base_price = float(request.form['preco_atual'])
    days = int(request.form['dias'])
    base_occupancy = float(request.form['ocupacao']) / 100

    prices_to_test = [base_price * x for x in [0.8, 0.9, 1.0, 1.1, 1.2, 1.3]]

    best_price = base_price
    best_revenue = 0
    results = []

    # 📊 dados do gráfico
    curve_prices = []
    curve_revenues = []

    # 🧠 elasticidade (controle do modelo)
    elasticity = 0.25

    for price in prices_to_test:

        price_change = (price - base_price) / base_price

        occupancy = base_occupancy * (1 - price_change * elasticity)
        occupancy = max(0.1, min(0.95, occupancy))

        revenue = 0

        for _ in range(days):
            if random.random() < occupancy:
                revenue += price

        results.append((price, revenue))

        # 📊 curva
        curve_prices.append(round(price, 2))
        curve_revenues.append(revenue)

        if revenue > best_revenue:
            best_revenue = revenue
            best_price = price

    # 🧠 INSIGHT
    best_index = prices_to_test.index(best_price)

    if best_index == 0:
        insight = "Low pricing strategy performs best. Focus on occupancy."
    elif best_index == len(prices_to_test) - 1:
        insight = "Higher pricing increases revenue in this scenario."
    else:
        insight = "Balanced pricing strategy is optimal. Sweet spot detected."

    return render_template(
        'resultado.html',
        best_price=best_price,
        best_revenue=best_revenue,
        results=results,
        insight=insight,
        curve_prices=curve_prices,
        curve_revenues=curve_revenues
    )


if __name__ == '__main__':
    app.run(debug=True)