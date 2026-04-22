# 📱 MÓDULO DE SCRAPING DE INSTAGRAM

Módulo seguro para obtener datos de perfiles de Instagram usando `instagrapi`. Permite analizar automáticamente cuentas de Instagram sin ingresar datos manualmente.

---

## 🚀 Instalación

### Requisitos
```bash
pip install instagrapi
```

### Verificar instalación
```bash
python3 -c "import instagrapi; print('✅ instagrapi instalado')"
```

---

## 🔐 Seguridad Y Limitaciones

### ⚠️ Importante
- **Instagram TOS**: instagrapi cumple con términos de servicio básicos, pero Instagram puede bloquear en cualquier momento
- **Credenciales**: Las credenciales se guardan localmente en `instagram_config.json` (NO usar en producción)
- **Rate Limiting**: El sistema incluye pausa entre requests para evitar detección
- **Cuentas Privadas**: Solo obtiene datos públicos

### 🛡️ Recomendaciones
1. Usa cuenta de prueba o personal, no de empresa
2. No hagas scraping continuo (múltiples requests)
3. Respeta los límites de Instagram
4. Borra `instagram_config.json` cuando termines de trabajar

---

## 📁 Archivos Del Módulo

| Archivo | Descripción |
|---------|---|
| `instagram_scraper.py` | Módulo principal con clase `InstagramScraper` |
| `instagram_config.py` | Gestor de credenciales seguras |
| `test_scraper_dannys_food.py` | Prueba piloto con perfil @dannysfood |

---

## 💻 Uso Básico

### 1️⃣ Obtener perfil simple
```python
from instagram_scraper import InstagramScraper

scraper = InstagramScraper(username="tu_usuario", password="tu_contraseña")
datos = scraper.obtener_perfil("dannysfood")

print(f"Seguidores: {datos['seguidores']}")
print(f"Engagement: {datos['engagement_rate']}%")
```

### 2️⃣ Con gestión de credenciales
```python
from instagram_config import ConfiguradorInstagram
from instagram_scraper import InstagramScraper

# Guardar credenciales
ConfiguradorInstagram.guardar_credenciales("usuario", "password")

# Cargar credenciales guardadas
usuario, password = ConfiguradorInstagram.cargar_credenciales()

scraper = InstagramScraper(usuario, password)
```

### 3️⃣ Convertir para sistema experto
```python
from instagram_scraper import convertir_datos_para_sistema_experto

# Obtener datos de Instagram
datos_ig = scraper.obtener_perfil("dannysfood")

# Convertir al formato del sistema experto
datos_experto = convertir_datos_para_sistema_experto(datos_ig)

# Usar con el sistema experto
sistema = SistemaExpertoMarketing()
sistema.analizar_perfil(datos_experto)
sistema.generar_recomendaciones()
sistema.mostrar_plan_accion()
```

---

## 📊 Datos Obtenidos

### Información Básica del Perfil
```
{
  "username": "dannysfood",
  "nombre": "Dannysfood",
  "bio": "Contenido de gastronomía...",
  "seguidores": 125000,
  "siguiendo": 450,
  "num_posts": 850,
  "es_verificado": True,
  "es_privado": False,
  "es_profesional": True,
  "categoria_profesional": "Food and Beverage",
  "link_externo": "https://...",
  "avatar_url": "https://..."
}
```

### Análisis de Contenido
```
{
  "engagement_rate": 4.8,
  "frecuencia_publica": 5.2,  # posts por semana
  "contenido_promedio_likes": 6000,
  "contenido_promedio_comentarios": 150,
  "usa_reels": True,
  "usa_carruseles": True,
  "usa_videos": True,
  "usa_fotos": True,
  "fecha_ultimo_post": "2024-04-20T15:30:00",
  "dias_sin_publicar": 2,
  "distribucion_contenido": {
    "reels": 45,
    "carruseles": 120,
    "fotos": 300,
    "videos": 50
  },
  "total_posts_analizados": 30
}
```

---

## 🧪 Prueba Piloto con @Dannysfood

### Ejecutar prueba
```bash
python3 test_scraper_dannys_food.py
```

### Proceso de la prueba
1. ✅ Autenticación en Instagram
2. ✅ Obtención de datos de @dannysfood
3. ✅ Análisis de contenido (últimos 30 posts)
4. ✅ Conversión para sistema experto
5. ✅ Generación de recomendaciones
6. ✅ Exportación de reporte JSON

### Salida esperada
```
🧪 PRUEBA PILOTO - SCRAPING DE @DANNYSFOOD
────────────────────────────────────────────────────────────────────────────────

📱 PASO 1: AUTENTICACIÓN EN INSTAGRAM
🔐 PASO 2: INICIALIZACIÓN DEL SCRAPER
📊 PASO 3: OBTENIENDO DATOS DE @DANNYSFOOD
🔄 PASO 4: CONVERSIÓN PARA SISTEMA EXPERTO
🧠 PASO 5: ANÁLISIS CON SISTEMA EXPERTO
📄 PASO 6: EXPORTAR RESULTADOS

✅ PRUEBA PILOTO COMPLETADA EXITOSAMENTE
```

---

