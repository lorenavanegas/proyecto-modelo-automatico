# Guía paso a paso (desde cero) y checklist de entrega

Esta guía asume **Windows 10 u 11** y que **no sabes nada de Python** todavía. Sigue los pasos en orden.

---

## Parte A — Instalar lo indispensable

### A1. Instalar Python

1. Abre el navegador y entra en **https://www.python.org/downloads/**
2. Descarga el instalador para Windows (botón amarillo **Download Python 3.x.x**).
3. Ejecuta el instalador.
4. **Muy importante:** marca la casilla **“Add python.exe to PATH”** (añadir Python al PATH) antes de pulsar **Install Now**.
5. Al terminar, cierra el instalador.

**Comprobar que funcionó:**

1. Pulsa las teclas **Windows + R**, escribe `cmd` y pulsa Enter (se abre la “símbolo del sistema”).
2. Escribe exactamente:

   ```text
   python --version
   ```

3. Pulsa Enter. Debe aparecer algo como `Python 3.12.x` o similar. Si dice que no reconoce el comando, repite la instalación marcando **Add to PATH** o usa “Modify” en el instalador para añadir PATH.

### A2. Instalar Git (para subir el proyecto a GitHub o GitLab)

1. Entra en **https://git-scm.com/download/win**
2. Descarga y ejecuta el instalador; puedes dejar las opciones por defecto (incluye **Git Bash** y integración con el Explorador).

**Comprobar:**

En `cmd`:

```text
git --version
```

Debe mostrar la versión de Git.

---

## Parte B — Copiar el proyecto a tu carpeta y preparar el entorno

### B1. Ubicar la carpeta del proyecto

El proyecto debe ser una carpeta que contenga al menos:

- `ml_transporte_supervisado.py`
- `requirements.txt`
- carpeta `docs`
- carpeta `tests`

En los ejemplos usaremos la ruta `C:\Users\TU_USUARIO\transporte_ml` (cambia `TU_USUARIO` por tu nombre de usuario de Windows).

### B2. Abrir la terminal en esa carpeta

1. Abre el **Explorador de archivos** y entra en la carpeta del proyecto.
2. Haz clic en la barra de direcciones, escribe `cmd` y pulsa Enter.  
   Se abrirá el símbolo del sistema **ya dentro** de esa carpeta.

### B3. Crear un entorno virtual (recomendado)

Escribe **línea por línea** (Enter al final de cada una):

```text
python -m venv .venv
```

Luego **activa** el entorno:

```text
.venv\Scripts\activate
```

Si funcionó, verás `(.venv)` al principio de la línea del comando.

### B4. Instalar dependencias

Con el entorno activado (`(.venv)` visible):

```text
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Espera a que termine (puede tardar varios minutos la primera vez).

---

## Parte C — Ejecutar el programa y generar datos

Con la terminal **en la carpeta del proyecto** y **(.venv) activado**:

```text
python ml_transporte_supervisado.py --muestras 3000
```

**Qué debe pasar:**

- Se crea o actualiza el archivo `datos_transporte_sinteticos.csv` en la misma carpeta.
- En pantalla salen números: MAE, R² y un informe de clasificación.

**Si sale error** “No module named …”, vuelve a B4 y asegúrate de que `pip install -r requirements.txt` terminó sin errores y que el entorno `.venv` está activado.

---

## Parte D — Ejecutar las pruebas automáticas

Misma carpeta, mismo entorno activado:

```text
python -m unittest discover -s tests -v
```

Al final debe decir **OK** y el número de pruebas (por ejemplo **Ran 8 tests**).

Guarda una **captura de pantalla** de esta salida para el video o el informe de pruebas.

---

## Parte E — Subir todo a GitHub o GitLab

### E1. Crear cuenta y nuevo repositorio

- En **GitHub** (https://github.com) o **GitLab** (https://gitlab.com), crea una cuenta si no tienes.
- Crea un **nuevo repositorio** vacío (sin README si vas a subir desde tu PC; si ya tiene README, no pasa nada, puedes fusionar después).
- Copia la **URL** del repositorio (HTTPS), por ejemplo:  
  `https://github.com/tu-usuario/transporte_ml.git`

### E2. Inicializar Git en tu carpeta (solo la primera vez)

En `cmd` dentro de la carpeta del proyecto:

```text
git init
git add .
git commit -m "Entrega: datos sinteticos, codigo ML, documentacion y pruebas"
git branch -M main
git remote add origin PEGA_AQUI_LA_URL_DE_TU_REPO
git push -u origin main
```

