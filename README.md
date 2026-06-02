# Luisana Universe 🌌

Una galaxia interactiva hecha como regalo: se entra con una huella biométrica,
nace un corazón de estrellas, se despliega la galaxia y cada planeta esconde una carta.

## Cómo abrirlo

- **Rápido:** abrí `galaxia-luisana.html` con doble clic en el navegador.
- **Con música (recomendado):** servir la carpeta por HTTP para que el audio cargue sin
  bloqueos del navegador. Doble clic en `start-windows.bat` (necesita Python) y se abre en
  `http://localhost:8000/galaxia-luisana.html`.
- **Online:** subiéndolo a GitHub Pages (ver más abajo) funciona todo, incluido el audio.

## Acceso

- Usuario: `Luisana`
- Contraseña: `3005`
- Después, mantené presionada la huella unos segundos.

## Estructura del proyecto

```
luisana-universe/
├── index.html              # redirige a la galaxia (entrada del sitio)
├── galaxia-luisana.html    # la página principal
├── logo.png                # logo / ícono de la pestaña
├── assets/
│   ├── music/
│   │   └── cancion.mp3      # música de fondo
│   └── sounds/
│       └── Poop.mp3.mp3     # sonido al abrir un planeta
├── server.py               # servidor local opcional (para la música)
├── start-windows.bat       # lanza el servidor en Windows
├── README.md
└── .gitignore
```

## Personalizar

- Los textos de los planetas y del corazón están en `galaxia-luisana.html`, dentro del
  arreglo `planetas` y del objeto `corazonInfo`.
- Para cambiar la música, reemplazá `assets/music/cancion.mp3`.

## Tecnología

Three.js (3D), HTML5 Audio y JavaScript puro. Sin frameworks ni backend.
