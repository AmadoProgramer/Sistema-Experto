#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
ANALIZADOR INTERACTIVO DE PERFIL DE INSTAGRAM
Sistema Experto en Marketing Digital y Diseño de Marca Personal
"""

import subprocess
import sys

# ============================================================================
# VALIDACIÓN DE DEPENDENCIAS REQUERIDAS
# ============================================================================

def verificar_dependencia(modulo: str, paquete: str = None) -> bool:
    """Verifica si un módulo está instalado"""
    try:
        __import__(modulo)
        return True
    except ImportError:
        return False

def instalar_dependencia(paquete: str) -> bool:
    """Instala una dependencia usando pip"""
    try:
        print(f"  📦 Instalando {paquete}...", end=" ", flush=True)
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", paquete, "-q"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        print("✅")
        return True
    except Exception as e:
        print(f"❌")
        return False

def validar_dependencias_requeridas():
    """Valida e instala dependencias requeridas"""
    print("\n" + "="*80)
    print("🔍 VALIDANDO DEPENDENCIAS REQUERIDAS...")
    print("="*80)
    
    dependencias_requeridas = [
        ("requests", "requests"),
        ("instagrapi", "instagrapi"),
    ]
    
    todas_instaladas = True
    
    for modulo, paquete in dependencias_requeridas:
        if verificar_dependencia(modulo):
            print(f"✅ {paquete:<20} - OK")
        else:
            print(f"❌ {paquete:<20} - NO ENCONTRADO")
            todas_instaladas = False
            
            # Intentar instalar automáticamente
            if instalar_dependencia(paquete):
                print(f"   ✅ {paquete} instalado correctamente")
            else:
                print(f"   ⚠️ Error al instalar {paquete}")
    
    if not todas_instaladas:
        print("\n" + "="*80)
        print("⚠️ ALGUNAS DEPENDENCIAS FALTAN")
        print("="*80)
        print("\nInstálalas manualmente con:")
        print("  pip install -r requirements.txt")
        print("\nO una por una:")
        for modulo, paquete in dependencias_requeridas:
            if not verificar_dependencia(modulo):
                print(f"  pip install {paquete}")
        print("\nLuego ejecuta el programa de nuevo:")
        print("  python3 interactive_analyzer.py")
        print("="*80)
        sys.exit(1)
    
    print("\n✅ Todas las dependencias requeridas están disponibles")
    print("="*80 + "\n")

# Validar dependencias antes de importar
validar_dependencias_requeridas()

# Ahora sí, importar módulos
from Marketing_System import SistemaExpertoMarketing

# Intentar importar módulo de scraping
try:
    from instagram_scraper import InstagramScraper, convertir_datos_para_sistema_experto
    from instagram_config import ConfiguradorInstagram
    SCRAPER_DISPONIBLE = True
except ImportError:
    SCRAPER_DISPONIBLE = False

def obtener_entrada_numerica(mensaje, minimo=0, maximo=None, es_decimal=False):
    """Obtiene una entrada numérica válida del usuario (acepta comas y puntos)"""
    while True:
        try:
            entrada = input(mensaje).strip()
            # Convertir coma a punto (formato español)
            entrada = entrada.replace(',', '.')
            
            if es_decimal:
                valor = float(entrada)
            else:
                valor = int(float(entrada))
            
            if valor < minimo:
                print(f"❌ El valor debe ser mayor o igual a {minimo}")
                continue
            if maximo and valor > maximo:
                print(f"❌ El valor máximo es {maximo}")
                continue
            return valor
        except ValueError:
            print("❌ Por favor, ingresa un número válido (puedes usar ',' o '.' como separador decimal)")

def obtener_entrada_si_no(mensaje):
    """Obtiene una respuesta Si/No del usuario"""
    while True:
        respuesta = input(mensaje).lower().strip()
        if respuesta in ['s', 'si', 'sí', 'y', 'yes']:
            return True
        elif respuesta in ['n', 'no']:
            return False
        else:
            print("❌ Por favor, responde con 'S' o 'N'")

def obtener_niche():
    """Permite al usuario seleccionar su nicho"""
    nichos = {
        '1': 'fashion',
        '2': 'wellness',
        '3': 'tecnologia',
        '4': 'negocios',
        '5': 'arte',
        '6': 'lifestyle',
        '7': 'belleza',
        '8': 'educacion',
        '9': 'viajes',
        '10': 'gastronomia',
        '11': 'otro'
    }
    
    print("\n" + "="*60)
    print("Selecciona tu nicho principal:")
    print("="*60)
    for clave, valor in nichos.items():
        print(f"  {clave}. {valor.capitalize()}")
    
    while True:
        opcion = input("\n¿Cuál es tu nicho? (1-11): ").strip()
        if opcion in nichos:
            return nichos[opcion]
        print("❌ Opción no válida")

def recopilar_datos_perfil():
    """Recopila interactivamente datos del perfil de Instagram"""
    
    print("\n" + "="*80)
    print("🎯 ANALIZADOR DE PERFIL DE INSTAGRAM - SISTEMA EXPERTO EN MARKETING")
    print("="*80)
    
    datos = {}
    
    # Información básica
    print("\n📱 INFORMACIÓN BÁSICA")
    print("-"*60)
    datos['nombre'] = input("¿Cuál es tu nombre/nombre de usuario? ").strip()
    datos['niche'] = obtener_niche()
    
    # Métricas de crecimiento
    print("\n📊 MÉTRICAS DE CRECIMIENTO")
    print("-"*60)
    datos['seguidores'] = obtener_entrada_numerica("¿Cuántos seguidores tienes? ")
    datos['engagement_rate'] = obtener_entrada_numerica(
        "¿Cuál es tu engagement rate aproximado (%)? (ej: 3.5 o 3,5): ",
        minimo=0,
        es_decimal=True
    )
    datos['tasa_respuesta_comentarios'] = obtener_entrada_numerica(
        "¿Qué porcentaje de comentarios respondes (%)? (0-100): ",
        minimo=0,
        maximo=100
    )
    
    # Frecuencia de publicación
    print("\n📅 PUBLICACIÓN")
    print("-"*60)
    datos['frecuencia_publica'] = obtener_entrada_numerica(
        "¿Cuántos posts publicas por semana (aproximadamente)? "
    )
    datos['usa_stories'] = obtener_entrada_si_no("¿Publicas stories regularly? (S/N): ")
    datos['reels'] = obtener_entrada_si_no("¿Creas reels? (S/N): ")
    datos['usa_hashtags'] = obtener_entrada_si_no("¿Usas hashtags en tus posts? (S/N): ")
    
    # Contenido
    print("\n🎨 ESTRATEGIA DE CONTENIDO")
    print("-"*60)
    print("¿Qué tipo de contenido compartes? (puedes seleccionar múltiples)")
    tipos_contenido = []
    tipos = {
        '1': 'educativo',
        '2': 'entretenimiento',
        '3': 'personal',
        '4': 'productos',
        '5': 'tutorials',
        '6': 'behind-the-scenes'
    }
    for clave, valor in tipos.items():
        if obtener_entrada_si_no(f"  ¿{valor.capitalize()}? (S/N): "):
            tipos_contenido.append(valor)
    
    datos['contenido_educativo'] = 'educativo' in tipos_contenido
    datos['tipo_contenido_variado'] = len(tipos_contenido) >= 3
    datos['contenido_personal'] = 50 if 'personal' in tipos_contenido else 20
    datos['user_generated_content'] = obtener_entrada_si_no("¿Compartes contenido de seguidores (UGC)? (S/N): ")
    
    # Identidad de marca
    print("\n🎯 IDENTIDAD DE MARCA")
    print("-"*60)
    datos['identidad_visual_clara'] = obtener_entrada_si_no(
        "¿Tienes una identidad visual clara? (colores, filtros consistentes) (S/N): "
    )
    datos['bio_descripcion_clara'] = obtener_entrada_si_no(
        "¿Tu bio es clara y describe bien tu contenido? (S/N): "
    )
    datos['perfil_verificado'] = obtener_entrada_si_no(
        "¿Tu perfil está verificado? (S/N): "
    )
    datos['tiene_enlace_bio'] = obtener_entrada_si_no(
        "¿Tienes un CTA o link importante en tu bio? (S/N): "
    )
    
    # Monetización
    print("\n💰 MONETIZACIÓN")
    print("-"*60)
    datos['tiene_enlace_tienda'] = obtener_entrada_si_no(
        "¿Tienes tienda o vendes productos? (S/N): "
    )
    
    return datos

def obtener_perfil_scraping():
    """Obtiene datos de perfil usando Instagram scraper"""
    if not SCRAPER_DISPONIBLE:
        print("\n❌ El módulo de scraping no está disponible")
        print("   Instala instagrapi: pip install instagrapi")
        return None
    
    print("\n" + "="*80)
    print("🔗 SCRAPING DE INSTAGRAM")
    print("="*80)
    
    # Obtener credenciales
    usuario, contraseña = ConfiguradorInstagram.cargar_credenciales()
    
    if not usuario:
        print("\n📱 Se necesitan credenciales de Instagram")
        usuario, contraseña = ConfiguradorInstagram.solicitar_credenciales()
        if not usuario:
            print("❌ Sin credenciales no se puede continuar")
            return None
    
    # Inicializar scraper
    try:
        scraper = InstagramScraper(usuario, contraseña)
        if not scraper.is_logged_in:
            print("❌ No se pudo conectar con Instagram")
            return None
    except Exception as e:
        print(f"❌ Error al inicializar scraper: {e}")
        return None
    
    # Obtener username objetivo
    username_objetivo = input("\n¿Qué perfil deseas analizar? (ej: dannysfood): ").strip()
    
    if not username_objetivo:
        print("❌ Necesitas ingresar un nombre de usuario")
        return None
    
    # Obtener datos
    try:
        datos_ig = scraper.obtener_perfil(username_objetivo)
        
        if not datos_ig:
            print(f"❌ No se pudieron obtener datos de @{username_objetivo}")
            return None
        
        # Convertir para sistema experto
        datos_experto = convertir_datos_para_sistema_experto(datos_ig)
        
        # Mostrar resumen
        print("\n✅ Datos obtenidos exitosamente")
        print(f"\n📊 Resumen de @{username_objetivo}:")
        print(f"   Seguidores: {datos_experto['seguidores']:,}")
        print(f"   Engagement Rate: {datos_experto['engagement_rate']}%")
        print(f"   Posts/Semana: {datos_experto['frecuencia_publica']}")
        print(f"   Nicho Detectado: {datos_experto['niche']}")
        
        return datos_experto
        
    except Exception as e:
        print(f"❌ Error al obtener datos: {e}")
        return None

def main():
    """Función principal - menú de opciones"""
    
    while True:
        print("\n" + "="*80)
        print("🎯 ANALIZADOR DE PERFIL DE INSTAGRAM - SISTEMA EXPERTO EN MARKETING")
        print("="*80)
        print("\nOpciones:")
        print("  1. Ingresar datos manualmente")
        
        if SCRAPER_DISPONIBLE:
            print("  2. 🔗 Obtener datos usando Instagram Scraper")
        else:
            print("  2. 🔗 Obtener datos usando Instagram Scraper (❌ No disponible)")
        
        print("  3. Salir")
        
        opcion = input("\n¿Qué deseas hacer? (1-3): ").strip()
        
        if opcion == "1":
            # Recopilar datos manualmente
            perfil = recopilar_datos_perfil()
            
        elif opcion == "2":
            if not SCRAPER_DISPONIBLE:
                print("\n❌ El scraper no está disponible")
                print("   Instala con: pip install instagrapi")
                continue
            
            perfil = obtener_perfil_scraping()
            
            if not perfil:
                print("\n❌ No se pudo obtener el perfil. Intenta de nuevo.")
                continue
        
        elif opcion == "3":
            print("\n✅ ¡Gracias por usar el Sistema Experto en Marketing Digital!")
            print("="*80 + "\n")
            break
        
        else:
            print("❌ Opción no válida")
            continue
        
        if perfil:
            # Crear sistema experto
            sistema = SistemaExpertoMarketing()
            
            # Analizar perfil
            tipos = sistema.analizar_perfil(perfil)
            
            # Generar recomendaciones
            sistema.generar_recomendaciones()
            
            # Mostrar resultados
            sistema.mostrar_plan_accion()
            
            # Preguntar si desea analizar otro perfil
            print("\n" + "="*80)
            if not obtener_entrada_si_no("¿Deseas analizar otro perfil? (S/N): "):
                print("\n✅ ¡Gracias por usar el Sistema Experto en Marketing Digital!")
                print("   Implementa estas recomendaciones para mejorar tu presencia en Instagram.")
                print("="*80 + "\n")
                break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️ Análisis cancelado por el usuario.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
