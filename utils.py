import streamlit as st
from datetime import datetime, timedelta
import pandas as pd
import numpy as np

def formatar_moeda(valor):
    """Formata valor em CVE"""
    return f"{valor:,.0f} CVE"

def status_color(status):
    """Retorna cor baseada no status"""
    cores = {
        'agendada': 'blue',
        'realizada': 'green',
        'cancelada': 'red',
        'falta': 'orange'
    }
    return cores.get(status, 'gray')

def obter_periodo_semana():
    """Retorna início e fim da semana atual"""
    hoje = datetime.now()
    inicio_semana = hoje - timedelta(days=hoje.weekday())
    fim_semana = inicio_semana + timedelta(days=6)
    return inicio_semana, fim_semana

def converter_numpy_para_python(valor):
    """Converte tipos numpy para tipos Python nativos"""
    if isinstance(valor, (np.integer, np.int64)):
        return int(valor)
    elif isinstance(valor, (np.floating, np.float64)):
        return float(valor)
    elif isinstance(valor, np.bool_):
        return bool(valor)
    return valor
