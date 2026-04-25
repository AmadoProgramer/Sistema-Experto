#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
SETUP SEGURO - SISTEMA EXPERTO EN MARKETING DIGITAL
Configura el sistema de forma segura en 3 pasos
"""

import subprocess
import sys
import os
from pathlib import Path

def linea_separadora(titulo=""):
    """Imprime una línea de separación"""
    if titulo:
        print("\n" + "="*70)
        print(f"  {titulo}")
        print("="*70)
    else:
        print("-"*70)

def paso(numero, titulo):
    """Marca el número de paso"""
    print(f"\n📍 PASO {numero}: {titulo}")
    print("-"*70)

def instalar_dependencias():
    """Instala dependencias requeridas"""
    paso(1, "Instalar Dependencias")
    
    print("Instalando paquetes requeridos...")
    print("  • instagrapi (scraping)")
    print("  • requests (HTTP)")
    print("  • python-dotenv (variables de entorno)")
    print("  • cryptography (encriptación)")
    
    # Primero, verificar y actualizar pip
    print("\n🔧 Actualizando pip (puede tomar un momento)...")
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "--upgrade", "pip"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        print("   ✅ pip actualizado")
    except Exception as e:
        print(f"   ⚠️  No se pudo actualizar pip: {e}")
    
    # Instalar desde requirements.txt
    print("\n📦 Instalando dependencias desde requirements.txt...")
    try:
        # Con stderr y stdout para ver errores si existen
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
            capture_output=True,
            text=True,
            timeout=300  # 5 minutos timeout
        )
        
        if result.returncode == 0:
            print("✅ Todas las dependencias instaladas correctamente")
            return True
        else:
            print("\n❌ Error durante la instalación:")
            print(result.stderr)
            return False
            
    except subprocess.TimeoutExpired:
        print("\n❌ Instalación tardó demasiado (timeout)")
        return False
    except FileNotFoundError:
        print("\n❌ No se encuentra requirements.txt")
        return False
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return False

def configurar_credenciales():
    """Configura credenciales de forma interactiva"""
    paso(2, "Configurar Credenciales")
    
    print("\nOpciones de almacenamiento:")
    print("  1️⃣  Variables de entorno (.env) - RECOMENDADO ⭐")
    print("  2️⃣  Encriptadas localmente")
    print("  3️⃣  Saltar (configurar después)")
    
    while True:
        opcion = input("\n¿Cuál prefieres? (1-3): ").strip()
        if opcion in ['1', '2', '3']:
            break
        print("❌ Opción no válida")
    
    if opcion == "3":
        print("\n⏭️ Credenciales saltadas")
        print("   Configura después con: python3 instagram_config.py")
        return
    
    # Crear .env desde .env.example
    if not Path(".env").exists() and Path(".env.example").exists():
        print("\n📋 Creando archivo .env desde .env.example...")
        with open(".env.example", 'r') as f_in:
            with open(".env", 'w') as f_out:
                f_out.write(f_in.read())
        os.chmod(".env", 0o600)
        print("✅ Archivo .env creado")
    
    if opcion == "1":
        print("\n📝 Abre el archivo .env y llena estos valores:")
        print("   • INSTAGRAM_USER = tu usuario")
        print("   • INSTAGRAM_PASSWORD = tu contraseña")
        print("\n   VS Code: Ctrl+P → .env")
        input("\n   Presiona Enter cuando hayas terminado...")
        print("✅ Credenciales configuradas en .env")
    
    elif opcion == "2":
        print("\nConfigurando encriptación...")
        
        # Verificar si cryptography está instalado
        try:
            from cryptography.fernet import Fernet
            print("✅ Cryptography está disponible")
        except ImportError:
            print("❌ Cryptography no está instalado")
            print("   Instálalo con: pip install cryptography")
            print("   Luego ejecuta: python3 setup_seguro.py")
            return
        
        usuario = input("👤 Usuario de Instagram: ").strip()
        contraseña = input("🔑 Contraseña (por seguridad, no se mostrará): ").strip()
        
        if not usuario or not contraseña:
            print("❌ Usuario y contraseña son requeridos")
            return
        
        try:
            # Importar solo si sabemos que está disponible
            sys.path.insert(0, str(Path.cwd()))
            from instagram_config import ConfiguradorInstagramSeguro
            
            if ConfiguradorInstagramSeguro.encriptar_credenciales(usuario, contraseña):
                print("✅ Credenciales encriptadas correctamente")
            else:
                print("❌ Error en encriptación")
        except Exception as e:
            print(f"❌ Error: {e}")
            print("   Intenta configurar manualmente: python3 instagram_config.py")

def verificar_instalacion():
    """Verifica que todo esté correctamente configurado"""
    paso(3, "Verificar Instalación")
    
    print("Verificando componentes del sistema:")
    
    checks = {
        "✓ requirements.txt": Path("requirements.txt").exists(),
        "✓ .env.example": Path(".env.example").exists(),
        "✓ .gitignore": Path(".gitignore").exists(),
        "✓ SEGURIDAD.md": Path("SEGURIDAD.md").exists(),
        "✓ instagram_config.py": Path("instagram_config.py").exists(),
        "✓ interactive_analyzer.py": Path("interactive_analyzer.py").exists(),
        "✓ Marketing_System.py": Path("Marketing_System.py").exists(),
    }
    
    for nombre, existe in checks.items():
        estado = "✅ OK" if existe else "❌ FALTA"
        print(f"  {nombre:<30} {estado}")
    
    # Verificar configuración de credenciales
    print("\nVerificando credenciales:")
    if Path(".env").exists():
        size = Path(".env").stat().st_size
        print(f"  ✅ Archivo .env presente ({size} bytes)")
    else:
        print("  ⚠️  .env no encontrado (configura después)")
    
    # Verificar dependencias CON MÁS DETALLE
    print("\nVerificando dependencias instaladas:")
    
    # Mapeo de módulos a nombres de paquetes
    paquetes_check = {
        "requests": "requests",
        "instagrapi": "instagrapi", 
        "dotenv": "python-dotenv",
        "cryptography": "cryptography",
    }
    
    todas_instaladas = True
    
    for modulo, nombre_paquete in paquetes_check.items():
        try:
            __import__(modulo)
            print(f"  ✅ {nombre_paquete:<20} instalado")
        except ImportError:
            print(f"  ❌ {nombre_paquete:<20} NO INSTALADO")
            todas_instaladas = False
    
    # Si faltaron dependencias, mostrar cómo instalarlas
    if not todas_instaladas:
        print("\n⚠️ FALTARON DEPENDENCIAS")
        print("\nIntenta instalar manualmente:")
        print("  pip install -r requirements.txt")
        print("\nO instálalas una por una:")
        for modulo, nombre_paquete in paquetes_check.items():
            try:
                __import__(modulo)
            except ImportError:
                print(f"  pip install {nombre_paquete}")
    
    return todas_instaladas

def resumen_final():
    """Muestra resumen final"""
    linea_separadora("✅ SETUP COMPLETADO")
    
    print("""
