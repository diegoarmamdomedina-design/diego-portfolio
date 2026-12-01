# Diego Medina — landing personal

Sitio estático en español: **¿Quién es Diego Medina?**  
Estudiante y desarrollador de software en Formosa, Argentina.

Stack: HTML5, CSS3, JavaScript. Publicación pensada para **GitHub + Vercel**, sin frameworks, sin base de datos y sin servicios pagos.

## Cómo verlo en local

Desde esta carpeta (`DiegoPortfolio`):

```bash
python3 -m http.server 8080
```

Abrí [http://127.0.0.1:8080](http://127.0.0.1:8080) en el navegador.

También sirve cualquier servidor estático (`npx serve`, la extensión Live Server, etc.). No hace falta `npm install` ni un paso de build.

## Archivos

```
index.html
css/styles.css
js/main.js
assets/favicon.svg
assets/photo-placeholder.svg
assets/og-image.png
assets/apple-touch-icon.png
cv/CV-Diego-Medina.pdf   ← marcador; reemplazar por el CV real
robots.txt
vercel.json
README.md
.gitignore
```

## Qué tenés que completar

Todo lo marcado **`[COMPLETAR: …]`** en la página y acá. No hay URLs inventadas.

| Dato | Estado | Dónde |
| --- | --- | --- |
| Fotografía | Marcador SVG | Reemplazar `assets/photo-placeholder.svg` (o poner un JPG/WebP y cambiar el `src` de la imagen en `index.html`) y el `alt` |
| Correo | Placeholder | Sección Contacto |
| Teléfono | Placeholder | Sección Contacto (podés borrar el ítem si no querés mostrarlo) |
| LinkedIn | `href="#"` deshabilitado | Pegar la URL real y quitar la clase `is-placeholder` |
| Institución / detalle de la carrera | Placeholder | Formación académica |
| Habilidades personales | Lista de marcadores | Completar o borrar ítems |
| Objetivos profesionales | Tres frases guía | Reescribir con metas reales de estudiante |
| CV PDF | Archivo marcador | Sobrescribir `cv/CV-Diego-Medina.pdf` |
| Demos de proyectos | `href="#"` | Solo si existe una demo pública |
| Open Graph URL | Sin dominio todavía | Cuando Vercel te dé la URL, podés agregar `og:url` |

### GitHub (ya enlazado)

Perfil: [https://github.com/diegoarmamdomedina-design](https://github.com/diegoarmamdomedina-design)

| Proyecto | Repositorio | Presentación (material académico, no experiencia extra) |
| --- | --- | --- |
| REPAN | [github.com/.../REPAN](https://github.com/diegoarmamdomedina-design/REPAN) | [Presentación](https://diegoarmamdomedina-design.github.io/repan-presentacion/) |
| Red de Empleo Joven Formosa | [github.com/.../RedDeEmpleoJovenFormosa](https://github.com/diegoarmamdomedina-design/RedDeEmpleoJovenFormosa) | [Presentación](https://diegoarmamdomedina-design.github.io/RedEmpleoJovenFormosa-Presentacion/) |
| Pesca Formosa | [github.com/.../App-Pesca-Formosa-](https://github.com/diegoarmamdomedina-design/App-Pesca-Formosa-) | [Presentación](https://diegoarmamdomedina-design.github.io/pesca-formosa-presentacion/) |

**Importante:** REPAN, RedDeEmpleoJovenFormosa y App-Pesca-Formosa- están **privados**. Quien visite la landing verá un 404 de GitHub hasta que los pases a públicos (Settings → Change repository visibility → Public).

No se muestran ClaseGit1, pruebagit ni Spoon-Knife.

## Subir a GitHub

1. Creá un repositorio **nuevo y vacío** (sin README automático si esta carpeta ya tiene uno).
2. En esta carpeta:

```bash
git init
git add .
git commit -m "Sitio estático de presentación de Diego Medina"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/TU_REPO.git
git push -u origin main
```

Si Git pregunta nombre y correo, usá tu identidad. No hace falta Git LFS ni GitHub Pages para este sitio (Vercel alcanza).

## Publicar en Vercel (gratis)

1. Entrá a [https://vercel.com](https://vercel.com) con tu cuenta de GitHub.
2. **Add New… → Project** e importá este repositorio.
3. Framework Preset: **Other**. Build Command vacío. Output Directory vacío (raíz).
4. Deploy. Vercel sirve `index.html` sin configuración extra (`vercel.json` solo limpia URLs y agrega encabezados básicos).
5. Copiá el dominio `*.vercel.app` y, si querés, agregalo como `og:url` en `index.html`.

No se usa plan pago, CMS, analytics de pago ni backend.

## Tema claro / oscuro

El botón del encabezado guarda la preferencia en `localStorage` (`diego-medina-theme`). La primera visita respeta `prefers-color-scheme`.

## Accesibilidad y SEO incluidos

Saltar al contenido, HTML semántico, contraste pensado para WCAG, `lang="es"`, título/descripción/Open Graph, `robots.txt`.
