> [!abstract] Plan de consolidación — Sección 4 (2,781 → ~2,000 palabras)
> **Arco causal propuesto:** el historiador como *hacker* (desencuadernar el archivo y extraer datos frente a la lógica extractiva) → *arquitecto* (orquestación de *pipelines*, *workflows* y *data engineering*) → *agente* / *broker* (zonas transaccionales, conflicto y asimetrías entre comunidades epistémicas) → publicación de datos y pregunta de cierre (¿el depósito recrea el *documento-monumento*?).
>
> *Nota:* Esta sección rescata los materiales sobre **`broker` / *trading zones*** y **orquestación** que quedaron fuera de la versión redactada de `drafts/Historia Digital.md` (`notes/section_3/3.md`, `4.md`, `9.md`, `12.closing.md` y segunda mitad de `6.md`), además de `notes/section_1/2.x.untitled.md` y `2.y`. Conteo exacto con `.scripts/wordscount.py`.

| Parte | Archivos / fragmentos seleccionados (palabras) | Meta | Δ |
| :--- | :--- | :---: | :---: |
| **Apertura y 1. El historiador como *hacker*: desencuadernar y extraer** | `2.y` (205), `td23` (452), `Middleware and Redistribution.md` ¶5 (160) = **817** | **600** | −217 |
| **2. El historiador como *arquitecto*: *pipelines*, *workflows* y *data engineering*** | `William Turkel…` (270), `section_3/9.md` (162), `4.md` (238), `3.1.bullet points.md` (423) = **1,093** | **520** | −573 |
| **3. El historiador como *agente* (*broker*): zonas transaccionales y poder** | `2.x.untitled.md` (129), `section_3/3.md` (159), `section_3/4.md` (228), `section_3/6.md` (206), `trayectorias-afro.md` (64) = **786** | **580** | −206 |
| **4. Publicación de datos y cierre del artículo** | `section_3/12.closing.md` (85) + texto nuevo sobre *data papers* y retorno al *documento-monumento* = **85** | **300** | +215 |
| **Total** | **2,781** | **2,000** | **−781** |

---

## Apertura y 1. El historiador como *hacker*: desencuadernar y extraer — Meta: ~600 palabras

