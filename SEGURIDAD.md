# 🔒 GUÍA COMPLETA DE SEGURIDAD

## 📋 Tabla de Contenidos

1. [Resumen Ejecutivo](#resumen-ejecutivo)
2. [¿Qué datos se protegen?](#qué-datos-se-protegen)
3. [Capas de Seguridad](#capas-de-seguridad)
4. [Configuración Inicial](#configuración-inicial)
5. [Cómo Otros Usan tu Software](#cómo-otros-usan-tu-software)
6. [Mantenimiento de Seguridad](#mantenimiento-de-seguridad)
7. [Preguntas Frecuentes](#preguntas-frecuentes)

---

## 🎯 Resumen Ejecutivo

| Aspecto | Estado | Protección |
|---------|--------|-----------|
| **Credenciales** | 🔒 Seguro | Variables de entorno + Encriptación |
| **Contraseñas** | 🔒 Seguro | Encriptadas con Fernet |
| **Datos Personales** | 🔒 Seguro | No están en el repositorio |
| **Sesiones** | 🔒 Seguro | Desencriptadas en memoria |
| **Control de Versiones** | 🔒 Seguro | .gitignore protege archivos sensibles |

---

## 📁 ¿Qué Datos se Protegen?

### **Archivos Sensibles (NO en Git)**

```
❌ .env                    → Tus credenciales privadas
❌ instagram_config.json   → Configuración personal
❌ instagram_session.json  → Token de sesión
❌ credenciales.enc        → Credenciales encriptadas
❌ .encryption_key         → Clave de desencriptación
```

### **Archivos Seguros (Sí en Git)**

```
✅ .env.example           → Plantilla (sin datos reales)
✅ .gitignore             → Reglas de protección
✅ instagram_config.py    → Código de gestión segura
✅ SEGURIDAD.md           → Esta documentación
```

---

## 🛡️ Capas de Seguridad

### **Capa 1: Variables de Entorno (.env)**

```plaintext
[.env.example] → Plantilla pública
      ↓
[.env] → Tu copia PRIVADA con datos reales
      ↓
[Código] → Lee variables con os.getenv()
```

**Ventajas:**
- ✅ No se guardan en Git
- ✅ Se cargan automáticamente
- ✅ Fácil de cambiar
- ✅ Estándar en producción

**Archivo: `.env`**
```
INSTAGRAM_USER=tu_usuario
INSTAGRAM_PASSWORD=tu_contraseña
```

### **Capa 2: Encriptación Fernet**

```plaintext
[Credenciales] → [Encriptación Fernet] → [credenciales.enc]
                                              ↓
                                         [Protegido con clave]
                                              ↓
                                         [.encryption_key]
```

**Cómo funciona:**
1. Credenciales en texto plano se encriptan
2. Resultado se guarda en `credenciales.enc`
3. Clave de desencriptación en `.encryption_key`
4. Al ejecutar, se desencripta en memoria (RAM)

**Ventajas:**
- ✅ Incluso si alguien accede al archivo, no puede leerlo
- ✅ Clave única por computadora
- ✅ Método militar (AES-128)

### **Capa 3: Permisos de Archivo**

```bash
# Archivos sensibles con permisos 0o600
# Solo tú puedes leer/escribir

-rw------- (600) .env
-rw------- (600) .encryption_key
-rw------- (600) credenciales.enc
-rw------- (600) instagram_config.json
```

### **Capa 4: Control de Versiones (.gitignore)**

```bash
git add .env    # ❌ NO - .gitignore lo bloquea
git add .env.example  # ✅ SÍ - es seguro
```

---

## 🚀 Configuración Inicial

### **Opción A: Variables de Entorno (RECOMENDADO)**

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Copiar plantilla
cp .env.example .env

# 3. Llenar con tus datos
nano .env
# O en VS Code:
# Edita INSTAGRAM_USER y INSTAGRAM_PASSWORD

# 4. Verificar (opcional)
python3 instagram_config.py
```

**Resultado:**
```
✅ .env detectado (variables de entorno)
✅ Todas las dependencias disponibles
```

### **Opción B: Credenciales Encriptadas**

```bash
# 1. Ejecutar programa
python3 interactive_analyzer.py

# 2. Seleccionar opción "2" (encriptadas)

# 3. El sistema generará:
#    - .encryption_key (clave privada)
#    - credenciales.enc (datos encriptados)
```

**Resultado:**
```
✅ Credenciales encriptadas en credenciales.enc
🔑 Clave de encriptación presente
```

### **Opción C: Solo Sesión (Menos Segura)**

```bash
# El programa solicita credenciales cada vez
# No se guardan en disco
```

---

## 👥 Cómo Otros Usan tu Software

### **Escenario: Juan clona tu repositorio**

```bash
# Juan descarga el código
git clone https://github.com/usuario/Sistema-Experto.git
cd Sistema-Experto

# Ve .env.example (¿qué es esto?)
cat .env.example

# Lee SEGURIDAD.md para entender
cat SEGURIDAD.md

# Copia la plantilla
cp .env.example .env

# Llena CON SUS PROPIAS CREDENCIALES
# (No ve las tuyas, no puede acceder a tu cuenta)

# Ejecuta el programa
python3 interactive_analyzer.py
```

**Resultado:**
- ✅ Juan tiene su instalación independiente
- ✅ No ve tus datos sensibles
- ✅ Sus credenciales tampoco están en Git

### **Matriz de Privacidad**

| Usuario | Ve `.env.example`? | Ve `.env`? | Ve credenciales? |
|---------|-------------------|-----------|-----------------|
| **Tú** | ✅ Sí | ✅ Sí (tuyo) | ✅ Sí (encriptado) |
| **Juan (clonó)** | ✅ Sí | ❌ No (.gitignore) | ❌ No |
| **GitHub público** | ✅ Sí | ❌ No | ❌ No |
| **Intruso (hackea)** | ✅ Sí | ❌ No* | ❌ No* |

*Si accede a tu computadora sin contraseña

---

## 🔧 Mantenimiento de Seguridad

### **Tareas Diarias**

```bash
# Verificar que .env NO sea committado
git status

# Debería mostrar:
# (working directory clean)

# NO debería mostrar:
# .env
# .encryption_key
# credenciales.enc
```

### **Cambiar Credenciales**

```bash
# Opción 1: Editar .env
nano .env

# Opción 2: Regenerar encriptadas
rm credenciales.enc
python3 interactive_analyzer.py
# Seleccionar opción 2 (encriptadas)
```

### **Limpiar Datos Viejos**

```bash
# Si tienes archivos antiguos inseguros
rm -f instagram_config.json  # JSON sin encriptación
rm -f instagram_session.json # Sesión sin protección

# Confirmar limpieza
git status
```

### **Cambiar Contraseña de Instagram**

```bash
# Si la compartiste accidentalmente:

# 1. Cambiar contraseña en Instagram
# (Acciones → Seguridad → Cambiar contraseña)

# 2. Actualizar .env
nano .env
# Cambiar INSTAGRAM_PASSWORD

# 3. Si usas encriptación:
rm credenciales.enc
python3 interactive_analyzer.py
```

### **Auditoría de Seguridad**

```bash
# Ver qué archivos sensibles tienes localmente
ls -la | grep -E "^\.|enc|config|session"

# Resultado esperado:
.env          ✅ (protegido en .gitignore)
.env.example  ✅ (seguro, público)
.gitignore    ✅ (lista de protección)
SEGURIDAD.md  ✅ (documentación)

# Resultado NO esperado:
instagram_config.json    ❌ (¡ELIMINAR!)
instagram_session.json   ❌ (¡ELIMINAR!)
```

---

## ❓ Preguntas Frecuentes

### **P: ¿Qué pasa si subo `.env` accidentalmente?**

A: No te preocupes, `.gitignore` lo bloquea automáticamente.

```bash
# Aunque hagas git add .
git status

# Verás:
# Untracked files:
#   .env  (no será agregado)
```

### **P: ¿Cómo borrar `.env` del historial si ya está?**

A: Usa `git rm` (solo si ya fue committado):

```bash
# 1. Eliminar del repositorio (pero no local)
git rm --cached .env

# 2. Confirmar
git commit -m "🔒 Eliminar .env del historio"

# 3. Actualizar .gitignore
echo ".env" >> .gitignore
git add .gitignore
git commit -m "🔒 Agregar .env a .gitignore"

# 4. Cambiar contraseña en Instagram (por seguridad)
```

### **P: ¿Es seguro usar solo variables de entorno?**

A: **Sí, es la mejor opción**. Es lo que usan empresas como Google, AWS, etc.

- ✅ Si alguien clona → solo ve `.env.example` (vacío)
- ✅ Variables en RAM, no en disco
- ✅ Fácil de cambiar

### **P: ¿Puedo compartir `.env.example`?**

A: **Sí, totalmente seguro**. Es solo una plantilla:

```
# .env.example ✅ SEGURO NO tiene datos reales
INSTAGRAM_USER=tu_usuario_aqui
INSTAGRAM_PASSWORD=tu_contraseña_aqui
```

### **P: ¿Qué pasa si pierdo `.encryption_key`?**

A: Las credenciales encriptadas quedan inutilizables.

**Solución:**
```bash
# 1. Eliminar archivos viejos
rm credenciales.enc
rm .encryption_key

# 2. Generar nuevos
python3 instagram_config.py

# 3. Seleccionar opción 2 (encriptadas)
```

### **P: ¿Las credenciales se almacenan en la memoria?**

A: Sí, pero de forma segura:

- ✅ La serie de caracteres se desencripta en RAM
- ✅ Se usa solo cuando se necesita
- ✅ No se registra en logs
- ✅ Se descarta cuando termina el programa

### **P: ¿Funciona con herramientas de CI/CD?**

A: **Sí**, es standard en GitHub Actions, GitLab CI, etc.

```yaml
# github-actions/.github/workflows/main.yml
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      # Inyectar credenciales como variables de entorno
      - name: Run tests
        env:
          INSTAGRAM_USER: ${{ secrets.IG_USER }}
          INSTAGRAM_PASSWORD: ${{ secrets.IG_PASSWORD }}
        run: python3 interactive_analyzer.py
```

### **P: ¿Necesito 'python-dotenv' si solo uso variables de entorno?**

A: **Técnicamente no**, pero es recomendado:

- ✅ Carga automática desde `.env`
- ✅ Fácil debugging
- ✅ Estándar en la industria

### **P: ¿Cómo reseteo todo si algo falla?**

A: Script de limpieza:

```bash
#!/bin/bash
# Eliminar TODOS los archivos sensibles locales

rm -f .env
rm -f .env.local
rm -f credenciales.enc
rm -f .encryption_key
rm -f instagram_config.json
rm -f instagram_session.json

echo "✅ Datos sensibles eliminados"
echo "⚠️ Recuerda cambiar tu contraseña de Instagram"
```

---

## 📞 Soporte

Si tienes dudas sobre seguridad:

1. Revisa esta guía (SEGURIDAD.md)
2. Lee los comentarios en [instagram_config.py](instagram_config.py)
3. Consulta la [documentación de python-dotenv](https://github.com/theskumar/python-dotenv)
4. Revisa [INSTALAR.md](INSTALAR.md) para setup

---

## 📊 Resumen Visual

```
┌─────────────────────────────────────────────────────────┐
│                    TU ARCHIVO .env                      │
│                 (PRIVADO - En .gitignore)               │
├─────────────────────────────────────────────────────────┤
│ INSTAGRAM_USER=nico@instagram.com                       │
│ INSTAGRAM_PASSWORD=mi_contraseña_secreta_123           │
└─────────────────────────────────────────────────────────┘
            ↓
        (Encriptación Fernet)
            ↓
┌─────────────────────────────────────────────────────────┐
│              credenciales.enc (cifrado)                 │
│  gAAAAABlm...xK9wU0En0Ty (ilegible sin clave)         │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│         .encryption_key (solo tú tienes)                │
│  (se usa para desencriptar credenciales.enc)            │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│          .env.example (PÚBLICO - En Git)                │
│                   (Plantilla vacía)                     │
├─────────────────────────────────────────────────────────┤
│ INSTAGRAM_USER=tu_usuario_aqui                         │
│ INSTAGRAM_PASSWORD=tu_contraseña_aqui                  │
└─────────────────────────────────────────────────────────┘
            ↓
       (Para otros usuarios)
            ↓
┌─────────────────────────────────────────────────────────┐
│         Juan clona tu repo y ve .env.example             │
│         Juan crea su propio .env con SUS datos          │
│         Sus credenciales NUNCA se mezclan contigo       │
└─────────────────────────────────────────────────────────┘
```

---

**Última actualización:** 25 de Abril, 2026

🔒 **Seguridad es responsabilidad de todos**
