#!/usr/bin/env python3
# -*- coding: utf-8 -*-

Facts = {"Artista", "Influencer", "Content Creator", "Marca", "Tienda Virtual", "Modelo"}

Reglas = [
    {"Si": "Artista", "Entonces": "Puede ser un Influencer"},
    {"Si": "Influencer", "Entonces": "Puede ser un Content Creator"},
    {"Si": "Content Creator", "Entonces": "Puede ser una Marca"},
    {"Si": "Marca", "Entonces": "Puede ser una Tienda Virtual"},
    {"Si": "Tienda Virtual", "Entonces": "Puede ser un Modelo"},
    {"Si": "Modelo", "Entonces": "Puede ser un Artista"},
]


class SistemaExpertoMarketing:

    def __init__(self):
        self.perfil = {}
        self.tipos_identificados = []
        self.recomendaciones = {
            "posicionamiento": [],
            "engagement": [],
            "marca": [],
            "contenido": [],
        }

        self.base_conocimiento = {
            "reglas_tipo_perfil": [
                {
                    "tipo": "Influencer Macro",
                    "condicion": lambda p: p.get("seguidores", 0) >= 100000 and p.get("engagement_rate", 0) > 2,
                },
                {
                    "tipo": "Influencer Micro",
                    "condicion": lambda p: 10000 <= p.get("seguidores", 0) < 100000 and p.get("engagement_rate", 0) > 4,
                },
                {
                    "tipo": "Content Creator",
                    "condicion": lambda p: p.get("seguidores", 0) >= 5000 and p.get("tasa_respuesta_comentarios", 0) > 50,
                },
                {
                    "tipo": "Marca Personal",
                    "condicion": lambda p: p.get("engagement_rate", 0) > 3 and p.get("perfil_verificado", False),
                },
                {
                    "tipo": "E-commerce",
                    "condicion": lambda p: p.get("tiene_enlace_tienda", False) and p.get("frecuencia_publica", 0) > 4,
                },
                {
                    "tipo": "Artista",
                    "condicion": lambda p: p.get("identidad_visual_clara", False) and p.get("engagement_rate", 0) > 2,
                },
            ],
            "reglas_posicionamiento": [
                {
                    "condicion": lambda p: p.get("niche") == "fashion",
                    "recomendaciones": [
                        "Desarrolla tu estilo personal único",
                        "Adapta tendencias a tu público",
                        "Colaboraciones con marcas de moda",
                        "Tips de estilo y outfit ideas",
                    ],
                },
                {
                    "condicion": lambda p: p.get("niche") == "wellness",
                    "recomendaciones": [
                        "Posicionate como experto en salud holística",
                        "Comparte tips auténticos de bienestar",
                        "Colaboraciones con profesionales de la salud",
                        "Contenido sobre nutrición y mindfulness",
                    ],
                },
                {
                    "condicion": lambda p: p.get("niche") in ("tecnologia", "tecnología"),
                    "recomendaciones": [
                        "Sé referente en innovación tecnológica",
                        "Publica reseñas honestas de productos",
                        "Crea tutoriales técnicos accesibles",
                        "Mantente actualizado con las últimas tendencias",
                    ],
                },
                {
                    "condicion": lambda p: p.get("niche") == "negocios",
                    "recomendaciones": [
                        "Posiciónate como mentor empresarial",
                        "Comparte lecciones de emprendimiento",
                        "Publica estrategias probadas",
                        "Fomenta el networking B2B",
                    ],
                },
                {
                    "condicion": lambda p: p.get("niche") in ("gastronomia", "gastronomía"),
                    "recomendaciones": [
                        "Muestra el proceso detrás de cada receta",
                        "Colabora con restaurantes y chefs locales",
                        "Crea series temáticas de contenido gastronómico",
                        "Comparte tips de cocina y emplatado",
                    ],
                },
            ],
            "reglas_engagement": [
                {
                    "condicion": lambda p: p.get("frecuencia_publica", 0) < 2,
                    "recomendacion": "⭐ CRÍTICO: Aumenta a mínimo 4 posts/semana",
                    "prioridad": True,
                },
                {
                    "condicion": lambda p: p.get("engagement_rate", 0) < 1,
                    "recomendacion": "Revisa calidad del contenido, responde comentarios, usa más reels",
                    "prioridad": False,
                },
                {
                    "condicion": lambda p: p.get("tasa_respuesta_comentarios", 0) < 30,
                    "recomendacion": "Responde el 30-50% de comentarios para mejorar conexión con tu comunidad",
                    "prioridad": False,
                },
                {
                    "condicion": lambda p: not p.get("usa_hashtags", True),
                    "recomendacion": "Implementa 15-30 hashtags relevantes por publicación",
                    "prioridad": False,
                },
                {
                    "condicion": lambda p: not p.get("tipo_contenido_variado", True),
                    "recomendacion": "Combina reels, carruseles, videos, stories y polls",
                    "prioridad": False,
                },
            ],
            "reglas_marca": [
                {
                    "condicion": lambda p: not p.get("identidad_visual_clara", True),
                    "recomendacion": "Crea identidad visual: paleta de 3-4 colores, filtro consistente y tipografía única",
                    "prioridad": False,
                },
                {
                    "condicion": lambda p: not p.get("bio_descripcion_clara", True),
                    "recomendacion": "Optimiza tu bio: descripción clara en 150 caracteres, CTA y emojis estratégicos",
                    "prioridad": False,
                },
                {
                    "condicion": lambda p: p.get("seguidores", 0) >= 50000 and not p.get("perfil_verificado", False),
                    "recomendacion": "Solicita la verificación oficial de tu cuenta",
                    "prioridad": False,
                },
                {
                    "condicion": lambda p: not p.get("tiene_enlace_bio", True),
                    "recomendacion": "Agrega un link tree, tienda o landing page en tu bio",
                    "prioridad": False,
                },
            ],
            "reglas_contenido": [
                {
                    "condicion": lambda p: not p.get("reels", True),
                    "recomendacion": "⭐ PRIORIDAD: Crea reels semanalmente (mayor alcance orgánico)",
                    "prioridad": True,
                },
                {
                    "condicion": lambda p: not p.get("usa_stories", True),
                    "recomendacion": "⭐ Publica stories diariamente para mantenerte en el radar",
                    "prioridad": True,
                },
                {
                    "condicion": lambda p: not p.get("contenido_educativo", True),
                    "recomendacion": "Integra tips, tutoriales y guías de valor en tu contenido",
                    "prioridad": False,
                },
                {
                    "condicion": lambda p: not p.get("user_generated_content", True),
                    "recomendacion": "Incentiva UGC con hashtags propios y repostea a tu comunidad",
                    "prioridad": False,
                },
                {
                    "condicion": lambda p: p.get("contenido_personal", 100) < 30,
                    "recomendacion": "Aumenta a 30%+ de contenido behind-the-scenes y personal",
                    "prioridad": False,
                },
            ],
        }

    def analizar_perfil(self, perfil: dict):
        self.perfil = perfil
        self.tipos_identificados = []
        for regla in self.base_conocimiento["reglas_tipo_perfil"]:
            if regla["condicion"](perfil):
                self.tipos_identificados.append(regla["tipo"])

        if not self.tipos_identificados:
            self.tipos_identificados = ["Perfil en Desarrollo"]

    def generar_recomendaciones(self):
        p = self.perfil
        self.recomendaciones = {"posicionamiento": [], "engagement": [], "marca": [], "contenido": []}

        for regla in self.base_conocimiento["reglas_posicionamiento"]:
            if regla["condicion"](p):
                self.recomendaciones["posicionamiento"].extend(regla["recomendaciones"])

        for regla in self.base_conocimiento["reglas_engagement"]:
            if regla["condicion"](p):
                self.recomendaciones["engagement"].append(regla["recomendacion"])

        for regla in self.base_conocimiento["reglas_marca"]:
            if regla["condicion"](p):
                self.recomendaciones["marca"].append(regla["recomendacion"])

        for regla in self.base_conocimiento["reglas_contenido"]:
            if regla["condicion"](p):
                self.recomendaciones["contenido"].append(regla["recomendacion"])

    def mostrar_plan_accion(self):
        nombre = self.perfil.get("nombre", "Usuario")
        print("\n" + "=" * 70)
        print(f"📊 PLAN DE ACCIÓN: {nombre.upper()}")
        print("=" * 70)

        print(f"\n✅ TIPOS IDENTIFICADOS: {', '.join(self.tipos_identificados)}")

        categorias = {
            "📍 POSICIONAMIENTO": self.recomendaciones["posicionamiento"],
            "💬 ENGAGEMENT": self.recomendaciones["engagement"],
            "🎨 MARCA": self.recomendaciones["marca"],
            "📱 CONTENIDO": self.recomendaciones["contenido"],
        }

        for titulo, items in categorias.items():
            if items:
                print(f"\n{titulo}:")
                for item in items:
                    print(f"  - {item}")

        print("\n" + "=" * 70)


