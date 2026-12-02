# Tablero de marca — Diego Medina

Identidad visual de la landing personal. Los valores de color se inspiran en una paleta profesional (rojo/naranja en claro; plata, negro y blanco en oscuro, al modo Ultra Instinto). **No es una identidad de anime, fandom ni videojuego:** no hay llamas, rayos, neón, esferas, kanji ni iconografía de Dragon Ball. El hover usa un resplandor CSS discreto (Ki en claro, Ultra Instinto en oscuro).

Sitio: `C:\Users\diego\Documents\DiegoPortfolio`  
Vista local: http://127.0.0.1:8080/  
Producción: https://diego-portfolio-one-rho.vercel.app/

## Tipografía

- Familia: **Arial** únicamente (400 y 700). Sin Google Fonts, sin otras familias.
- Tamaños (px):

| Uso | Token CSS | Tamaño |
| --- | --- | --- |
| Título principal (h1) | `--fs-h1` | 48 |
| Título de sección (h2) | `--fs-h2` | 32 |
| Subtítulo (h3) | `--fs-h3` | 22 |
| Cuerpo | `--fs-body` | 16 |
| Navegación y botones | `--fs-ui` | 16 |
| Texto chico | `--fs-small` | 14 |
| Kicker / etiqueta | `--fs-kicker` | 13 |

## Logo

Marca original **DM** (monograma geométrico). Archivos:

| Archivo | Uso |
| --- | --- |
| `assets/logo-light.svg` | Encabezado, tema claro: cuadrado rojo `#B91C1C`, D blanca, M `#171717`, barra naranja `#F97316` |
| `assets/logo-dark.svg` | Encabezado, tema oscuro: cuadrado `#1C1C1C`, D blanca, M `#C0C0C0`, barra roja `#B91C1C` (único rojo del tema oscuro) |
| `assets/favicon.svg` | Favicon: cuadrado rojo, DM blanca, acento naranja |

Prohibido: esferas, estrellas de cuatro puntas, nubes, kanji, llamas, rayos o cualquier figura de Dragon Ball.

## Tema claro (60 / 30 / 10)

60 % blanco, 30 % neutros, 10 % rojo/naranja.

| Color | HEX | Uso |
| --- | --- | --- |
| Blanco | `#FFFFFF` | Fondo |
| Gris | `#F5F5F5` | Superficies |
| Texto | `#171717` | Texto principal |
| Rojo | `#B91C1C` | Primario, botones, logo |
| Naranja | `#F97316` | Acentos solamente (kicker, barra del logo) |

Botones principales: fondo rojo `#B91C1C` + texto blanco `#FFFFFF`.  
Sin azul, verde ni violeta.

## Tema oscuro (Ultra Instinto)

| Color | HEX | Uso |
| --- | --- | --- |
| Negro | `#0D0D0D` | Fondo |
| Grafito | `#1C1C1C` | Superficies |
| Gris medio | `#404040` | Bordes y acento de interfaz |
| Plata | `#C0C0C0` | Botones, texto secundario, primario de UI |
| Blanco | `#FFFFFF` | Texto principal |

Botones: fondo plateado `#C0C0C0` + texto negro `#0D0D0D`.  
Rojo `#B91C1C` **solo en el logo**. Sin neón, llamas ni rayos.

## Tokens CSS

Definidos en `css/styles.css` para `html[data-theme="light"]` y `html[data-theme="dark"]`:

- `--background`
- `--surface`
- `--text-primary`
- `--text-secondary`
- `--primary`
- `--accent`
- `--border`
- `--button-background`
- `--button-text`
- `--logo-primary`
- `--logo-secondary`
- `--ki-core`, `--ki-mid`, `--ki-ring`, `--ki-shadow` (resplandor de hover)

## Hover (Ki / Ultra Instinto)

Resplandor CSS con los colores de marca. No es un aura de personaje.

| Tema | Tratamiento |
| --- | --- |
| Claro (Ki) | Rojo `#B91C1C` y naranja `#F97316` en sombras suaves |
| Oscuro (Ultra Instinto) | Plata `#C0C0C0` y blanco `#FFFFFF` en sombras suaves |

Aplicado a botones, logo, foto, navegación, tarjetas de contacto y spotlight de proyectos (`--spot-x` / `--spot-y` en `.project-card`).  
`prefers-reduced-motion: reduce` apaga transformaciones, animaciones, el spotlight y el resplandor de movimiento.

## Copy del hero

- **Hola, soy Diego Medina.**
- Estudiante de Desarrollo de Software
- Actualmente curso la carrera de Técnico Superior en Software en el Instituto Superior Fermosa. Durante mi formación he participado en proyectos académicos utilizando tecnologías como C#, .NET MAUI, ASP.NET Core y bases de datos SQL. Me interesa continuar aprendiendo sobre el desarrollo de aplicaciones móviles, sistemas backend e integración de servicios.
- Chips: C#, .NET MAUI, ASP.NET Core, SQL Server
- Acciones: GitHub, LinkedIn, Correo, Ver proyectos, Descargar CV

## Contenido que no se inventa

Tecnologías en el hero: C#, .NET MAUI, ASP.NET Core, SQL Server. Sin porcentajes ficticios.

Proyectos (mismas tres tarjetas): REPAN, Red de Empleo Joven Formosa, Pesca Formosa.

Contacto: GitHub, LinkedIn, correo `diegoarmamdomedina@gmail.com`, teléfono `3718600405` (`tel:+543718600405`).

CV (`cv/CV-Diego-Medina.pdf`): A4, Arial, blanco/negro y rojo discreto `#B91C1C`. Incluye la foto de la landing y el mismo teléfono.
