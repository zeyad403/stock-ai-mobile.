from flask import Flask, render_template, jsonify, request
import os

https://publicity-imaginative-bear.abasthan.app

@app.get('/')
def home():
    return render_template('index.html')

@app.get('/api/status')
def status():
    return jsonify({"name": "STOCK AI", "mode": "simulation", "message": "Données de démonstration. Aucune transaction réelle."})

@app.post('/api/portfolio')
def portfolio():
    data = request.get_json(silent=True) or {}
    symbol = str(data.get('symbol', 'DEMO')).upper()[:12]
    quantity = data.get('quantity', 1)
    try:
        quantity = max(0, min(float(quantity), 1000000))
    except (TypeError, ValueError):
        return jsonify({"error": "Quantité invalide"}), 400
    return jsonify({"symbol": symbol, "quantity": quantity, "note": "Simulation uniquement; aucune transaction n'a été effectuée."})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
