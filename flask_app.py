from flask import Flask, jsonify
import requests
from bs4 import BeautifulSoup
import re

app = Flask(__name__)

@app.route('/')
def home():
    return "API BCB Online"

@app.route('/api/bcb')
def get_bcb_data():
    try:
        url = "https://www.bcb.gob.bo/valor_referencial_venta_svg.php"
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')
        texto = soup.get_text()

        # Regex para los datos exactos que pediste
        cotizacion = re.search(r"Bs\s*(\d+,\d+)", texto)
        fecha = re.search(r"FECHA DE PUBLICACIÓN:\s*(.*)", texto)

        return jsonify({
            "titulo": "Última cotización",
            "valor": f"Bs {cotizacion.group(1)}/$us" if cotizacion else "No hallado",
            "fecha": f"FECHA DE PUBLICACIÓN: {fecha.group(1).strip()}" if fecha else "No hallada"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500
