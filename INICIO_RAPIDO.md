# 🚀 GUÍA DE INICIO RÁPIDO - VERSIÓN SEGURA

## ⏱️ Instalación en 3 comandos (2 minutos)

```bash
# 1. Clonar/descargra repositorio
cd Sistema-Experto

# 2. Ejecutar setup automático y seguro
python3 setup_seguro.py

# 3. ¡Listo! Ejecutar el programa
python3 interactive_analyzer.py
```

---

## 📋 ¿Qué hace el setup automático?

✅ **Instala todas las dependencias**
- instagrapi (scraping)
- requests (HTTP)
- python-dotenv (variables de entorno)
- cryptography (encriptación)

✅ **Configura credenciales de forma segura**
- Opción 1: Variables de entorno (.env)
- Opción 2: Encriptación Fernet
- Opción 3: Saltar (configurar después)

✅ **Verifica todo está funcionando**
- Archivos presentes
- Dependencias instaladas
- Configuración válida

---

## 🔒 Seguridad: 3 Capas de Protección

### Capa 1: Variables de Entorno
```bash
# Archivo .env (PRIVADO)
INSTAGRAM_USER=tu_usuario
INSTAGRAM_PASSWORD=tu_contraseña
# ✅ Automáticamente en .gitignore
```

### Capa 2: Encriptación
```bash
# Si eliges opción 2:
credenciales.enc  → Datos encriptados
.encryption_key   → Clave para desencriptar
# ✅ Solo tú tienes la clave
```

### Capa 3: Permisos de Archivo
```bash
# Archivos sensibles con permisos 0o600
-rw------- .env
-rw------- .encryption_key
-rw------- credenciales.enc
# ✅ Solo tú puedes leer/escribir
```

---

## 📁 Archivos Importantes

| Archivo | Uso | En Git |
|---------|-----|--------|
| `.env.example` | Plantilla (público) | ✅ Sí |
| `.env` | Tus credenciales (privado) | ❌ No |
| `.gitignore` | Reglas de protección | ✅ Sí |
| `SEGURIDAD.md` | Documentación de seguridad | ✅ Sí |
| `instagram_config.py` | Gestor de credenciales seguro | ✅ Sí |
| `credenciales.enc` | Datos encriptados | ❌ No |
| `.encryption_key` | Clave privada | ❌ No |

---

## 👥 Para Otros Usuarios

Si alguien clona tu repositorio:

```bash
# 1. Clonan
git clone https://github.com/usuario/Sistema-Experto.git

# 2. Ven .env.example (plantilla vacía)
cat .env.example

# 3. Ejecutan setup automático
python3 setup_seguro.py

# 4. Crean su propio .env con SUS datos
# (Sus datos NO se mezclan contigo)

# 5. ¡A usar!
python3 interactive_analyzer.py
```

**Resultado:**
- ✅ Ven `.env.example` (seguro, público)
- ❌ NO ven `.env` (tu privado, en .gitignore)
- ✅ Sus credenciales están separadas de las tuyas

---

## 🔧 Opciones de Configuración

### Opción 1: Variables de Entorno (.env) ⭐ RECOMENDADO

```bash
# Ventajas:
✅ Simple
✅ Estándar de la industria
✅ Fácil de cambiar
✅ Sin archivos adicionales

# Archivo .env:
INSTAGRAM_USER=mi_usuario
INSTAGRAM_PASSWORD=mi_contraseña
DEBUG=false
CONNECTION_TIMEOUT=30
```

### Opción 2: Encriptación Fernet

```bash
# Ventajas:
✅ Extra de seguridad
✅ Encriptación militar (AES-128)
✅ Si alguien accede al archivo, no puede leer

# Genera automáticamente:
- credenciales.enc (datos encriptados)
- .encryption_key (clave privada)
```

### Opción 3: Solo Sesión

```bash
# Ventajas:
✅ Nada se guarda en disco
✅ Se piden credenciales cada vez

# Desventajas:
❌ Menos cómodo
```

---

## 🛠️ Tareas Comunes

### Cambiar Contraseña

```bash
# 1. Editar .env
nano .env
# Cambiar INSTAGRAM_PASSWORD

# O ejecutar setup de nuevo:
python3 setup_seguro.py
```

### Verificar Seguridad

```bash
# Ver estado actual
python3 instagram_config.py

# Mostrará:
✅ .env detectado (variables de entorno)
✅ Credenciales encriptadas detectadas
🔑 Clave de encriptación presente
```

### Limpiar Datos Viejos

```bash
# Eliminar archivos inseguros antiguos
rm -f instagram_config.json
rm -f instagram_session.json

# Verificar limpieza
git status
```

### Instalar Manualmente

```bash
# Si algo falla en el setup automático:
pip install -r requirements.txt

# O uno por uno:
pip install instagrapi requests python-dotenv cryptography
```

---

## ❓ Preguntas Frecuentes

**P: ¿Mi contraseña está segura?**
R: Sí, está en `.env` que está en `.gitignore` (nunca se sube a Git) y opcionalmente encriptada.

**P: ¿Qué pasa si pierdo la clave de encriptación?**
R: Las credenciales encriptadas quedan inutilizables. Solución: elimina archivos y vuelve a configurar.

**P: ¿Puedo compartir `.env.example`?**
R: Sí, totalmente seguro. Es solo una plantilla sin datos reales.

**P: ¿Alguien puede ver mis credenciales?**
R: No:
- ✅ No están en Git (.gitignore las protege)
- ✅ Están encriptadas en disco (opcionalmente)
- ✅ Se desencriptan solo en RAM cuando se necesitan

**P: ¿Cómo reporto un problema de seguridad?**
R: Lee [SEGURIDAD.md](SEGURIDAD.md) para procedimiento completo.

---

## 📖 Documentación Completa

- **[SEGURIDAD.md](SEGURIDAD.md)** - Guía detallada de seguridad
- **[INSTALAR.md](INSTALAR.md)** - Instalación paso a paso
- **[README.md](README.md)** - Documentación general

---

## 🎯 Próximos Pasos

1. ✅ Ejecutar `python3 setup_seguro.py`
2. ✅ Leer [SEGURIDAD.md](SEGURIDAD.md)
3. ✅ Ejecutar `python3 interactive_analyzer.py`
4. ✅ Disfrutar del Sistema Experto en Marketing Digital 🚀

---

**Última actualización:** 25 de Abril, 2026
