#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
PRUEBA PILOTO - SCRAPING DE @DANNYSFOOD
Valida la funcionalidad del módulo instagram_scraper
"""

import sys
from instagram_scraper import InstagramScraper, convertir_datos_para_sistema_experto
from instagram_config import ConfiguradorInstagram
from Marketing_System import SistemaExpertoMarketing

def prueba_scraping_dannys_food():
    """
    Realiza prueba piloto con el perfil @dannysfood
    """
    
    print("\n" + "="*80)
    print("🧪 PRUEBA PILOTO - SCRAPING DE @DANNYSFOOD")
    print("="*80)
    
    # ════════════════════════════════════════════════════════════════════════════
    # PASO 1: OBTENER CREDENCIALES
    # ════════════════════════════════════════════════════════════════════════════
    
    print("\n📱 PASO 1: AUTENTICACIÓN EN INSTAGRAM")
    print("-"*80)
    
    # Intentar cargar credenciales guardadas
    usuario, contraseña = ConfiguradorInstagram.cargar_credenciales()
    
    if not usuario:
        print("ℹ️ No hay credenciales guardadas")
        print("⚠️ Necesitas credenciales válidas de Instagram para continuar")
        print("\nOpciones:")
        print("  1. Proporciona tus credenciales si tienes cuenta personal")
        print("  2. Crea una cuenta de prueba para desarrollo")
        print("\n✅ Las credenciales se pueden guardar localmente para futuras ejecuciones\n")
        
        solicitar = input("¿Deseas ingresar credenciales? (s/n): ").lower().strip()
        
        if solicitar == 's':
            usuario, contraseña = ConfiguradorInstagram.solicitar_credenciales()
        else:
            print("❌ Sin credenciales no se puede continuar")
            return False
    
    # ════════════════════════════════════════════════════════════════════════════
    # PASO 2: INICIALIZAR SCRAPER
    # ════════════════════════════════════════════════════════════════════════════
    
    print("\n🔐 PASO 2: INICIALIZACIÓN DEL SCRAPER")
    print("-"*80)
    
    try:
        scraper = InstagramScraper(
            username=usuario,
            password=contraseña,
            session_file="instagram_session.json"
        )
        
        if not scraper.is_logged_in:
            print("❌ No se pudo inicializar sesión")
            return False
            
    except Exception as e:
        print(f"❌ Error al inicializar scraper: {e}")
        print("   Verifica que instagrapi esté instalado: pip install instagrapi")
        return False
    
    # ════════════════════════════════════════════════════════════════════════════
    # PASO 3: OBTENER DATOS DE @DANNYSFOOD
    # ════════════════════════════════════════════════════════════════════════════
    
    print("\n📊 PASO 3: OBTENIENDO DATOS DE @DANNYSFOOD")
    print("-"*80)
    
    target_username = "dannysfood"
    
    try:
        datos_ig = scraper.obtener_perfil(target_username)
        
        if not datos_ig:
            print(f"❌ No se pudieron obtener datos de @{target_username}")
            return False
        
        print(f"\n✅ Datos obtenidos exitosamente")
        print("\n📈 INFORMACIÓN DEL PERFIL:")
        print("-"*80)
        print(f"👤 Nombre: {datos_ig.get('nombre')}")
        print(f"📱 Usuario: @{datos_ig.get('username')}")
        print(f"📝 Bio: {datos_ig.get('bio')}")
        print(f"👥 Seguidores: {datos_ig.get('seguidores'):,}")
        print(f"👉 Siguiendo: {datos_ig.get('siguiendo'):,}")
        print(f"📸 Posts: {datos_ig.get('num_posts')}")
        print(f"✔️ Verificado: {'✅ Sí' if datos_ig.get('es_verificado') else '❌ No'}")
        print(f"🔒 Privado: {'🔒 Sí' if datos_ig.get('es_privado') else '🌐 No'}")
        print(f"💼 Profesional: {'✅ Sí' if datos_ig.get('es_profesional') else '❌ No'}")
        
        # Datos de análisis de contenido
        if 'engagement_rate' in datos_ig:
            print(f"\n💬 ANÁLISIS DE CONTENIDO:")
            print("-"*80)
            print(f"Engagement Rate: {datos_ig.get('engagement_rate')}%")
            print(f"Posts/Semana: {datos_ig.get('frecuencia_publica')}")
            print(f"Likes promedio: {int(datos_ig.get('contenido_promedio_likes', 0)):,}")
            print(f"Comentarios promedio: {int(datos_ig.get('contenido_promedio_comentarios', 0))}")
            print(f"Usa Reels: {'✅ Sí' if datos_ig.get('usa_reels') else '❌ No'}")
            print(f"Usa Carruseles: {'✅ Sí' if datos_ig.get('usa_carruseles') else '❌ No'}")
            print(f"Usa Videos: {'✅ Sí' if datos_ig.get('usa_videos') else '❌ No'}")
            print(f"Usa Fotos: {'✅ Sí' if datos_ig.get('usa_fotos') else '❌ No'}")
            
            if datos_ig.get('fecha_ultimo_post'):
                print(f"Último post: hace {datos_ig.get('dias_sin_publicar')} días")
        
    except Exception as e:
        print(f"❌ Error al obtener datos: {e}")
        print("   Posibles razones:")
        print("   - La cuenta @dannysfood podría ser privada")
        print("   - Instagram bloqueó temporalmente la IP")
        print("   - Credenciales incorrectas")
        return False
    
    # ════════════════════════════════════════════════════════════════════════════
    # PASO 4: CONVERTIR PARA SISTEMA EXPERTO
    # ════════════════════════════════════════════════════════════════════════════
    
    print("\n🔄 PASO 4: CONVERSIÓN PARA SISTEMA EXPERTO")
    print("-"*80)
    
    datos_experto = convertir_datos_para_sistema_experto(datos_ig)
    
    print(f"✅ Datos convertidos exitosamente")
    print(f"\nNicho detectado: {datos_experto.get('niche')}")
    print(f"Engagement Rate: {datos_experto.get('engagement_rate')}%")
    print(f"Frecuencia de publicación: {datos_experto.get('frecuencia_publica')} posts/semana")
    
    # ════════════════════════════════════════════════════════════════════════════
    # PASO 5: ANÁLISIS CON SISTEMA EXPERTO
    # ════════════════════════════════════════════════════════════════════════════
    
    print("\n🧠 PASO 5: ANÁLISIS CON SISTEMA EXPERTO EN MARKETING")
    print("-"*80)
    
    try:
        sistema = SistemaExpertoMarketing()
        sistema.analizar_perfil(datos_experto)
        sistema.generar_recomendaciones()
        sistema.mostrar_plan_accion()
        
    except Exception as e:
        print(f"❌ Error al generar recomendaciones: {e}")
        return False
    
    # ════════════════════════════════════════════════════════════════════════════
    # PASO 6: RESUMEN Y EXPORTAR
    # ════════════════════════════════════════════════════════════════════════════
    
    print("\n📄 PASO 6: EXPORTAR RESULTADOS")
    print("-"*80)
    
    # Exportar datos en JSON
    import json
    
    resultado_completo = {
        "fecha_analisis": str(pd.Timestamp.now()) if 'pd' in globals() else str(__import__('datetime').datetime.now()),
        "datos_instagram": datos_ig,
        "datos_sistema_experto": datos_experto,
        "recomendaciones": sistema.recomendaciones
    }
    
    archivo_reporte = f"analisis_dannysfood.json"
    
    try:
        with open(archivo_reporte, 'w', encoding='utf-8') as f:
            json.dump(resultado_completo, f, ensure_ascii=False, indent=2)
        print(f"✅ Reporte guardado en: {archivo_reporte}")
    except Exception as e:
        print(f"⚠️ Error al guardar reporte: {e}")
    
    # ════════════════════════════════════════════════════════════════════════════
    # RESUMEN FINAL
    # ════════════════════════════════════════════════════════════════════════════
    
    print("\n" + "="*80)
    print("✅ PRUEBA PILOTO COMPLETADA EXITOSAMENTE")
    print("="*80)
    print("\n📊 RESUMEN:")
    print(f"  • Perfil analizado: @{datos_experto.get('username')}")
    print(f"  • Tipos identificados: {', '.join(sistema.recomendaciones['tipos_perfil'])}")
    print(f"  • Recomendaciones generadas: {len(sistema.recomendaciones['posicionamiento']) + len(sistema.recomendaciones['engagement']) + len(sistema.recomendaciones['marca']) + len(sistema.recomendaciones['contenido'])}")
    print(f"  • Reporte guardado: {archivo_reporte}")
    print("\n💡 PRÓXIMOS PASOS:")
    print("  1. Revisar las recomendaciones para @dannysfood")
    print("  2. Implementar cambios prioritarios")
    print("  3. Analizar otros perfiles competidores")
    print("  4. Crear dashboard de seguimiento")
    print("\n" + "="*80 + "\n")
    
    return True


def prueba_rapida_sin_scraping():
    """
    Prueba rápida sin scraping (para desarrollo sin credenciales)
    """
    print("\n" + "="*80)
    print("🧪 PRUEBA RÁPIDA - SIN SCRAPING (DATOS SIMULADOS)")
    print("="*80)
    
    # Datos simulados de @dannysfood
    datos_simulados = {
        "nombre": "Dannysfood",
        "username": "dannysfood",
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
        "contenido_personal": 35,
        "tiene_enlace_tienda": True
    }
    
    print("\n📊 Analizando @dannysfood (datos simulados)...")
    
    sistema = SistemaExpertoMarketing()
    sistema.analizar_perfil(datos_simulados)
    sistema.generar_recomendaciones()
    sistema.mostrar_plan_accion()
    
    print("\n✅ Prueba completada")


if __name__ == "__main__":
    import datetime as pd  # Para simular pandas.Timestamp
    
    print("\n🚀 INICIO DE PRUEBA PILOTO\n")
    
    # Verificar si hay credenciales o preguntar
    usuario, contraseña = ConfiguradorInstagram.cargar_credenciales()
    
    if usuario:
        print(f"✅ Credenciales detectadas para: {usuario}")
        usar_scraping = input("¿Usar scraping real? (s/n): ").lower().strip()
    else:
        usar_scraping = input("¿Tienes credenciales de Instagram? (s/n): ").lower().strip()
    
    if usar_scraping == 's':
        éxito = prueba_scraping_dannys_food()
        if not éxito:
            print("\n⚠️ Ejecutando prueba rápida con datos simulados...")
            prueba_rapida_sin_scraping()
    else:
        print("\n💡 Ejecutando prueba rápida con datos simulados...")
        prueba_rapida_sin_scraping()
