from flask import Blueprint, render_template, request, redirect, url_for
from App.services.calculadora import calcular_dosagem
from App.services.hospital_data import gerar_dados_hospital
from App.models.medicamentos import Medicamento
from flask_login import login_required

rotas = Blueprint("rotas", __name__)

# --- Rotas Flask ---
@rotas.route("/dashboard")
@login_required
def dashboard():
    dados = gerar_dados_hospital()
    return render_template("dashboard.html", dados=dados)

@rotas.route("/about")
def about():
    return render_template("about.html")


@rotas.route("/")
def home():
    return render_template("home.html")


@rotas.route("/calculadora", methods=['GET', 'POST'])
def calculadora():
    presets = get_presets()
    if request.method == 'POST':
        preset_name = request.form.get('preset_med')
        preset = presets.get(preset_name) if preset_name != 'custom' else None
        forma = request.form.get('form')

        # Se for comprimido ou cápsula, calculo em unidades
        modo_unidade = forma in ['comprimido', 'capsula'] and preset is not None

        resultado, explicacao, alertas = calcular_dosagem(
            request.form,
            presets
        )

        return render_template(
            "calculadorapag.html",
            presets=presets,
            result=resultado,
            explanation=explicacao,
            alertas=alertas
        )

    return render_template("calculadorapag.html", presets=presets)


def get_presets():
    return {med.nome: med.to_dict() for med in Medicamento.query.all()}