La primera vez Git puede pedirte **usuario y contraseña**; en GitHub suele usarse un **token personal** en lugar de la contraseña de la cuenta (busca en Google: “GitHub personal access token”).

### E3. Invitar al tutor como colaborador

- **GitHub:** Repositorio → **Settings** → **Collaborators** → añadir el correo o usuario del tutor.
- **GitLab:** Proyecto → **Manage** → **Members** → invitar con rol **Developer** o el que indique tu docente.

### E4. Verificar enlaces directos (para el PDF)

En GitHub/GitLab, abre cada archivo y copia la URL del **navegador** (enlace permanente al archivo en la rama `main`). Los necesitarás en el PDF:

1. `datos_transporte_sinteticos.csv` — archivos de fuentes de datos  
2. `ml_transporte_supervisado.py` — código fuente  
3. `docs/DESCRIPCION_DE_LOS_DATOS.md` — descripción de datos (o el PDF si lo subes aparte)  
4. `docs/PRUEBAS_REALIZADAS.md` — pruebas  
5. Enlace al **video** (YouTube “No listado”, Drive con permiso de visualización, etc.)

---

## Parte F — Documentos en PDF

Tu institución pide un **único PDF** con **enlaces** a lo anterior.

### F1. Descripción de datos y pruebas

Opciones sencillas:

- Abre `docs/DESCRIPCION_DE_LOS_DATOS.md` en **Visual Studio Code**, **Word** o un editor Markdown online, revisa el contenido y exporta o imprime a **PDF**; súbelo al repo (por ejemplo `docs/DESCRIPCION_DE_LOS_DATOS.pdf`) y enlázalo desde el PDF de entrega.
- Igual con `docs/PRUEBAS_REALIZADAS.md` → `PRUEBAS_REALIZADAS.pdf`.

Si el profesor acepta Markdown en el repo, puedes enlazar directamente al `.md` en GitHub/GitLab sin convertir (confirma con el tutor).

### F2. Contenido sugerido del PDF de entrega (portada + enlaces)

En la primera página: nombre de la materia, equipo, fecha, título del proyecto.

Luego una sección **“Enlaces del repositorio”** con viñetas:

- **Repositorio:** `https://...`
- **Datos (CSV):** `https://.../blob/main/datos_transporte_sinteticos.csv`
- **Código Python:** `https://.../blob/main/ml_transporte_supervisado.py`
- **Descripción de datos:** `https://...`
- **Documento de pruebas:** `https://...`
- **Video (máx. 5 min):** `https://...`

Exporta este documento desde Word o Google Docs a **PDF** y entrégalo según las indicaciones del campus.

---

## Parte G — Video (máximo 5 minutos)

**Requisitos:** claridad, precisión y que **participen todos los integrantes** (por ejemplo: cada uno habla 30–60 s de una parte).

**Guión sugerido (ajusta tiempos):**

1. **Integrante A (30 s):** Qué problema aborda el proyecto (predecir tiempo de viaje / congestión con datos sintéticos).
2. **Integrante B (45 s):** Muestra el repositorio en el navegador: CSV, código, carpetas `docs` y `tests`.
3. **Integrante C (90 s):** Comparte pantalla: terminal con `python --version`, activación de `.venv`, `pip install -r requirements.txt`, luego `python ml_transporte_supervisado.py --muestras 3000` y lee en voz alta **una** métrica (MAE y R²).
4. **Integrante D (60 s):** Misma terminal: `python -m unittest discover -s tests -v` y muestra el **OK**.
5. **Cierre (30 s):** Limitaciones (datos no reales) y cómo se mejoraría con GTFS-RT o datos abiertos.

Sube el video a **YouTube (No listado)** o **Google Drive** (cualquiera con enlace) y pon ese enlace en el PDF.

---

## Checklist final antes de entregar

- [ ] Python instalado con **PATH** y `python --version` funciona.
- [ ] `pip install -r requirements.txt` sin errores.
- [ ] Existe `datos_transporte_sinteticos.csv` y está **commiteado** y **pusheado**.
- [ ] Pruebas: `python -m unittest discover -s tests -v` → **OK**.
- [ ] Tutor añadido como colaborador en GitHub/GitLab.
- [ ] PDF de entrega con **todos los enlaces** y enlace al **video ≤ 5 min** con **todo el equipo** en el audio.

---

Si algo falla, anota el **mensaje de error completo** de la terminal y pídele ayuda a tu docente o compañero con esa captura; casi siempre el problema es Python sin PATH o olvidar activar `.venv`.
