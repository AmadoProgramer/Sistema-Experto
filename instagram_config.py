#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
CONFIGURACIÓN SEGURA DE CREDENCIALES DE INSTAGRAM
Gestiona credenciales con encriptación y variables de entorno
"""

import json
import os
from getpass import getpass
from dotenv import load_dotenv, set_key
from pathlib import Path
import sys


from cryptography.fernet import Fernet
CRYPTO_DISPONIBLE = True


# Cargar variables de entorno desde .env
load_dotenv()

ENCRYPTED_FILE = "credenciales.enc"
KEY_FILE = ".encryption_key"
CONFIG_FILE = "instagram_config.json"
ENV_FILE = ".env"


class ConfiguradorInstagramSeguro:
    """Gestor seguro de credenciales con encriptación"""
     
    @staticmethod
    def generar_clave_encriptacion():
        """Genera una nueva clave de encriptación"""
        try:
            clave = Fernet.generate_key()
            with open(KEY_FILE, 'wb') as f:
                f.write(clave)
            os.chmod(KEY_FILE, 0o600)  # Solo lectura para propietario
            return clave
        except Exception as e:
            print(f"❌ Error generando clave: {e}")
            return None
    
    @staticmethod
    def obtener_clave_encriptacion():
        """Obtiene o crea la clave de encriptación"""
        if not CRYPTO_DISPONIBLE:
            return None
        
        if os.path.exists(KEY_FILE):
            try:
                with open(KEY_FILE, 'rb') as f:
                    return f.read()
            except Exception as e:
                print(f"❌ Error leyendo clave: {e}")
                return None
        else:
            return ConfiguradorInstagramSeguro.generar_clave_encriptacion()
    
    @staticmethod
    def encriptar_credenciales(usuario: str, contraseña: str) -> bool:
        """Encripta y guarda credenciales"""
        if not CRYPTO_DISPONIBLE:
            print("❌ Cryptography no está instalado")
            return False
        
        try:
            clave = ConfiguradorInstagramSeguro.obtener_clave_encriptacion()
            if not clave:
                return False
            
            cipher = Fernet(clave)
            datos = f"{usuario}|{contraseña}"
            datos_encriptados = cipher.encrypt(datos.encode())
            
            with open(ENCRYPTED_FILE, 'wb') as f:
                f.write(datos_encriptados)
            
            os.chmod(ENCRYPTED_FILE, 0o600)
            print(f"✅ Credenciales encriptadas en {ENCRYPTED_FILE}")
            return True
        except Exception as e:
            print(f"❌ Error encriptando: {e}")
            return False
    
    @staticmethod
    def desencriptar_credenciales() -> tuple:
        """Desencripta y carga credenciales"""
        if not CRYPTO_DISPONIBLE:
            return None, None
        
        if not os.path.exists(ENCRYPTED_FILE):
            return None, None
        
        try:
            clave = ConfiguradorInstagramSeguro.obtener_clave_encriptacion()
            if not clave:
                return None, None
            
            cipher = Fernet(clave)
            
            with open(ENCRYPTED_FILE, 'rb') as f:
                datos_encriptados = f.read()
            
            datos = cipher.decrypt(datos_encriptados).decode()
            usuario, contraseña = datos.split('|', 1)
            return usuario, contraseña
        except Exception as e:
            print(f"❌ Error desencriptando: {e}")
            return None, None


class ConfiguradorInstagram:
    """Interfaz principal de configuración de credenciales"""
    
    @staticmethod
    def cargar_credenciales():
        """
        Carga credenciales en orden de prioridad:
        1. Variables de entorno (.env)
        2. Credenciales encriptadas (credenciales.enc)
        3. Archivo JSON antiguo (instagram_config.json)
        """
        
        # Opción 1: Variables de entorno (RECOMENDADO)
        usuario_env = os.getenv('INSTAGRAM_USER')
        contraseña_env = os.getenv('INSTAGRAM_PASSWORD')
        
        if usuario_env and contraseña_env:
            return usuario_env, contraseña_env
        
        # Opción 2: Credenciales encriptadas
        if CRYPTO_DISPONIBLE and os.path.exists(ENCRYPTED_FILE):
            usuario_enc, contraseña_enc = ConfiguradorInstagramSeguro.desencriptar_credenciales()
            if usuario_enc and contraseña_enc:
                return usuario_enc, contraseña_enc
        
        # Opción 3: Archivo JSON antiguo (legacy)
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, 'r') as f:
                    config = json.load(f)
                return config.get('usuario'), config.get('contraseña')
            except Exception:
                pass
        
        # Sin credenciales encontradas
        return None, None
    
    @staticmethod
    def solicitar_credenciales():
        """Solicita credenciales interactivamente"""
        print("\n" + "="*70)
        print("🔐 CONFIGURACIÓN DE INSTAGRAM - CREDENCIALES SEGURAS")
        print("="*70)
        
        print("\n📌 Opciones de almacenamiento:")
        print("   1. Variables de entorno (.env) - RECOMENDADO ⭐")
        print("   2. Encriptadas localmente (credenciales.enc)")
        print("   3. Solo sesión (no guardar)")
        
        opcion = input("\n¿Cómo deseas guardar? (1-3) [3]: ").strip() or "3"
        
        usuario = input("\n👤 Usuario de Instagram: ").strip()
        contraseña = getpass("🔑 Contraseña (no se mostrará): ")
        
        if opcion == "1":
            # Guardar en .env
            _guardar_en_env(usuario, contraseña)
        elif opcion == "2":
            # Guardar encriptado
            if CRYPTO_DISPONIBLE:
                ConfiguradorInstagramSeguro.encriptar_credenciales(usuario, contraseña)
            else:
                print("❌ Cryptography no está instalado")
                print("   Usa: pip install cryptography")
        else:
            print("⚠️ Credenciales se usarán solo esta sesión")
        
        return usuario, contraseña
    
    @staticmethod
    def eliminar_credenciales_guardadas():
        """Elimina todos los archivos de credenciales guardadas"""
        archivos = [CONFIG_FILE, ENCRYPTED_FILE, KEY_FILE]
        eliminados = []
        
        for archivo in archivos:
            if os.path.exists(archivo):
                try:
                    os.remove(archivo)
                    eliminados.append(archivo)
                except Exception as e:
                    print(f"❌ Error eliminando {archivo}: {e}")
        
        if eliminados:
            print(f"✅ Archivos eliminados: {', '.join(eliminados)}")
            return True
        else:
            print("ℹ️ No hay archivos de credenciales guardados")
            return False
    
    @staticmethod
    def mostrar_estado_seguridad():
        """Muestra el estado actual de seguridad"""
        print("\n" + "="*70)
        print("🔒 ESTADO DE SEGURIDAD DE CREDENCIALES")
        print("="*70)
        
        # Verificar .env
        if os.path.exists(ENV_FILE):
            print("✅ .env detectado (variables de entorno)")
        else:
            print("❌ .env no encontrado")
        
        # Verificar credenciales encriptadas
        if os.path.exists(ENCRYPTED_FILE):
            print("✅ Credenciales encriptadas detectadas")
        else:
            print("⭕ Sin credenciales encriptadas")
        
        # Verificar archivo JSON antiguo
        if os.path.exists(CONFIG_FILE):
            print("⚠️ Archivo JSON antiguo (no seguro)")
        
        # Verificar clave de encriptación
        if os.path.exists(KEY_FILE):
            print("🔑 Clave de encriptación presente")
        
        print("="*70)


def _guardar_en_env(usuario: str, contraseña: str):
    """Guarda credenciales en archivo .env"""
    
    # Crear .env si no existe
    if not os.path.exists(ENV_FILE):
        with open(ENV_FILE, 'w') as f:
            f.write("# Variables de entorno - PRIVADO\n")
            f.write("# NO commitear a git\n\n")
        os.chmod(ENV_FILE, 0o600)
    
    # Guardar credenciales
    set_key(ENV_FILE, 'INSTAGRAM_USER', usuario)
    set_key(ENV_FILE, 'INSTAGRAM_PASSWORD', contraseña)
    
    print(f"✅ Credenciales guardadas en {ENV_FILE}")
    print("   ⚠️ Asegúrate de que .env esté en .gitignore")


if __name__ == "__main__":
    # Mostrar estado si se ejecuta directamente
    ConfiguradorInstagram.mostrar_estado_seguridad()
    
    print("\n💡 Para usar credenciales:")
    print("   usuario, contraseña = ConfiguradorInstagram.cargar_credenciales()")
