# 🚀 INSTALACIÓN - SISTEMA EXPERTO EN MARKETING DIGITAL

## ⚡ Instalación Rápida (Recomendado)

### Opción 1: Instalar desde `requirements.txt`

```bash
# Navega a la carpeta del proyecto
cd /Users/macbookpro/Documents/Nico\ Amado/Académico/Trabajos\ Universidad/Desarrollo\ \&\ Programación/Sistemas\ Expertos/Sistema-Experto

# Instala las dependencias
pip install -r requirements.txt
```

### Opción 2: Instalar dependencias individuales

```bash
pip install instagrapi
pip install requests
```

### Opción 3: Usar el script de instalación

```bash
python3 setup.py
```

---

## ✅ Verificar Instalación

Después de instalar, ejecuta el programa:

```bash
python3 interactive_analyzer.py
```

El programa automáticamente verificará que todas las dependencias estén instaladas.

---

## 🔧 Solucionar Problemas

### Error: "No module named 'instagrapi'"

```bash
pip install --upgrade instagrapi
```

### Error: "No module named 'requests'"

```bash
pip install requests
```

### Instalar todo de nuevo (si hay problemas)

```bash
pip install --upgrade --force-reinstall -r requirements.txt
```

---

## 📦 Dependencias Requeridas

| Paquete | Versión | Uso |
|---------|---------|-----|
| **instagrapi** | >= 2.0.0 | Scraping de Instagram |
| **requests** | >= 2.28.0 | HTTP requests |

---

## 🎯 Próximos Pasos

Una vez instaladas las dependencias:

1. Ejecuta: `python3 interactive_analyzer.py`
2. Elige una opción del menú
3. Ingresa tus datos o conecta tu Instagram
4. Recibe análisis personalizado

¡Listo! 🎉