if __name__ == "__main__":
    sistema = SistemaExpertoMarketing()

    perfiles_demo = [
        {
            "nombre": "Maria Estilo",
            "niche": "fashion",
            "seguidores": 45000,
            "engagement_rate": 5.2,
            "tasa_respuesta_comentarios": 60,
            "frecuencia_publica": 5,
            "usa_hashtags": True,
            "usa_stories": True,
            "reels": True,
            "tipo_contenido_variado": True,
            "identidad_visual_clara": False,
            "bio_descripcion_clara": True,
            "perfil_verificado": False,
            "tiene_enlace_bio": True,
            "contenido_educativo": True,
            "user_generated_content": False,
            "contenido_personal": 25,
            "tiene_enlace_tienda": False,
        },
        {
            "nombre": "Carlos Entrepreneur",
            "niche": "negocios",
            "seguidores": 8500,
            "engagement_rate": 6.1,
            "tasa_respuesta_comentarios": 45,
            "frecuencia_publica": 3,
            "usa_hashtags": True,
            "usa_stories": False,
            "reels": False,
            "tipo_contenido_variado": False,
            "identidad_visual_clara": True,
            "bio_descripcion_clara": True,
            "perfil_verificado": False,
            "tiene_enlace_bio": True,
            "contenido_educativo": True,
            "user_generated_content": False,
            "contenido_personal": 20,
            "tiene_enlace_tienda": False,
        },
        {
            "nombre": "Store Virtual",
            "niche": "fashion",
            "seguidores": 22000,
            "engagement_rate": 3.1,
            "tasa_respuesta_comentarios": 20,
            "frecuencia_publica": 6,
            "usa_hashtags": True,
            "usa_stories": True,
            "reels": True,
            "tipo_contenido_variado": True,
            "identidad_visual_clara": True,
            "bio_descripcion_clara": False,
            "perfil_verificado": False,
            "tiene_enlace_bio": True,
            "contenido_educativo": False,
            "user_generated_content": False,
            "contenido_personal": 10,
            "tiene_enlace_tienda": True,
        },
    ]

    for perfil in perfiles_demo:
        sistema.analizar_perfil(perfil)
        sistema.generar_recomendaciones()
        sistema.mostrar_plan_accion()
