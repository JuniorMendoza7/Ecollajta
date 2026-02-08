import math

def analizar_produccion(lambda_val, mu_val, s_val):
    # K = s * mu (Capacidad total)
    capacidad_k = s_val * mu_val
    
    # rho = lambda / (s * mu) (Factor de utilización)
    utilizacion_rho = lambda_val / (s_val * mu_val)
    
    # --- Cálculos avanzados de Teoría de Colas M/M/s ---
    # Probabilidad de que el sistema esté vacío (P0) - Simplificado para S servidores
    # Esta métrica es vital para entender el tiempo de ocio de los moldes
    
    if utilizacion_rho < 1.0:
        estado, color = "SISTEMA ESTABLE", "green"
        # Tiempo promedio que una mezcla espera para entrar a un molde (Wq)
        # Aproximación del modelo para la lógica de visualización
        wq = (utilizacion_rho**2) / (lambda_val * (1 - utilizacion_rho)) if lambda_val > 0 else 0
        tiempo_total = wq + (1/mu_val)
    else:
        estado, color = "SISTEMA COLAPSADO", "red"
        wq = "Infinito"
        tiempo_total = "Infinito"
    
    return {
        'k': round(capacidad_k, 3),
        'rho': round(utilizacion_rho, 3),
        'estado': estado,
        'color': color,
        'l': lambda_val,
        'm': mu_val,
        's': s_val,
        'wq': round(wq, 2) if isinstance(wq, float) else wq,
        'w': round(tiempo_total, 2) if isinstance(tiempo_total, float) else tiempo_total
    }

import math

def calcular_planificacion_inversa(meta_macetas, tiempo_limite_min, kg_persona, min_persona, peso_maceta_g=80):
    """
    Calcula los recursos necesarios (Materia Prima y Personal) basándose en una meta de producción
    y en el rendimiento real de los trabajadores (kg/min).
    """
    
    # 1. CÁLCULO DE CAPACIDAD REAL DE MOLIDO (TASA HUMANA)
    # Convertimos la entrada del usuario a una velocidad estándar (kg/min)
    # Ejemplo: Si muele 1 kg en 15 min -> 0.066 kg/min
    velocidad_persona_kg_min = kg_persona / min_persona if min_persona > 0 else 0
    
    # 2. TOTAL MATERIA PRIMA NECESARIA
    total_gramos = meta_macetas * peso_maceta_g
    total_kg = total_gramos / 1000
    
    # 3. CÁLCULO DE PERSONAS PARA EL TIEMPO LÍMITE (URGENCIA)
    # ¿Cuántos kg se deben moler por minuto para acabar EXACTAMENTE en el tiempo límite?
    demanda_kg_min = total_kg / tiempo_limite_min if tiempo_limite_min > 0 else 0
    
    # Fórmula: Personas = Demanda Total / Velocidad de una sola persona
    # Usamos ceil para redondear hacia arriba (no puedes contratar a 1.5 personas, necesitas 2)
    personas_necesarias_urgencia = math.ceil(demanda_kg_min / velocidad_persona_kg_min) if velocidad_persona_kg_min > 0 else 0
    
    # 4. CÁLCULO PARA JORNADA DE 8 HORAS (ESTÁNDAR INDUSTRIAL)
    # Tiempo disponible = 8 horas * 60 min = 480 min
    tiempo_jornada = 480
    demanda_jornada_kg_min = total_kg / tiempo_jornada
    molinos_jornada_8h = math.ceil(demanda_jornada_kg_min / velocidad_persona_kg_min) if velocidad_persona_kg_min > 0 else 0

    # 5. CÁLCULO LAMBDA PARA SIMULACIÓN (TASA DE LLEGADA)
    # ¿Cuántas macetas por minuto necesito para cumplir la meta?
    lambda_objetivo = meta_macetas / tiempo_limite_min if tiempo_limite_min > 0 else 0
    
    # ¿Cada cuánto tiempo debe estar lista una mezcla? (1 / Lambda)
    tiempo_entre_llegadas = 1 / lambda_objetivo if lambda_objetivo > 0 else 0

    return {
        'meta': meta_macetas,
        'tiempo_limite': tiempo_limite_min,
        'kg_total': total_kg,
        'lambda_calculado': round(lambda_objetivo, 3),
        'tiempo_mezcla_ideal': round(tiempo_entre_llegadas, 2),
        
        # Nuevos datos calculados
        'personas_urgencia': personas_necesarias_urgencia,
        'molinos_8h': molinos_jornada_8h,
        'capacidad_persona_texto': f"{kg_persona} kg en {min_persona} min",
        'velocidad_real_g_min': round(velocidad_persona_kg_min * 1000, 1) # g/min para mostrar
    }

def analizar_produccion(lambda_val, mu_val, s_val):
    """
    Simula el comportamiento del sistema de colas M/M/s
    """
    # Capacidad Total del Sistema (K)
    capacidad_k = s_val * mu_val
    
    # Factor de Utilización (Rho)
    # Evitamos división por cero
    if (s_val * mu_val) > 0:
        utilizacion_rho = lambda_val / (s_val * mu_val)
    else:
        utilizacion_rho = 0

    # Cálculo de Espera en Cola (Wq) - Fórmula aproximada M/M/s
    if lambda_val > 0 and utilizacion_rho < 1:
        # Fórmula simplificada para propósitos de simulación rápida
        wq = (utilizacion_rho**2) / (lambda_val * (1 - utilizacion_rho))
        wq = round(wq, 2)
    else:
        wq = "Infinito" # Si Rho >= 1, la cola crece infinitamente
    
    # Definimos estado y color para la interfaz
    estado = "ESTABLE" if utilizacion_rho < 1 else "COLAPSADO"
    color = "green" if utilizacion_rho < 1 else "red"

    return {
        'rho': round(utilizacion_rho, 3),
        'k': round(capacidad_k, 3),
        'l': lambda_val,
        'm': mu_val,
        's': s_val,
        'wq': wq,
        'estado': estado,
        'color': color
    }