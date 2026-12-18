
from flask import Flask, render_template, jsonify, request
import os

app = Flask(__name__, template_folder='templates')

@app.get('/')
def home():
    return """
<h1>STOCK AI</h1>
<p>La plateforme fonctionne !</p>
"""

@app.get('/api/status')
def status():
    return jsonify({
        "name": "STOCK AI",
        "mode": "simulation",
        "message": "Données de démonstration."
    })

@app.post('/api/portfolio')
def portfolio():
    data = request.get_json(silent=True) or {}
    symbol = str(data.get('symbol', 'DEMO')).upper()[:12]

    try:
        quantity = max(0, min(float(data.get('quantity', 1)), 1000000))
    except (TypeError, ValueError):
        return jsonify({"error": "Quantité invalide"}), 400

    return jsonify({
        "symbol": symbol,
        "quantity": quantity,
        "note": "Simulation uniquement."
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))

