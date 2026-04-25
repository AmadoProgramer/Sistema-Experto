#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
SCRIPT DE INSTALACIÓN Y VERIFICACIÓN DEL SISTEMA EXPERTO
Configura todas las dependencias necesarias
"""

import subprocess
import sys
import os
from typing import Optional

def instalar_dependencia(paquete: str, nombre_display: Optional[str] = None) -> bool:
    """Intenta instalar una dependencia usando pip"""
    if nombre_display is None:
        nombre_display = paquete
    
    print(f"\n📦 Instalando {nombre_display}...", end=" ")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", paquete, "-q"])
        print("✅")
        return True
    except subprocess.CalledProcessError:
        print("❌")
        return False

def verificar_instalacion(modulo: str) -> bool:
    """Verifica si un módulo está instalado"""
    try:
        __import__(modulo)
        return True
    except ImportError:
        return False

def main():
    print("\n" + "="*80)
    print("⚙️  INSTALACIÓN Y VERIFICACIÓN - SISTEMA EXPERTO EN MARKETING DIGITAL")
    print("="*80)
    
    # Lista de dependencias recomendadas
    dependencias = [
        ("instagrapi", "Instagram Scraper (opcional pero recomendado)"),
        ("requests", "HTTP Library"),
    ]
    
    dependencias_instaladas = 0
    dependencias_fallidas = []
    
    print("\n📊 VERIFICANDO DEPENDENCIAS...")
    print("-"*80)
    
    for paquete, descripcion in dependencias:
        if verificar_instalacion(paquete):
            print(f"✅ {descripcion:<40} (instalado)")
        else:
            print(f"❌ {descripcion:<40} (pendiente)")
            
            # Intentar instalar
            if instalar_dependencia(paquete, descripcion):
                dependencias_instaladas += 1
            else:
                dependencias_fallidas.append((paquete, descripcion))
    
    # Resumen
    print("\n" + "="*80)
    print("📈 RESUMEN DE INSTALACIÓN")
    print("="*80)
    
    if dependencias_fallidas:
        print(f"\n⚠️  {len(dependencias_fallidas)} dependencia(s) fallaron:")
        for paquete, descripcion in dependencias_fallidas:
            print(f"   • {descripcion}")
        
        print("\n💡 Instala manualmente con:")
        for paquete, _ in dependencias_fallidas:
            print(f"   pip install {paquete}")
    else:
        print("\n✅ ¡Todas las dependencias están instaladas!")
    
    # Verificación final
    print("\n" + "="*80)
    print("🔍 VERIFICACIÓN DE MÓDULOS DEL PROYECTO")
    print("="*80)
    
    archivos_requeridos = [
        "Marketing_System.py",
        "interactive_analyzer.py",
        "instagram_scraper.py",
        "instagram_config.py",
    ]
    
    archivos_ok = 0
    for archivo in archivos_requeridos:
        if os.path.exists(archivo):
            print(f"✅ {archivo:<35} encontrado")
            archivos_ok += 1
        else:
            print(f"❌ {archivo:<35} NO ENCONTRADO")
    
    # Instrucciones finales
    print("\n" + "="*80)
    print("🚀 PRÓXIMAS PASOS")
    print("="*80)
    
    print("\n1️⃣  Entrada Manual (sin scraping):")
    print("   python3 interactive_analyzer.py")
    
    print("\n2️⃣  Con Scraping Instagram:")
    print("   python3 interactive_analyzer.py")
    print("   (selecciona opción 2)")
    
    print("\n3️⃣  Prueba Piloto Dannys Food:")
    print("   python3 test_scraper_dannys_food.py")
    
    print("\n4️⃣  Ver Ejemplos:")
    print("   python3 Marketing_System.py")
    
    print("\n5️⃣  Utilidades Avanzadas:")
    print("   python3 utilidades_avanzadas.py")
    
    print("\n" + "="*80)
    print("📖 DOCUMENTACIÓN")
    print("="*80)
    print("\n• README.md - Documentación completa del sistema")
    print("• README_SCRAPING.md - Guía de uso del módulo de scraping")
    print("• GUIA_RAPIDA.md - Inicio rápido en 3 pasos")
    
    print("\n" + "="*80)
    
    if archivos_ok == len(archivos_requeridos) and not dependencias_fallidas:
        print("✅ ¡SISTEMA LISTO PARA USAR!")
        print("="*80 + "\n")
        return 0
    else:
        print("⚠️  Por favor, revisa los errores arriba")
        print("="*80 + "\n")
        return 1


if __name__ == "__main__":
    try:
        codigo_salida = main()
        sys.exit(codigo_salida)
    except KeyboardInterrupt:
        print("\n\n❌ Instalación cancelada por el usuario")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        sys.exit(1)
