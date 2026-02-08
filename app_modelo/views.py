from django.shortcuts import render
from .logic.matematica import analizar_produccion

def vista_modelo(request):
    resultado = None
    if request.method == "POST":
        try:
            # Capturamos solo los 3 datos principales
            l = float(request.POST.get('lambda'))
            m = float(request.POST.get('mu'))
            s = int(request.POST.get('servidores'))
            
            resultado = analizar_produccion(l, m, s)
        except (ValueError, TypeError):
            pass 
    return render(request, 'index.html', {'res': resultado})

from django.shortcuts import render
from .logic.matematica import calcular_planificacion_inversa, analizar_produccion

def vista_modelo(request):
    res_plan = None
    res_sim = None
    
    # Valores por defecto para que el formulario no aparezca vacío al inicio
    defaults = {
        'meta': 60, 'tiempo': 60, 'kg_pers': 1.0, 'min_pers': 15.0, 
        't_desmolde': 6.0, 'moldes': 2
    }
    
    if request.method == "POST":
        try:
            # 1. Datos de Meta
            meta = int(request.POST.get('meta_cantidad'))
            tiempo_limite = float(request.POST.get('tiempo_limite'))
            
            # 2. Datos de Capacidad Humana (NUEVO)
            kg_persona = float(request.POST.get('capacidad_kg'))
            min_persona = float(request.POST.get('capacidad_min'))
            
            # 3. Datos de Máquinas
            t_desmolde = float(request.POST.get('tiempo_desmolde'))
            moldes = int(request.POST.get('servidores'))
            
            # Actualizamos defaults para que se mantengan en pantalla
            defaults.update({
                'meta': meta, 'tiempo': tiempo_limite, 
                'kg_pers': kg_persona, 'min_pers': min_persona,
                't_desmolde': t_desmolde, 'moldes': moldes
            })

            # Lógica
            res_plan = calcular_planificacion_inversa(meta, tiempo_limite, kg_persona, min_persona)
            
            # Simulación
            mu = 1 / t_desmolde
            res_sim = analizar_produccion(res_plan['lambda_calculado'], mu, moldes)
            
        except (ValueError, TypeError, ZeroDivisionError):
            pass

    return render(request, 'index.html', {
        'plan': res_plan, 
        'sim': res_sim,
        'form': defaults
    })