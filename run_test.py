#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from Marketing_System import SistemaExpertoMarketing


def test_sistema():
    sistema = SistemaExpertoMarketing()

    print("\n🔍 ANALIZANDO PERFIL: INFLUENCER EN GASTRONOMÍA\n")

    perfil1 = {
        "nombre": "Dannys Food",
        "niche": "gastronomia",
        "seguidores": 125000,
        "engagement_rate": 4.8,
        "tasa_respuesta_comentarios": 60,
        "frecuencia_publica": 5,
        "usa_hashtags": True,
        "usa_stories": True,
        "reels": True,
        "tipo_contenido_variado": True,
        "identidad_visual_clara": True,
        "bio_descripcion_clara": True,
        "perfil_verificado": True,
        "tiene_enlace_bio": True,
        "contenido_educativo": True,
        "user_generated_content": True,
        "contenido_personal": 40,
        "tiene_enlace_tienda": False,
    }

    sistema.analizar_perfil(perfil1)
    sistema.generar_recomendaciones()
    sistema.mostrar_plan_accion()
    return True


if __name__ == "__main__":
    try:
        test_sistema()
        print("✅ Prueba completada exitosamente")
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
