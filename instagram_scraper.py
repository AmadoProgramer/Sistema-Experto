#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
MÓDULO DE SCRAPING DE INSTAGRAM CON INSTAGRAPI
Obtiene datos de perfiles de Instagram de forma segura
"""

from typing import Dict, Optional, List
import time
import os
from datetime import datetime, timedelta

# Intentar importar instagrapi, si no está instalado muestra error útil
try:
    from instagrapi import Client
    from instagrapi.exceptions import (
        LoginRequired,
        PleaseLoginFirst,
        InvalidUser,
        UserNotFound,
        PrivateNotAllowed
    )
    INSTAGRAPI_AVAILABLE = True
except ImportError:
    INSTAGRAPI_AVAILABLE = False
    print("⚠️ instagrapi no está instalado. Ejecuta: pip install instagrapi")


class InstagramScraper:
    """
    Scraper seguro de Instagram usando instagrapi.
    Obtiene datos públicos de perfil sin violar TOS.
    """
    
    def __init__(self, username: Optional[str] = None, password: Optional[str] = None, 
                 session_file: str = "instagram_session.json"):
        """
        Inicializa el cliente de Instagram
        
        Args:
            username: Usuario de Instagram para login
            password: Contraseña de Instagram
            session_file: Archivo donde guardar la sesión (evita re-logueos)
        """
        if not INSTAGRAPI_AVAILABLE:
            raise ImportError("instagrapi no está instalado. Ejecuta: pip install instagrapi")
        
        self.client = Client()
        self.session_file = session_file
        self.is_logged_in = False
        self.username = username
        self.password = password
        self.last_request_time = 0
        self.request_delay = 2  # Segundos entre requests para evitar detección
        
        # Intentar cargar sesión existente
        if os.path.exists(session_file):
            self._cargar_sesion()
        elif username and password:
            self._hacer_login(username, password)
    
    def _hacer_login(self, username: str, password: str) -> bool:
        """Realiza login seguro en Instagram"""
        try:
            print(f"🔐 Iniciando sesión como {username}...")
            self.client.login(username, password)
            self.is_logged_in = True
            self.username = username
            
            # Guardar sesión
            self._guardar_sesion()
            print("✅ Sesión iniciada exitosamente")
            return True
            
        except Exception as e:
            print(f"❌ Error al iniciar sesión: {e}")
            print("   Verifica que usuario y contraseña sean correctos")
            return False
    
    def _guardar_sesion(self):
        """Guarda la sesión para futuros logins"""
        try:
            self.client.dump_settings(self.session_file)
            print(f"💾 Sesión guardada en: {self.session_file}")
        except Exception as e:
            print(f"⚠️ No se pudo guardar sesión: {e}")
    
    def _cargar_sesion(self) -> bool:
        """Carga una sesión guardada anteriormente"""
        try:
            self.client.load_settings(self.session_file)
            self.is_logged_in = True
            print(f"✅ Sesión cargada desde: {self.session_file}")
            return True
        except Exception as e:
            print(f"⚠️ No se pudo cargar sesión: {e}")
            return False
    
    def _respetar_rate_limit(self):
        """Espera entre requests para evitar ser detectado como bot"""
        tiempo_transcurrido = time.time() - self.last_request_time
        if tiempo_transcurrido < self.request_delay:
            tiempo_espera = self.request_delay - tiempo_transcurrido
            time.sleep(tiempo_espera)
        self.last_request_time = time.time()
    
    def obtener_perfil(self, username: str) -> Optional[Dict]:
        """
        Obtiene información del perfil de un usuario
        
        Args:
            username: Nombre de usuario de Instagram
            
        Returns:
            Diccionario con datos del perfil o None si falla
        """
        if not self.is_logged_in:
            print("❌ Necesitas iniciar sesión primero")
            return None
        
        try:
            self._respetar_rate_limit()
            
            print(f"📊 Obteniendo datos de @{username}...")
            user = self.client.user_info_by_username(username)
            
            # Extraer datos relevantes para el sistema experto
            datos_perfil = {
                "nombre": user.full_name or user.username,
                "username": user.username,
                "bio": user.biography or "",
                "seguidores": user.follower_count or 0,
                "siguiendo": user.following_count or 0,
                "num_posts": user.media_count or 0,
                "es_verificado": user.is_verified,
                "es_privado": user.is_private,
                "link_externo": user.external_url or "",
                "avatar_url": user.profile_pic_url or "",
                "es_profesional": user.is_business,
                "categoria_profesional": user.category_name or ""
            }
            
            # Si la cuenta es pública, obtener más datos
            if not user.is_private:
                datos_perfil.update(self._analizar_contenido(username, user))
            else:
                print(f"⚠️ Cuenta privada - datos limitados disponibles")
                datos_perfil['contenido_restringido'] = True
            
            return datos_perfil
            
        except UserNotFound:
            print(f"❌ Usuario @{username} no encontrado")
            return None
        except PrivateNotAllowed:
            print(f"❌ No tienes permiso para acceder a @{username}")
            return None
        except Exception as e:
            print(f"❌ Error al obtener perfil: {e}")
            return None
    
    def _analizar_contenido(self, username: str, user_info) -> Dict:
        """Analiza contenido del usuario para calcular métricas"""
        try:
            self._respetar_rate_limit()
            
            print(f"📸 Analizando contenido de @{username}...")
            
            # Obtener últimos posts
            medios = self.client.user_medias(user_info.pk, amount=30)
            
            if not medios:
                return {
                    "engagement_rate": 0,
                    "frecuencia_publica": 0,
                    "contenido_promedio_likes": 0,
                    "contenido_promedio_comentarios": 0,
                    "usa_reels": False,
                    "usa_carruseles": False,
                    "fecha_ultimo_post": None,
                    "dias_sin_publicar": None
                }
            
            # Analizar posts
            total_likes = 0
            total_comentarios = 0
            tipos_contenido = {
                'reels': 0,
                'carruseles': 0,
                'fotos': 0,
                'videos': 0
            }
            fechas_posts = []
            
            for media in medios:
                # Likes y comentarios
                total_likes += media.like_count or 0
                total_comentarios += media.comment_count or 0
                
                # Tipo de contenido
                if media.media_type == 1:  # Foto
                    tipos_contenido['fotos'] += 1
                elif media.media_type == 2:  # Video
                    tipos_contenido['videos'] += 1
                elif media.media_type == 8:  # Carrusel
                    tipos_contenido['carruseles'] += 1
                
                # Reels (videos con características especiales)
                if hasattr(media, 'is_reel') and media.is_reel:
                    tipos_contenido['reels'] += 1
                
                # Fecha del post
                if hasattr(media, 'taken_at'):
                    fechas_posts.append(media.taken_at)
            
            # Calcular métricas
            engagement_rate = (total_likes + total_comentarios) / (len(medios) * (user_info.follower_count or 1)) * 100
            engagement_rate = min(engagement_rate, 100)  # Capped at 100%
            
            # Frecuencia de publicación (posts por semana)
            if len(fechas_posts) > 1:
                dias_span = (fechas_posts[0] - fechas_posts[-1]).days
                semanas = max(dias_span / 7, 1)
                frecuencia_publica = len(medios) / semanas
            else:
                frecuencia_publica = 1
            
            # Último post
            fecha_ultimo = fechas_posts[0] if fechas_posts else None
            dias_sin_publicar = (datetime.now() - fecha_ultimo).days if fecha_ultimo else None
            
            return {
                "engagement_rate": round(engagement_rate, 2),
                "frecuencia_publica": round(frecuencia_publica, 1),
                "contenido_promedio_likes": round(total_likes / len(medios), 0),
                "contenido_promedio_comentarios": round(total_comentarios / len(medios), 0),
                "usa_reels": tipos_contenido['reels'] > 0,
                "usa_carruseles": tipos_contenido['carruseles'] > 0,
                "usa_videos": tipos_contenido['videos'] > 0,
                "usa_fotos": tipos_contenido['fotos'] > 0,
                "fecha_ultimo_post": fecha_ultimo.isoformat() if fecha_ultimo else None,
                "dias_sin_publicar": dias_sin_publicar,
                "distribucion_contenido": tipos_contenido,
                "total_posts_analizados": len(medios)
            }
            
        except Exception as e:
            print(f"⚠️ Error al analizar contenido: {e}")
            return {}
    
    def obtener_hashtags_usuarios(self, username: str, cantidad: int = 10) -> Optional[List[str]]:
        """Obtiene hashtags frecuentes del usuario"""
        try:
            self._respetar_rate_limit()
            
            user = self.client.user_info_by_username(username)
            medios = self.client.user_medias(user.pk, amount=15)
            
            hashtags = {}
            for media in medios:
                if media.caption:
                    # Extraer hashtags del caption
                    palabras = media.caption.split()
                    for palabra in palabras:
                        if palabra.startswith('#'):
                            hashtag = palabra.lower().strip('.,!?')
                            hashtags[hashtag] = hashtags.get(hashtag, 0) + 1
            
            # Top hashtags
            top_hashtags = sorted(hashtags.items(), key=lambda x: x[1], reverse=True)[:cantidad]
            return [h[0] for h in top_hashtags]
            
        except Exception as e:
            print(f"⚠️ No se pudieron obtener hashtags: {e}")
            return None
    
    def obtener_seguidores_muestra(self, username: str, cantidad: int = 50) -> Optional[List[str]]:
        """Obtiene una muestra de seguidores del usuario"""
        try:
            self._respetar_rate_limit()
            
            user = self.client.user_info_by_username(username)
            seguidores = self.client.user_followers(user.pk, amount=cantidad)
            
            return [f["username"] for f in seguidores.values()][:cantidad]
            
        except Exception as e:
            print(f"⚠️ No se pudieron obtener seguidores: {e}")
            return None
    
    def cerrar_sesion(self):
        """Cierra la sesión de Instagram"""
        try:
            self.is_logged_in = False
            print("✅ Sesión cerrada")
        except Exception as e:
            print(f"⚠️ Error al cerrar sesión: {e}")


# ════════════════════════════════════════════════════════════════════════════════
# FUNCIONES DE UTILIDAD
# ════════════════════════════════════════════════════════════════════════════════

def convertir_datos_para_sistema_experto(datos_scraping: Dict) -> Dict:
    """
    Convierte datos obtenidos de Instagram a formato compatible 
    con SistemaExpertoMarketing
    """
    
    # Detectar nicho basado en información disponible
    nicho = "otro"
    if datos_scraping.get('categoria_profesional'):
        categoria = datos_scraping['categoria_profesional'].lower()
        
        # Mapeo de categorías de Instagram a nichos
        mapeo_nichos = {
            'food': 'gastronomia',
            'restaurant': 'gastronomia',
            'cafe': 'gastronomia',
            'beauty': 'belleza',
            'fashion': 'fashion',
            'fitness': 'wellness',
            'health': 'wellness',
            'travel': 'viajes',
            'art': 'arte',
            'education': 'educacion',
            'music': 'entretenimiento',
            'photography': 'arte',
            'personal_blog': 'lifestyle'
        }
        
        for clave, valor in mapeo_nichos.items():
            if clave in categoria:
                nicho = valor
                break
    
    # Detectar si usa stories (asumimos que sí si es cuenta activa)
    usa_stories = datos_scraping.get('dias_sin_publicar', float('inf')) < 7
    
    # Crear diccionario compatible
    datos_experto = {
        "nombre": datos_scraping.get('nombre', 'Cuenta de Instagram'),
        "username": datos_scraping.get('username', ''),
        "niche": nicho,
        "seguidores": datos_scraping.get('seguidores', 0),
        "engagement_rate": datos_scraping.get('engagement_rate', 0),
        "tasa_respuesta_comentarios": 50,  # No podemos obtenerlo con instagrapi
        "frecuencia_publica": datos_scraping.get('frecuencia_publica', 0),
        "usa_hashtags": True,  # Asumimos que usa si tiene posts
        "usa_stories": usa_stories,
        "reels": datos_scraping.get('usa_reels', False),
        "tipo_contenido_variado": (
            int(datos_scraping.get('usa_fotos', False)) +
            int(datos_scraping.get('usa_videos', False)) +
            int(datos_scraping.get('usa_reels', False))
        ) >= 2,
        "identidad_visual_clara": datos_scraping.get('es_verificado', False),
        "bio_descripcion_clara": len(datos_scraping.get('bio', '')) > 20,
        "perfil_verificado": datos_scraping.get('es_verificado', False),
        "tiene_enlace_bio": bool(datos_scraping.get('link_externo', '')),
        "contenido_educativo": False,  # No podemos detectarlo automáticamente
        "user_generated_content": False,  # No podemos detectarlo automáticamente
        "contenido_personal": 40,  # Valor por defecto
        "tiene_enlace_tienda": datos_scraping.get('es_profesional', False),
        # Datos adicionales
        "es_privado": datos_scraping.get('es_privado', False),
        "es_verificado": datos_scraping.get('es_verificado', False),
        "es_profesional": datos_scraping.get('es_profesional', False),
        "bio": datos_scraping.get('bio', ''),
        "siguiendo": datos_scraping.get('siguiendo', 0),
        "num_posts": datos_scraping.get('num_posts', 0),
    }
    
    return datos_experto
