# Semana Santa de Melilla - Sitio Web

Sitio web estático sobre la Semana Santa de Melilla, declarado de Interés Turístico Nacional.

## Descripción

Una página web informativa sobre las cofradías, itinerarios, horarios y tradiciones de la Semana Santa de Melilla. Diseñada con estética cofrade y funcionalidad de asistente virtual.

## Características

- ✨ Diseño visual con tema cofrade (rojos y dorados)
- 📱 Totalmente responsive (mobile-first)
- 📅 Información sobre cofradías y itinerarios
- 🖼️ Galería de imágenes
- 💬 Asistente virtual con preguntas frecuentes
- 🌍 Preparado para GitHub Pages

## Estructura de Archivos

```
C:\Users\Public\prueba\
├── index.html          ← Página principal
├── server.py           ← Servidor proxy/backend
├── ngrok/             ← Directorio con ngrok.exe
├── README.md           ← Esta documentación
└── ...                Otros archivos
```

## Despliegue en GitHub Pages

### Paso 1: Crear repositorio
1. Ve a https://github.com y crea un nuevo repositorio público
2. Nombra el repo (ej: `semana-santa-melilla`)

### Paso 2: Subir archivos
1. Copia todos los archivos de esta carpeta al repositorio
2. O usa git:

```bash
git init
git add .
git commit -m "Semana Santa de Melilla - sitio web"
git remote add origin https://github.com/tu-usuario/tu-repo.git
git branch -M main
git push -u origin main
```

### Paso 3: Configurar GitHub Pages
1. Ve a la configuración del repositorio (Settings)
2. En el menú lateral, haz clic en "Pages"
3. Configura:
   - **Source**: Selecciona "Deploy from a branch"
   - **Branch**: Selecciona "main" (o "root")
   - **Folder**: Selecciona "/ (root)"
4. Guarda y espera unos minutos

### Paso 4: Acceder
Tu sitio estará disponible en:
`https://tu-usuario.github.io/tu-repo/`

## Ejecutar Localmente

```bash
python server.py
```

Luego abre http://localhost:8081 en tu navegador.

## Tecnologías Utilizadas

- HTML5 semántico
- CSS3 personalizado con variables
- Diseño responsive con Grid y Flexbox
- JavaScript vanilla para el asistente interactivo
- Fuentes: Georgia, serif (estética cofrade tradicional)