#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
CONFIGURACIÓN DE CREDENCIALES DE INSTAGRAM
Almacena credenciales de forma segura
"""

import json
import os
from getpass import getpass

CONFIG_FILE = "instagram_config.json"

class ConfiguradorInstagram:
    """Gestiona credenciales de Instagram de forma segura"""
    
    @staticmethod
    def guardar_credenciales(usuario: str, contraseña: str):
        """Guarda credenciales en archivo local (NO en producción)"""
        config = {
            "usuario": usuario,
            "contraseña": contraseña  # ⚠️ Solo para desarrollo local
        }
        
        try:
            with open(CONFIG_FILE, 'w') as f:
                json.dump(config, f)
            
            # Hacer archivo legible solo por el propietario
            os.chmod(CONFIG_FILE, 0o600)
            print(f"✅ Credenciales guardadas en {CONFIG_FILE}")
            return True
        except Exception as e:
            print(f"❌ Error al guardar credenciales: {e}")
            return False
    
    @staticmethod
    def cargar_credenciales():
        """Lee credenciales del archivo local"""
        if not os.path.exists(CONFIG_FILE):
            return None, None
        
        try:
            with open(CONFIG_FILE, 'r') as f:
                config = json.load(f)
            return config.get('usuario'), config.get('contraseña')
        except Exception as e:
            print(f"❌ Error al cargar credenciales: {e}")
            return None, None
    
    @staticmethod
    def solicitar_credenciales():
        """Solicita credenciales interactivamente"""
        print("\n" + "="*60)
        print("🔐 CONFIGURACIÓN DE INSTAGRAM")
        print("="*60)
        
        usuario = input("👤 Usuario de Instagram: ").strip()
        contraseña = getpass("🔑 Contraseña (no se mostrará): ")
        
        guardar = input("\n¿Guardar credenciales localmente? (s/n): ").lower().strip()
        
        if guardar == 's':
            ConfiguradorInstagram.guardar_credenciales(usuario, contraseña)
        
        return usuario, contraseña
    
    @staticmethod
    def eliminar_credenciales():
        """Elimina el archivo de credenciales"""
        if os.path.exists(CONFIG_FILE):
            try:
                os.remove(CONFIG_FILE)
                print(f"✅ Archivo {CONFIG_FILE} eliminado")
                return True
            except Exception as e:
                print(f"❌ Error al eliminar: {e}")
                return False
        else:
            print(f"ℹ️ No existe {CONFIG_FILE}")
            return False


if __name__ == "__main__":
    # Demo
    print("📋 Gestor de Credenciales de Instagram\n")
    
    # Cargar credenciales guardadas
    usuario, contraseña = ConfiguradorInstagram.cargar_credenciales()
    
    if usuario:
        print(f"✅ Credenciales encontradas para: {usuario}")
    else:
        print("❌ No hay credenciales guardadas")
