from App.config import CONVERSAO_MASSA_PARA_MG, CONVERSAO_VOLUME_PARA_ML
from datetime import date
from App.config import CONVERSAO_MASSA_PARA_MG, CONVERSAO_VOLUME_PARA_ML
import math

def calcular_dosagem(form_data, presets):
    alertas = []
    recomendacoes = []

    try:
        # --- Dados do paciente ---
        peso = float(form_data.get('weight'))
        idade = float(form_data.get('age'))
        dose_valor = float(form_data.get('pres_val'))
        dose_unidade = form_data.get('pres_unit')

        # --- Dados da medicação ---
        conc_massa_valor = float(form_data.get('conc_val', 0))
        conc_massa_unidade = form_data.get('conc_unit', 'mg')
        conc_vol_valor = float(form_data.get('conc_vol', 0))
        conc_vol_unidade = form_data.get('conc_vol_unit', 'ml')
        med_name = form_data.get('preset_med')
        forma = form_data.get('form', 'solucao')

        # Conversões
        dose_mg = dose_valor * CONVERSAO_MASSA_PARA_MG[dose_unidade]
        conc_mg = conc_massa_valor * CONVERSAO_MASSA_PARA_MG[conc_massa_unidade]
        conc_ml = conc_vol_valor * CONVERSAO_VOLUME_PARA_ML[conc_vol_unidade]

        if forma in ['solucao', 'gota'] and conc_mg == 0:
            return None, [], ["A concentração do medicamento não pode ser zero."]

        # --- Calcular volume ou quantidade ---
        volume_ml = gotas = ampolas = None
        comprimidos = capsulas = None
        excedente_mg = 0

        if forma in ['solucao', 'gota']:
            volume_ml = (dose_mg * conc_ml) / conc_mg
            gotas = round(volume_ml * 20)
            ampolas = round(volume_ml / conc_ml, 2)
        elif forma == 'comprimido':
            # quantidade de comprimidos necessária
            comprimido_mg = conc_mg
            n_comprimidos = math.ceil(dose_mg / comprimido_mg)
            comprimidos = n_comprimidos
            dose_real = n_comprimidos * comprimido_mg
            excedente_mg = dose_real - dose_mg
        elif forma == 'capsula':
            capsula_mg = conc_mg
            n_capsulas = math.ceil(dose_mg / capsula_mg)
            capsulas = n_capsulas
            dose_real = n_capsulas * capsula_mg
            excedente_mg = dose_real - dose_mg

        # --- Alertas ---
        alert_type = 'ok'
        if med_name in presets:
            med = presets[med_name]
            max_por_peso = med.get("max_mg_per_kg")
            max_total = med.get("max_total_mg")
            idade_min = med.get("min_age")
            if max_por_peso and dose_mg > max_por_peso * peso:
                alertas.append(f"Dose muito alta para o peso do paciente ({peso} kg). Máx permitido: {max_por_peso*peso} mg.")
            if max_total and dose_mg > max_total:
                alertas.append(f"Dose prescrita ({dose_mg} mg) acima do limite máximo recomendado ({max_total} mg).")
            if idade_min and idade < idade_min:
                alertas.append(f"Idade do paciente ({idade} anos) inferior à idade mínima para {med_name} ({idade_min} anos).")
            if med.get("observacoes"):
                recomendacoes.append(med["observacoes"])

        if alertas:
            alert_type = 'critico'
        elif excedente_mg > 0:
            alert_type = 'excedente'

        # --- Resultado ---
        resultado = {
            "paciente": form_data.get('patient_name', 'Desconhecido'),
            "via": form_data.get('route', 'oral'),
            "forma": forma,
            "volume_ml": round(volume_ml,2) if volume_ml else None,
            "gotas": gotas,
            "ampolas": ampolas,
            "comprimidos": comprimidos,
            "capsulas": capsulas,
            "excedente_mg": round(excedente_mg,2),
            "alert_type": alert_type
        }

        # --- Explicação passo a passo ---
        explicacao = [
            f"Paciente: {resultado['paciente']} | Idade: {idade} anos | Peso: {peso} kg",
            f"Medicamento: {med_name} | Via: {resultado['via']} | Forma: {forma}",
            f"Dose prescrita: {dose_valor} {dose_unidade} = {dose_mg} mg",
        ]
        if forma in ['solucao', 'gota']:
            explicacao.append(f"Concentração: {conc_massa_valor} {conc_massa_unidade} / {conc_vol_valor} {conc_vol_unidade}")
            explicacao.append(f"Volume calculado: {resultado['volume_ml']} ml | {resultado['gotas']} gotas | {resultado['ampolas']} ampola(s)")
        elif forma == 'comprimido':
            explicacao.append(f"Comprimidos necessários: {comprimidos} | Dose final: {dose_mg + excedente_mg} mg")
        elif forma == 'capsula':
            explicacao.append(f"Cápsulas necessárias: {capsulas} | Dose final: {dose_mg + excedente_mg} mg")
        if recomendacoes:
            explicacao.append(f"Recomendações: {', '.join(recomendacoes)}")

        return resultado, explicacao, alertas

    except (ValueError, TypeError, KeyError):
        return None, [], ["Erro nos dados de entrada. Verifique os campos."]
