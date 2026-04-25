#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
UTILIDADES AVANZADAS PARA SISTEMA EXPERTO EN MARKETING
- Comparación de perfiles
- Generación de reportes
- Análisis de competencia
"""

import json
from datetime import datetime
from Marketing_System import SistemaExpertoMarketing

class AnalizadorAvanzado:
    """Herramientas avanzadas para análisis de perfiles"""
    
    def __init__(self):
        self.analisis_guardados = []
    
    def guardar_analisis(self, nombre_archivo, perfil_datos, recomendaciones):
        """Guarda el análisis en un archivo JSON"""
        analisis = {
            "timestamp": datetime.now().isoformat(),
            "perfil": perfil_datos,
            "recomendaciones": recomendaciones
        }
        
        try:
            with open(nombre_archivo, 'w', encoding='utf-8') as f:
                json.dump(analisis, f, ensure_ascii=False, indent=2)
            print(f"✅ Análisis guardado en: {nombre_archivo}")
            return True
        except Exception as e:
            print(f"❌ Error al guardar: {e}")
            return False
    
    def cargar_analisis(self, nombre_archivo):
        """Carga un análisis previamente guardado"""
        try:
            with open(nombre_archivo, 'r', encoding='utf-8') as f:
                datos = json.load(f)
            print(f"✅ Análisis cargado desde: {nombre_archivo}")
            return datos
        except FileNotFoundError:
            print(f"❌ Archivo no encontrado: {nombre_archivo}")
            return None
        except Exception as e:
            print(f"❌ Error al cargar: {e}")
            return None
    
    def comparar_perfiles(self, perfil1, perfil2):
        """Compara dos perfiles y muestra diferencias"""
        sistema = SistemaExpertoMarketing()
        
        print("\n" + "="*80)
        print("🔄 COMPARACIÓN DE PERFILES")
        print("="*80)
        
        # Analizar ambos perfiles
        tipos1 = sistema.analizar_perfil(perfil1)
        sistema.generar_recomendaciones()
        recomendaciones1 = sistema.recomendaciones
        
        tipos2 = sistema.analizar_perfil(perfil2)
        sistema.generar_recomendaciones()
        recomendaciones2 = sistema.recomendaciones
        
        # Comparar métricas
        print("\n📊 COMPARACIÓN DE MÉTRICAS")
        print("-"*80)
        print(f"{'Métrica':<30} {'Perfil 1':<20} {'Perfil 2':<20}")
        print("-"*80)
        
        metricas_clave = ['seguidores', 'engagement_rate', 'tasa_respuesta_comentarios', 'frecuencia_publica']
        
        for metrica in metricas_clave:
            if metrica in perfil1 and metrica in perfil2:
                val1 = perfil1[metrica]
                val2 = perfil2[metrica]
                
                # Determinar ganador
                if val1 > val2:
                    ganador = "👑 P1"
                elif val2 > val1:
                    ganador = "👑 P2"
                else:
                    ganador = "⚖️ Igual"
                
                print(f"{metrica:<30} {str(val1):<20} {str(val2):<20} {ganador}")
        
        # Comparar tipos de perfil
        print("\n" + "-"*80)
        print("🎯 TIPOS DE PERFIL IDENTIFICADOS")
        print("-"*80)
        tipos1_str = ', '.join(tipos1) if tipos1 else "No identificado"
        tipos2_str = ', '.join(tipos2) if tipos2 else "No identificado"
        print(f"Perfil 1: {tipos1_str}")
        print(f"Perfil 2: {tipos2_str}")
        
        # Análisis fortalezas/debilidades
        print("\n" + "-"*80)
        print("💪 FORTALEZAS Y DEBILIDADES")
        print("-"*80)
        
        print("\n📈 Perfil 1:")
        fortalezas1 = self._identificar_fortalezas(perfil1)
        debilidades1 = self._identificar_debilidades(perfil1)
        
        print("  Fortalezas:")
        for f in fortalezas1:
            print(f"    ✅ {f}")
        print("  Debilidades:")
        for d in debilidades1:
            print(f"    ⚠️ {d}")
        
        print("\n📉 Perfil 2:")
        fortalezas2 = self._identificar_fortalezas(perfil2)
        debilidades2 = self._identificar_debilidades(perfil2)
        
        print("  Fortalezas:")
        for f in fortalezas2:
            print(f"    ✅ {f}")
        print("  Debilidades:")
        for d in debilidades2:
            print(f"    ⚠️ {d}")
        
        print("\n" + "="*80)
    
    def _identificar_fortalezas(self, perfil):
        """Identifica fortalezas del perfil"""
        fortalezas = []
        
        if perfil.get('seguidores', 0) > 10000:
            fortalezas.append("Alto número de seguidores")
        
        if perfil.get('engagement_rate', 0) > 4:
            fortalezas.append("Excelente engagement rate")
        
        if perfil.get('tasa_respuesta_comentarios', 0) > 70:
            fortalezas.append("Excelente respuesta a comentarios")
        
        if perfil.get('reels'):
            fortalezas.append("Crea contenido de reels (mayor alcance)")
        
        if perfil.get('identidad_visual_clara'):
            fortalezas.append("Identidad visual clara y consistente")
        
        if perfil.get('perfil_verificado'):
            fortalezas.append("Perfil verificado (mayor credibilidad)")
        
        if perfil.get('contenido_educativo'):
            fortalezas.append("Contenido educativo de valor")
        
        if not fortalezas:
            fortalezas.append("Posibilidad de crecimiento significativo")
        
        return fortalezas
    
    def _identificar_debilidades(self, perfil):
        """Identifica debilidades del perfil"""
        debilidades = []
        
        if perfil.get('frecuencia_publica', 0) < 2:
            debilidades.append("Publicación poco frecuente")
        
        if perfil.get('engagement_rate', 0) < 2:
            debilidades.append("Engagement rate bajo")
        
        if perfil.get('tasa_respuesta_comentarios', 0) < 30:
            debilidades.append("Baja respuesta a comentarios")
        
        if not perfil.get('reels'):
            debilidades.append("No crea reels (pierde alcance)")
        
        if not perfil.get('usa_stories'):
            debilidades.append("No usa stories (menor visibilidad)")
        
        if not perfil.get('identidad_visual_clara'):
            debilidades.append("Falta identidad visual clara")
        
        if not perfil.get('bio_descripcion_clara'):
            debilidades.append("Bio poco clara")
        
        if not perfil.get('contenido_educativo'):
            debilidades.append("Falta contenido de valor educativo")
        
        if not debilidades:
            debilidades.append("Perfil bien optimizado")
        
        return debilidades
    
    def generar_reporte_completo(self, perfil_datos, nombre_salida="reporte.txt"):
        """Genera un reporte completo y lo guarda en archivo"""
        
        sistema = SistemaExpertoMarketing()
        sistema.analizar_perfil(perfil_datos)
        sistema.generar_recomendaciones()
        
        reporte = []
        reporte.append("="*80)
        reporte.append("📊 REPORTE COMPLETO DE PERFIL DE INSTAGRAM")
        reporte.append("="*80)
        reporte.append(f"\nFecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        reporte.append(f"Perfil: {perfil_datos.get('nombre', 'Sin nombre')}")
        reporte.append(f"Nicho: {perfil_datos.get('niche', 'No especificado')}")
        
        # Métricas
        reporte.append("\n" + "-"*80)
        reporte.append("📈 MÉTRICAS ACTUALES")
        reporte.append("-"*80)
        reporte.append(f"Seguidores: {perfil_datos.get('seguidores', 0):,}")
        reporte.append(f"Engagement Rate: {perfil_datos.get('engagement_rate', 0)}%")
        reporte.append(f"Respuesta a Comentarios: {perfil_datos.get('tasa_respuesta_comentarios', 0)}%")
        reporte.append(f"Posts por Semana: {perfil_datos.get('frecuencia_publica', 0)}")
        
        # Tipos identificados
        reporte.append("\n" + "-"*80)
        reporte.append("🎯 TIPOS DE PERFIL")
        reporte.append("-"*80)
        for tipo in sistema.recomendaciones['tipos_perfil']:
            reporte.append(f"  • {tipo}")
        
        # Recomendaciones
        reporte.append("\n" + "-"*80)
        reporte.append("💡 RECOMENDACIONES GENERADAS")
        reporte.append("-"*80)
        
        reporte.append("\n📍 POSICIONAMIENTO:")
        for rec in sistema.recomendaciones['posicionamiento']:
            reporte.append(f"  • {rec}")
        
        reporte.append("\n💬 ENGAGEMENT:")
        for rec in sistema.recomendaciones['engagement']:
            reporte.append(f"  • {rec}")
        
        reporte.append("\n🎨 MARCA:")
        for rec in sistema.recomendaciones['marca']:
            reporte.append(f"  • {rec}")
        
        reporte.append("\n📱 CONTENIDO:")
        for rec in sistema.recomendaciones['contenido']:
            reporte.append(f"  • {rec}")
        
        reporte.append("\n" + "="*80)
        reporte.append("✅ FIN DEL REPORTE")
        reporte.append("="*80)
        
        # Guardar archivo
        contenido_reporte = "\n".join(reporte)
        
        try:
            with open(nombre_salida, 'w', encoding='utf-8') as f:
                f.write(contenido_reporte)
            print(f"\n✅ Reporte guardado en: {nombre_salida}")
            return contenido_reporte
        except Exception as e:
            print(f"❌ Error al guardar reporte: {e}")
            return None
    
    def calcular_score_perfil(self, perfil):
        """Calcula un score de 0-100 basado en el perfil"""
        score = 0
        max_score = 100
        
        puntajes = {
            'engagement_rate': (5, 10),  # (min, max)
            'tasa_respuesta_comentarios': (30, 20),
            'frecuencia_publica': (4, 15),
            'seguidores': (10000, 15),
            'identidad_visual_clara': (10,),
            'bio_descripcion_clara': (5,),
            'perfil_verificado': (10,),
            'reels': (15,),
            'usa_stories': (10,),
            'contenido_educativo': (5,),
        }
        
        # Calcular engagement
        if 'engagement_rate' in perfil:
            er = perfil['engagement_rate']
            if er >= 5:
                score += 10
            elif er >= 3:
                score += 8
            elif er >= 1:
                score += 5
        
        # Respuesta a comentarios
        if 'tasa_respuesta_comentarios' in perfil:
            trc = perfil['tasa_respuesta_comentarios']
            if trc >= 70:
                score += 20
            elif trc >= 50:
                score += 15
            elif trc >= 30:
                score += 10
        
        # Frecuencia
        if 'frecuencia_publica' in perfil:
            fp = perfil['frecuencia_publica']
            if fp >= 5:
                score += 15
            elif fp >= 4:
                score += 12
            elif fp >= 2:
                score += 8
        
        # Seguidores
        if 'seguidores' in perfil:
            seg = perfil['seguidores']
            if seg >= 50000:
                score += 15
            elif seg >= 10000:
                score += 12
            elif seg >= 5000:
                score += 8
            elif seg >= 1000:
                score += 5
        
        # Características booleanas
        booleanas = [
            'identidad_visual_clara',
            'bio_descripcion_clara',
            'perfil_verificado',
            'reels',
            'usa_stories',
            'contenido_educativo'
        ]
        
        puntaje_booleanas = {
            'identidad_visual_clara': 8,
            'bio_descripcion_clara': 5,
            'perfil_verificado': 10,
            'reels': 12,
            'usa_stories': 8,
            'contenido_educativo': 5,
        }
        
        for bool_attr, puntos in puntaje_booleanas.items():
            if perfil.get(bool_attr, False):
                score += puntos
        
        return min(score, 100)
    
    def mostrar_score_perfil(self, perfil):
        """Muestra una visualización del score del perfil"""
        score = self.calcular_score_perfil(perfil)
        
        # Determinar nivel
        if score >= 80:
            nivel = "🌟 EXCELENTE"
        elif score >= 60:
            nivel = "✅ BUENO"
        elif score >= 40:
            nivel = "⚠️ REGULAR"
        else:
            nivel = "🔴 NECESITA MEJORA"
        
        # Barra de progreso
        barra_longitud = 40
        barras_llenas = int((score / 100) * barra_longitud)
        barra = "█" * barras_llenas + "░" * (barra_longitud - barras_llenas)
        
        print("\n" + "="*60)
        print(f"📊 SCORE DE OPTIMIZACIÓN DEL PERFIL: {score}/100")
        print("="*60)
        print(f"Nivel: {nivel}")
        print(f"\n[{barra}] {score}%")
        print("\n" + "="*60)


# ════════════════════════════════════════════════════════════════════════════════
# EJEMPLOS DE USO
# ════════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    
    analizador = AnalizadorAvanzado()
    
    # Ejemplo 1: Comparar dos perfiles
    print("\n🔍 COMPARANDO DOS PERFILES\n")
    
    perfil_a = {
        "nombre": "Influencer A",
        "niche": "fashion",
        "seguidores": 50000,
        "engagement_rate": 5.8,
        "tasa_respuesta_comentarios": 75,
        "frecuencia_publica": 5,
        "reels": True,
        "usa_stories": True,
        "identidad_visual_clara": True,
        "bio_descripcion_clara": True,
        "perfil_verificado": True,
        "contenido_educativo": True,
        "usa_hashtags": True,
        "tipo_contenido_variado": True,
        "user_generated_content": True,
        "tiene_enlace_bio": True,
        "contenido_personal": 45
    }
    
    perfil_b = {
        "nombre": "Influencer B",
        "niche": "fashion",
        "seguidores": 8000,
        "engagement_rate": 7.2,
        "tasa_respuesta_comentarios": 85,
        "frecuencia_publica": 3,
        "reels": False,
        "usa_stories": True,
        "identidad_visual_clara": False,
        "bio_descripcion_clara": True,
        "perfil_verificado": False,
        "contenido_educativo": True,
        "usa_hashtags": True,
        "tipo_contenido_variado": False,
        "user_generated_content": False,
        "tiene_enlace_bio": True,
        "contenido_personal": 60
    }
    
    analizador.comparar_perfiles(perfil_a, perfil_b)
    
    # Ejemplo 2: Calcular score
    print("\n\n📊 CALCULANDO SCORES\n")
    
    analizador.mostrar_score_perfil(perfil_a)
    analizador.mostrar_score_perfil(perfil_b)
    
    # Ejemplo 3: Generar reporte
    print("\n\n📄 GENERANDO REPORTES\n")
    
    analizador.generar_reporte_completo(perfil_a, "reporte_influencer_a.txt")
    analizador.generar_reporte_completo(perfil_b, "reporte_influencer_b.txt")
    
    print("\n✅ Ejemplos completados. Revisa los archivos generados.")