> [!todo] Plan de edición (−217 palabras)
> - **Integrar `notes/section_1/2.y.El historiador digital como *hacker* del archivo.md` (205 palabras):** *Hacking the Academy* (Cohen & Scheinfeldt 2013), definición creativa de *hacking* (Thomas 2002, extracto `^1984c0`) y apropiación situada desde el Sur Global como *tinkering*/*cacharreo* (Fiormonte & del Río 2018; Afanador-Llach 2020).
> - **Condensar `td23.md` (452 → ~200 palabras):** distinguir *web scraping* (replicación programática del gesto humano / semiestructurado; Taubes 1995; Brügger 2013) frente a *APIs* (límites diarios, restricciones legales/personales y acceso más acotado pero más matizado).
> - **Integrar `Middleware and Redistribution.md` ¶5 (l. 7, 160 → ~90 palabras):** tensión crítica clave —fotografiar volúmenes o descargar miles de imágenes en masa reproduce una práctica *extractiva e individualista* del patrimonio si no va acompañada de redistribución o apertura.
> - **Vacíos por redactar (+~140 palabras):** el esquema (`notes/section_4/0.Outline.md`) incluye dos pasos que **todavía no tienen nota propia**:
>   1. **OCR y HTR casero** (*homemade OCR/HTR*) para transformar objetos-imagen en datos textuales manipulables.
>   2. **Análisis de datos** (patrones, búsqueda, tokenización, vectorización) —mantenerlo breve y *operativo*, remitiendo a la **Sección 2** para no duplicar la explicación conceptual—.
> - **Matiz ético/legal sugerido:** añadir 1–2 oraciones sobre términos de servicio, carga de servidores, derechos de autor y cuidado patrimonial (en diálogo con la Sección 1).

![[notes/section_1/2.y.El historiador digital como *hacker* del archivo]]

![[notes/loose notes/td23]]

> [!note] Fragmento por extraer
> De `[[Toward a Graphic Epistemology-- Middleware and Redistribution]]` usar **solo** el párrafo 5 (l. 7, 160 palabras, cierre sobre prácticas extractivas y redistribución epistémica). Los párrafos 1, 3–4 y n. 8 fueron a la **Sección 2**; el párrafo 2 (Europeana) a la **Sección 1**.

---

## 2. El historiador como *arquitecto*: *pipelines*, *workflows* y *data engineering* — Meta: ~520 palabras

> [!todo] Plan de edición (−573 palabras)
> - **Abrir con `William Turkel - Talking with the Archive.md` (270 → ~150 palabras):** transición explícita del *«programming historian»* al *«digital architect»* (Turkel 2026; Hitchcock & Turkel 2026); tensión entre usar LLMs para cerrar la brecha código/hermenéutica y depender de compañías cerradas e intensivas en recursos.
> - **Rescatar `notes/section_3/9.md` (162 → ~100 palabras):** el historiador como *orquestador de arquitecturas digitales* y *Programming Historian* como infraestructura de *workflows* y metodologías (Afanador-Llach & Melo Flórez 2026). *(Revisar si queda alguna frase superpuesta con `drafts/Historia Digital.md`, l. 11 y 15.)*
> - **Condensar `4.md` (238 → ~110 palabras):** Joe Reis & Matt Housley (*data engineering* y sus *«undercurrents»*: gestión, DataOps, arquitectura, orquestación) aplicados a datos históricos que, más que grandes, suelen estar *en mal estado* y requieren limpieza/*wrangling*.
> - **Condensar `3.1.bullet points.md` (423 → ~160 palabras):** ecosistema modular de herramientas interoperables *tipo Lego* (Omeka, Zotero, Tropy), roles/permisos/auditoría en colaboración y módulos mínimos de datos (*Places, People, Documents, Events*).
> - **Pool adicional opcional:**
>   - `[[1.capturing]]` (117 pal.): caso *Neogranadina* (rescate, catalogación colaborativa y voluntarios).
>   - `[[3.0.General or project-based data collection tools]]` (176 pal.): *CrowdSheet* (Suzuki et al. 2018) / hojas de cálculo relacionales (Tyszkiewicz 2010).
>   - `[[notes/section_3/5]]` (221 pal.): analogía *frontend / middleware / backend* (Liu 2018; Drucker & Svensson 2016; Jannidis 2019), **si no se usó ya** en el borrador final de la Sección 3.
>   - `[[td10]]` / `[[td11]]` (co-creación y *prompt engineering*): solo 1 oración si se desea profundizar en IA generativa.

![[notes/loose notes/William Turkel - Talking with the Archive]]

![[notes/section_3/9]]

![[notes/loose notes/4]]

![[notes/loose notes/3.1.bullet points]]

---

## 3. El historiador como *agente* (*broker*): zonas transaccionales y poder — Meta: ~580 palabras

> [!todo] Plan de edición (−206 palabras)
> - **Fusionar `2.x.untitled.md` (129) + `section_3/3.md` (159) → ~140 palabras:** las dos notas definen la *zona transaccional* (*trading zone*) casi en los mismos términos. Unificar en una sola definición con Peter Galison (1997, pp. 803–844; resolver el marcador `(*desarrollar con [[key-authors/Peter-Galison]]*)` de `section_3/4.md`) y Max Kemman (2021).
> - **Rescatar `notes/section_3/4.md` (228 → ~190 palabras):** es la **pieza central no usada** del *broker* / *experto interaccional* (Collins 2002; Kemman 2021, pp. 142, 144): entender la pregunta histórica sin reducirla a problema técnico y traducir ambigüedades, silencios, rupturas y excepciones al lenguaje computacional.
> - **Ampliar la tríada comunitaria del esquema (+~60 palabras):** explicitar los tres interlocutores que aparecen en `notes/section_4/0.Outline.md` (*computer scientist*, *data scientist*, *information scientist* —archivistas, bibliotecarios y especialistas de TI/infraestructura—).
> - **Rescatar la segunda mitad de `notes/section_3/6.md` (~100 de 206 palabras) + `trayectorias-afro.md` (64 palabras):** el laboratorio/zona transaccional también implica negociación, conflicto y asimetrías de poder (Kemman 2021, pp. 114–132). `trayectorias-afro.md` funciona como microcaso preciso (SlaveVoyages: comunidad asimétrica, tensión hoja de cálculo → modelo relacional → *outliers* historiográficos). *(Omitir la primera mitad de `6.md` sobre laboratorios si ya se mantiene en `drafts/Historia Digital.md`, l. 13.)*

![[notes/section_1/2.x.untitled]]

![[notes/section_3/3]]

![[notes/section_3/4]]

![[notes/section_3/6]]

![[notes/loose notes/trayectorias-afro]]

---

## 4. Publicación de datos y cierre del artículo — Meta: ~300 palabras

> [!todo] Plan de edición (+215 palabras nuevas)
> - **Cerrar con la pregunta recursiva de `notes/section_4/0.Outline.md` (4.1.5):** *¿data papers y repositorios de datos constituyen otra representación del documento-monumento?* Esta pregunta une el final del artículo con la **hipótesis inicial** y con el «objeto digital» de Yuk Hui discutido en la **Sección 3** (`drafts/Historia Digital.md`, l. 17).
> - **Usar `notes/section_3/12.closing.md` (85 palabras):** cita de Max Kemman (2021, p. 156) sobre *digital history brokers* que transforman sus propias prácticas para que otros historiadores puedan trabajar con fuentes y metodologías digitales mediadas por infraestructuras. *(Ya está corregido `Kennan` → `Kemman`.)*
> - **Nota al pie metodológica opcional:** `[[obsolescencia]]` (persistencia de URLs, versiones de software y depósitos de datos usados en el propio artículo).

![[notes/section_3/12.closing]]

> [!note] Nota opcional al pie
> Evaluar incorporar `[[obsolescencia]]` como nota final sobre reproducibilidad y versionado del propio texto.

---

## Literatura citada en estos fragmentos (y referencias por verificar)

### Con nota local en `literatures/`
- **Cohen & Scheinfeldt (eds., 2013)** — *Hacking the Academy* ([Zotero](zotero://select/library/items/NKI28I9H))
- **Thomas (2002)** — *Hacker Culture* ([Zotero](zotero://select/library/items/8RDZTIZC)) *(extracto `^1984c0` enlazado desde `2.y`)*
- **Fiormonte & del Río (2018)** — *¿Por qué las Humanidades Digitales necesitan al sur?* ([Zotero](zotero://select/library/items/ZSX6793G))
- **Afanador-Llach (2020)** — *Humanidades Digitales “a lo colombiche”* ([Zotero](zotero://select/groups/197065/items/8QJVCP4C))
- **Kemman (2021)** — *Trading Zones of Digital History* ([Zotero](zotero://select/library/items/CGZXAIQG))
- **Turkel (2026)** — *Talking with the Archive, Part 1* ([Zotero](zotero://select/library/items/4YKWZX7N)) y *Part 2* ([Zotero](zotero://select/library/items/ZA2U7TM3))
- **Hitchcock & Turkel (2026)** — *Making Sense of the Emergence of Manslaughter* ([Zotero](zotero://select/library/items/NHUDN969))

### Referenciadas en los borradores (confirmar clave Zotero/BibTeX)
- **Desde `notes/section_3/`:** Afanador-Llach & Melo Flórez (2026), Collins (2002), Drucker & Svensson (2016), Galison (1997), Jannidis (2019), Liu (2018), Marino (2026, *ethnografía de labs en AL* en `6.md` n. 1).
- **Desde `notes/loose notes/`:** Brügger (2013, en `td23`), Reis & Housley (2022, en `4.md`), Suzuki et al. (2018, en `3.0`), Taubes (1995, en `td23`), Tyszkiewicz (2010, en `3.0`).
- **Pendiente:** clave de **`[@KnowledgeGraphsSemantic]`** en `William Turkel - Talking with the Archive.md` (no hay nota local con ese citekey en `literatures/`).
- **Literatura nueva por buscar (si se quiere reforzar §4.1.5):** *data papers* en historia/humanidades y crítica de repositorios FAIR / *document-monument* recursivo.

---

## Lista de revisión rápida

- [ ] Mover físicamente `notes/section_1/2.x.untitled.md` y `2.y.El historiador digital como *hacker* del archivo.md` hacia `notes/section_4/` cuando se consolide el borrador.
- [ ] Evitar duplicar `notes/section_3/6.md` (laboratorios) y `drafts/Historia Digital.md` (l. 13 y l. 29): aquí conservar solo conflicto, negociación y asimetrías (pp. 114–132).
- [ ] Verificar/crear referencia para `[@KnowledgeGraphsSemantic]` (`William Turkel - Talking with the Archive.md`).
- [ ] Resolver el marcador `(*desarrollar con [[key-authors/Peter-Galison]]*)` en `notes/section_3/4.md`.
- [ ] Redactar los tramos faltantes del *hacker*: **OCR/HTR casero**, **descarga automatizada de imágenes**, **análisis de datos operativo** y **publicación de datos (*data papers*)**.
- [ ] Verificar el conteo final tras los recortes con `python3 .scripts/wordscount.py notes/section_4`.

---

## Notas