📚 PRÓXIMOS PASOS:

1. Ejecutar el programa:
   python3 interactive_analyzer.py

2. Leer documentación:
   • INSTALAR.md - Guía de instalación
   • SEGURIDAD.md - Seguridad y privacidad
   • README.md - Documentación completa

3. Configurar credenciales (si no lo hiciste):
   python3 instagram_config.py

4. Ejecutar ejemplos:
   python3 run_test.py

📖 DOCUMENTACIÓN DE SEGURIDAD:

   ⏭️ Lee SEGURIDAD.md para entender:
   • Cómo protegemos tus datos
   • Cómo otros usan tu software sin ver tus credenciales
   • Mejores prácticas de seguridad

🎯 ARQUITECTURA:

   • interactive_analyzer.py → Punto de entrada
   • Marketing_System.py → Motor experto
   • instagram_config.py → Gestión segura de credenciales
   • SEGURIDAD.md → Documentación de seguridad

💡 TIPS:

   ✅ Tu archivo .env está en .gitignore (protegido)
   ✅ No compartas .env, solo .env.example
   ✅ Las credenciales se encriptan automáticamente
   ✅ Puedes cambiar contraseña actualizando .env

❓ ¿Preguntas?

   Lee SEGURIDAD.md para FAQ completa

""")
    linea_separadora()

def main():
    """Función principal"""
    
    linea_separadora("🚀 SETUP SEGURO - SISTEMA EXPERTO EN MARKETING")
    
    print("""
Este script configurará tu sistema en 3 pasos:

  1️⃣  Instalar dependencias (instagrapi, requests, etc)
  2️⃣  Configurar credenciales de forma segura
  3️⃣  Verificar que todo funcione

⏱️  Tiempo estimado: 2-5 minutos (depende de tu conexión)

""")
    
    input("Presiona Enter para comenzar...")
    
    try:
        # Paso 1: Instalar dependencias
        instalar_exitosamente = instalar_dependencias()
        
        if not instalar_exitosamente:
            print("\n⚠️ PROBLEMA EN LA INSTALACIÓN")
            print("\nGracias por reportar. Aquí hay algunas opciones:\n")
            print("Opción 1: Instalar manualmente")
            print("  pip install -r requirements.txt\n")
            print("Opción 2: Instalar paquetes uno por uno")
            print("  pip install requests")
            print("  pip install instagrapi")
            print("  pip install python-dotenv")
            print("  pip install cryptography\n")
            print("Opción 3: Usar pip con flags adicionales")
            print("  pip install --upgrade pip setuptools wheel")
            print("  pip install -r requirements.txt --upgrade\n")
            
            respuesta = input("¿Quieres continuar de todas formas? (s/n): ").lower().strip()
            if respuesta != 's':
                print("❌ Setup cancelado")
                print("\n💡 Una vez que instales las dependencias, puedes:")
                print("  python3 setup_seguro.py")
                sys.exit(1)
        
        # Paso 2: Configurar credenciales
        configurar_credenciales()
        
        # Paso 3: Verificar
        credenciales_ok = verificar_instalacion()
        
        # Resumen final
        resumen_final()
        
        if credenciales_ok:
            print("✅ Sistema listo para usar\n")
            print("📱 Próximo comando:")
            print("   python3 interactive_analyzer.py\n")
        else:
            print("⚠️ ALGUNAS DEPENDENCIAS SIGUEN FALTANDO\n")
            print("Para instalarlas, ejecuta:")
            print("   pip install -r requirements.txt\n")
            print("Luego intenta de nuevo:")
            print("   python3 setup_seguro.py")
        
    except KeyboardInterrupt:
        print("\n\n⚠️ Setup cancelado por el usuario")
        print("Para continuar luego, ejecuta: python3 setup_seguro.py")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        print("\nIntenta:")
        print("  1. pip install --upgrade pip")
        print("  2. pip install -r requirements.txt")
        sys.exit(1)

if __name__ == "__main__":
    main()
