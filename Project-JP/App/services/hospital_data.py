from App.models.setores import Setor
from App.models.leitos import Leito
from App.models.pacientes import Paciente
from App.models.dosagens import Dosagem
from App.models.medicamentos import Medicamento
from App import db

def gerar_dados_hospital():
    setores = Setor.query.all()

    dados_setores = {}
    pacientes_lista = []

    for setor in setores:
        leitos_total = len(setor.leitos)
        leitos_ocupados = sum(1 for leito in setor.leitos if leito.paciente is not None)
        pacientes_setor = [leito.paciente for leito in setor.leitos if leito.paciente]

        dados_setores[setor.nome] = {
            "total_leitos": leitos_total,
            "ocupados": leitos_ocupados,
            "livres": leitos_total - leitos_ocupados
        }

        for p in pacientes_setor:
            # Pegando dosagens pendentes
            dosagens_pendentes = Dosagem.query.filter_by(paciente_id=p.id).all()
            medicacao_pendente = any(d.quantidade_mg and d.frequencia_horas for d in dosagens_pendentes)  # Exemplo simples
            med_nome = dosagens_pendentes[0].medicamento.nome if dosagens_pendentes else None

            pacientes_lista.append({
                "id": p.id,
                "nome": p.nome,
                "idade": p.calcular_idade(),
                "peso": p.peso_kg,
                "setor": setor.nome,
                "leito": next(l.numero for l in setor.leitos if l.paciente_id == p.id),
                "medicacao_pendente": medicacao_pendente,
                "medicacao": med_nome
            })

    return {
        "total_pacientes": len(pacientes_lista),
        "leitos_ocupados": sum(v["ocupados"] for v in dados_setores.values()),
        "pacientes_setor": dados_setores,
        "medicacoes_pendentes": sum(1 for p in pacientes_lista if p["medicacao_pendente"]),
        "fila_medicao": 0,  # Se quiser, pode calcular fila de medicação
        "pacientes": pacientes_lista,
        "novas_prescricoes": sum(1 for p in pacientes_lista if p["medicacao_pendente"]),
        "consultas_hoje": 0,  # Pode implementar filtro por data se houver agendamento
        "medico": {
            "nome": "Dr. João Silva",
            "especialidade": "Clínico Geral",
            "foto": "/static/img/medico.png"
        }
    }