## 🔌 Integración Con Interactive Analyzer

El módulo está integrado en `interactive_analyzer.py`. Al ejecutar:

```bash
python3 interactive_analyzer.py
```

Verás opción de:
```
Opciones:
  1. Ingresar datos manualmente
  2. 🔗 Obtener datos usando Instagram Scraper
  3. Salir
```

Selecciona opción 2 para usar scraping automático.

---

## ⚠️ Solución de Problemas

### Error: "instagrapi no está instalado"
```bash
pip install instagrapi
```

### Error: "LoginRequired" o credenciales inválidas
- Verifica usuario y contraseña
- Limpia `instagram_session.json` para forzar nuevo login
- Intenta con cuenta diferente

### Error: "PrivateNotAllowed"
- El perfil está configurado como privado
- Solo se obtienen datos públicos si tienes permiso

### Error: "Rate limit exceeded"
- Instagram bloqueó temporalmente tu IP
- Espera 30 minutos antes de volver a intentar
- Aumenta `request_delay` en `InstagramScraper`

### Error: "UserNotFound"
- El nombre de usuario no existe
- Verifica la ortografía (case-sensitive)

---

## 📋 Métodos de InstagramScraper

### `obtener_perfil(username: str) -> Dict`
Obtiene información completa del perfil

### `_analizar_contenido(username: str, user_info) -> Dict`
Analiza los últimos 30 posts del usuario

### `obtener_hashtags_usuarios(username: str, cantidad: int = 10) -> List[str]`
Obtiene hashtags más frecuentes del usuario

### `obtener_seguidores_muestra(username: str, cantidad: int = 50) -> List[str]`
Obtiene muestra de seguidores

### `cerrar_sesion()`
Cierra la sesión de Instagram

---

## 🔄 Flujo Completo

```mermaid
graph LR
    A[Instagram Scraper] -->|Obtiene datos| B[Raw Data]
    B -->|Convierte| C[Datos Sistema Experto]
    C -->|Analiza| D[SistemaExpertoMarketing]
    D -->|Genera| E[Recomendaciones]
    E -->|Exporta| F[Reporte JSON]
```

---

## 💡 Casos de Uso

✅ **Auditoría competitiva**: Analiza perfiles de competencia  
✅ **Benchmarking**: Compara múltiples cuentas del mismo nicho  
✅ **Monitoreo**: Realiza seguimiento de cuentas en el tiempo  
✅ **Investigación**: Estudia padrón de publicación de influencers  
✅ **Validación**: Verifica estrategia vs. datos reales

---

## 📊 Ejemplo Completo

```python
#!/usr/bin/env python3

from instagram_scraper import InstagramScraper, convertir_datos_para_sistema_experto
from instagram_config import ConfiguradorInstagram
from Marketing_System import SistemaExpertoMarketing

# 1. Configurar credenciales
usuario, password = ConfiguradorInstagram.cargar_credenciales()
if not usuario:
    usuario, password = ConfiguradorInstagram.solicitar_credenciales()

# 2. Crear scraper
scraper = InstagramScraper(usuario, password)

# 3. Obtener múltiples perfiles
perfiles_objetivo = ["dannysfood", "gordon_ramsay", "masterchef"]

resultados = []
for perfil in perfiles_objetivo:
    print(f"\nAnalizando @{perfil}...")
    
    # 4. Obtener datos
    datos_ig = scraper.obtener_perfil(perfil)
    if not datos_ig:
        continue
    
    # 5. Convertir
    datos_experto = convertir_datos_para_sistema_experto(datos_ig)
    
    # 6. Analizar
    sistema = SistemaExpertoMarketing()
    sistema.analizar_perfil(datos_experto)
    sistema.generar_recomendaciones()
    
    # 7. Guardar resultados
    resultados.append({
        "perfil": perfil,
        "datos": datos_experto,
        "recomendaciones": sistema.recomendaciones
    })

# 8. Comparar
print("\n📊 COMPARACIÓN DE PERFILES")
for r in resultados:
    print(f"\n@{r['perfil']}")
    print(f"  Engagement: {r['datos']['engagement_rate']}%")
    print(f"  Seguidores: {r['datos']['seguidores']:,}")
```

---

## 🎯 Próximas Mejoras

- [ ] Soporte para autenticación con token 2FA
- [ ] Cache de datos para reducir requests
- [ ] Análisis de tendencias en el tiempo
- [ ] Exportar a PDF/Excel
- [ ] Detección automática de nicho mejorada
- [ ] Análisis de sentimiento en comentarios

---

## ⚖️ Términos Legales

Este módulo es para **uso educativo y académico**. Asegúrate de:
- Respetar los términos de servicio de Instagram
- No usar para actividades maliciosas
- Respetar la privacidad de los usuarios
- No comercializar datos obtenidos sin permiso

---

## 📞 Soporte

Para problemas o sugerencias:
1. Revisa la sección "Solución de Problemas"
2. Verifica que instagrapi esté actualizado: `pip install --upgrade instagrapi`
3. Consulta la documentación oficial: https://github.com/adw0rd/instagrapi

---

**¡Listo para scrapear Instagram de forma segura!** 🚀📱
