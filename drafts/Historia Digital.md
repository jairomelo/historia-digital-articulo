

## **Historia Digital como infraestructura de investigación histórica**

En su sentido más amplio, la historia digital da cuenta de la interacción entre la práctica de la investigación histórica y la computación. Esta relación ha atravesado etapas en las que técnicas y dispositivos inicialmente ajenos a la historiografía terminan siendo adoptados por la mayoría de los historiadores. Consecuentemente, resulta cada vez más frecuente considerar innecesaria, o incluso errónea, la distinción entre historiadores digitales y “analógicos”.[^1] Sin pretender refutar esa apreciación, esta sección sostiene que la consolidación de un ecosistema dominante basado en software como servicio (SaaS) y computación en la nube impulsa un proceso de infraestructuración que reposiciona al historiador digital hacia la gestión de datos de investigación (GDI). 

Aunque el uso de computadoras en la historia se remonta a la década de 1950, su vínculo temprano con la cliometría y el análisis estadístico generó tensión entre la computación y la historiografía. En “The Revival of Narrative”, Lawrence Stone criticó el enorme costo del personal requerido para convertir fuentes históricas en datos procesables y la dependencia de unidades centrales capaces de leer las cintas magnéticas donde se almacenaban.[^2] La popularización de las computadoras personales entre fines de la década de 1970 y de 1980 favoreció un tímido acercamiento de los historiadores a los dispositivos de cómputo, centrado en el uso de procesadores de texto, aplicaciones para la gestión de bases de datos, hojas de cálculo y análisis estadísticos.[^3] Posteriormente, el desarrollo de dispositivos de almacenamiento portátil independientes de la máquina, particularmente los discos compactos, impulsó la exploración de las capacidades multimedia de los dispositivos computacionales en proyectos tales como *Who Built America?*,[^4] *The Transatlantic Slave Trade Database*,[^5] o la Colección Clásicos Tavera.[^6] En paralelo, la masificación de Internet y la popularización de la World Wide Web fomentaron que la historia digital se asociase con la web y en particular con la digitalización de fuentes históricas.[^7]

En contraposición a la historia científica que partía de la promesa del “historiador programador”,[^8] esta “nueva” historia digital se desarrolla de la mano del uso de herramientas digitales puestas al alcance de los historiadores.[^9] Es difícil negar que el acceso a dispositivos de cómputo y la adopción de interfaces de usuario cada vez más “amigables” redujeron significativamente la brecha digital para los historiadores. Como han señalado diversos historiadores, el uso de computadoras puede considerarse ubicuo e integral en el proceso de investigación y publicación histórica actual.[^10] No obstante, como señalan Fickers, Tatarinov y Heijden, el uso de herramientas digitales no implica necesariamente una transformación de las prácticas y tradiciones analógicas.[^11] En lugar de una relación asimétrica entre historia digital y analógica, lo que se ha hecho evidente es una práctica híbrida en la que el acercamiento a la huella histórica está mediado por lo digital y lo computacional.[^12] La lectura de la fuente persiste como una acción directa del historiador, en principio, mas la búsqueda depende del motor de búsqueda y la capacidad de la aplicación para filtrar o combinar resultados de manera eficiente. Al mismo tiempo, los resultados que brinda el buscador varían entre plataformas y dependen de la calidad de los metadatos, de la capacidad de ofrecer búsquedas de texto completo y de segmentar dichas búsquedas para recolectar información a partir de coincidencias textuales o semánticas.

En cierto modo, la historia digital contemporánea persiste como un área de la historia interesada en explorar metodologías para “domar la abundancia” del archivo digital. En 2008, los historiadores Daniel J. Cohen y William J. Turkel destacaron el uso de algoritmos para manipular corpus masivos de texto y, con ello, favorecer la serendipia. Los avances en técnicas de OCR y los servicios de bibliotecas digitales como Google Books o ProQuest abrieron la posibilidad de buscar información más allá de los límites lineales del archivo físico.[^13] De esta idea surgen proyectos como *The Programming Historian*, interesados no en replicar la historia cuantitativa de la década de 1960, sino en desarrollar las habilidades necesarias para sumergirse en un océano de fragmentos textuales.[^14] No obstante, escribir código se considera una habilidad marginal en la metodología de la historia y, en general, no se percibe como un complemento de la tradicional crítica de fuentes. Incluso cuando la historia digital forma parte integral o complementaria del currículo de formación de nuevos historiadores, la programación no es usualmente central en el programa.[^15]

Si el algoritmo es el guardián del archivo, se entendería que comunicarse en su lenguaje es indispensable para acceder a los documentos. Pero esto no implica que el historiador deba convertirse en programador; en la concepción de la nueva historia digital, lo indispensable es la habilidad de colaborar y trabajar de manera interdisciplinaria con las comunidades que traen consigo la experticia tanto de la computación como de las ciencias de la información.[^16] Dicha colaboración dista de ser novedosa,[^17] pero progresivamente el enfoque deja de ser la digitalización y la creación de métodos sofisticados para recuperar información para centrarse en el desarrollo de infraestructuras epistémicas o laboratorios.[^18] El laboratorio resuelve la tensión generada por la idea de que “el historiador debe ser programador” mediante la creación de un espacio de reunión física o virtual para el intercambio y la creación de conocimiento a nivel local.[^19] El laboratorio va más allá de ser un espacio de incubación de proyectos; también es un nodo para la interconexión de infraestructuras de cómputo e información y un espacio de negociación entre comunidades epistémicas asimétricas.[^20]

La ejecución de un proyecto de historia digital suele implicar la orquestación de arquitecturas de software y hardware para recolectar, almacenar, procesar y preservar los datos obtenidos y generados durante la investigación, lo cual exige con frecuencia consultar plataformas proveedoras de información e integrar servicios (institucionales o comerciales) de software como servicio (SaaS), almacenamiento en la nube y cómputo. El laboratorio constituye un tipo de infraestructura de investigación que facilita dicha orquestación, la cual no involucra únicamente aspectos técnicos o de costos, sino también criterios éticos y políticos, como la salvaguarda del patrimonio digital, la protección de datos personales y la soberanía tecnológica.[^21] Al operar como una infraestructura local conectada con redes globales, el laboratorio permite gestionar con mayor claridad los requerimientos de la normatividad e idiosincrasia propias de su contexto: optar o no por software abierto, elegir almacenamiento en la nube o infraestructura propia (*on-premises*), e integrar proveedores comerciales (por ejemplo, Amazon Web Services o Google Cloud) o sistemas institucionales de cómputo de alto rendimiento (HPC).

Lejos de constituir elecciones técnicas aisladas, estas decisiones se insertan en el ciclo de vida de los datos de investigación. Desde una perspectiva historiográfica, este ciclo da cuenta de las fases que van desde la selección de las fuentes hasta su publicación, pasando por su organización, transformación, edición y análisis.[^22] La Figura 1 representa dicho ciclo, cuyo núcleo es la gestión y el almacenamiento de datos; es decir, la infraestructura necesaria para almacenar objetos digitales, entendidos como la combinación de artefactos y metadatos,[^23] y sus derivaciones intermedias y procesadas durante el proyecto de investigación y a largo plazo. 

**\<Insertar Imagen 1 aquí\>**

Figura 1\. Ciclo de vida de los datos en la investigación histórica digital. En el núcleo del ciclo se encuentran el almacenamiento y la gestión de los datos y objetos digitales de investigación. La capa intermedia representa las fases centrales del ciclo, mientras que la capa exterior representa algunos procesos y conceptos integrales de cada etapa. El proceso se representa como un ciclo secuencial, aunque en la práctica suele ser iterativo y no lineal.[^24]

Más que suponer un retorno al cientificismo o formalismo, como el que marcó a la cliometría, la articulación entre historia digital y GDI exige problematizar qué se entiende por “dato” en un proceso de investigación centrado en el acceso, la manipulación, el análisis y la reutilización de fuentes históricas. Desde la perspectiva del historiador, sus fuentes de estudio son los documentos: vestigios de la experiencia humana materializados en folios, libros, pinturas o videos; es decir, dispositivos culturales portadores de sentido. Como indicó Christof Schöch, muchas de esas dimensiones no son digitalizables, por lo que propone concebir los datos humanísticos como “una abstracción digital, construida selectivamente y accionable por máquina, que representa algunos aspectos de un objeto dado de investigación humanística”.[^25] Dichos aspectos pueden ser desestructurados, como la acumulación de palabras e imágenes en un corpus de textos, o tener cierto nivel de estructuración, como pueden ser metadatos asociados a cada uno de los objetos de este corpus o entidades etiquetadas en el cuerpo del texto.

En buena medida, el propósito de la historia digital como GDI consiste en equilibrar la tensión entre escasez y abundancia. Aunque los historiadores digitales han dedicado gran parte de sus esfuerzos a “domar la abundancia”, el medio digital es sumamente frágil y puede revertir rápidamente hacia la escasez. Ya en 2003, Roy Rosenzweig advirtió que el crecimiento vertiginoso de objetos digitales y digitalizados descansaba en soportes vulnerables, expuestos a la eliminación permanente, el bloqueo o la inaccesibilidad.[^26] Un caso paradigmático fue el ciberataque a la Biblioteca Británica en 2023, en el que el grupo Rhysida accedió a la red, extrajo información y cifró sistemas para exigir un rescate, destruyendo además parte de los servidores para obstaculizar la recuperación. Aunque la institución conservaba copias de seguridad de sus colecciones y metadatos, carecía de infraestructura viable para restaurarlas con prontitud, un problema agravado por su dependencia de aplicaciones obsoletas incapaces de operar en una arquitectura moderna y segura.[^27] 

Asimismo, la información digital es vulnerable a los vaivenes políticos, culturales e institucionales. Distintos gobiernos o agendas pueden bloquear o eliminar colecciones consideradas adversas, pero también desfinanciar la actualización de infraestructuras y al personal encargado de sostenerlas. En América Latina, diversas iniciativas de digitalización impulsadas al calor del V Centenario de 1492 y las efemérides bicentenarias promovieron la adopción de plataformas cerradas como *ArchiDoc*, propiedad de Informática El Corte Inglés.[^28] El caso del Archivo General de la Nación de Colombia resulta ilustrativo: tras dejar de actualizarse en 2016 y, ante un cambio de rumbo directivo en 2017 que no resolvió la migración a una nueva plataforma, ArchiDoc colapsó en mayo de 2023, dejando temporalmente inaccesibles millones de imágenes digitalizadas.[^29] El colapso de ArchiDoc provocó una fuerte reacción por parte de un sector de la comunidad de historiadores colombianos,[^30] evidencia de hasta qué punto el trabajo histórico cotidiano se apoya en plataformas digitales que suelen darse por sentadas hasta que fallan.

En definitiva, el trabajo cotidiano del historiador supone un enfoque híbrido para buscar, leer y analizar información histórica. Aunque la mayoría no se acerca a los objetos digitales ni a los datos desde el código, lo cierto es que plataformas, algoritmos y arquitecturas orientadas a “domar la abundancia” median qué puede buscarse y encontrarse. Asociar la historia digital con la GDI favorece la organización y preservación de las fuentes frente a su fragilidad, contribuye a problematizar metodológicamente la búsqueda, selección, manipulación y presentación de la información, vuelve más transparentes los resultados y permite elegir arquitecturas de almacenamiento y cómputo acordes con las restricciones y posibilidades de cada proyecto. En este ámbito, el historiador digital cobra relevancia no solo como usuario de métodos computacionales, sino como mediador entre historiadores, comunidades de computación y ciencia de datos, y especialistas de la información.

## El historiador programador, hacker, arquitecto y agente

Un escenario recurrente en el espacio de trabajo del historiador es enfrentarse a una colección caótica de imágenes, documentos, notas, manuscritos y tablas. El caracter personal de la computadora de trabajo facilita transformarla en un *labyrinth* digital al modo del *bureau* de Jacques LeGoff.

El código y la programación siguen siendo habilidades deseables para un historiador digital, no necesariamente para asumir el rol de desarrollador, sino para adquirir el conocimiento y el lenguaje necesarios para comunicarse y negociar con las comunidades de científicos de datos y de información. La idea de “zonas transaccionales” (*trading zones*), construidas entre comunidades disciplinares en principio disímiles para colaborar e intercambiar,[^31] fue adoptada por Max Kemman para analizar la colaboración entre historiadores, científicos de datos, cómputo e información. Siguiendo este marco teórico, mientras historiadores colaboran con expertos en computación o científicos de datos para desarrollar herramientas, métodos o procesos para interpretar el pasado, los científicos de datos y de computación colaboran con historiadores para probar técnicas para procesar e interpretar las ambigüedades y vacíos en colecciones de datos.[^32] 

### 

## Referencias

### Orphan books \-\> remove before submit[^33]

[Afanador Llach, María José, “Trayectorias de producción curricular sobre historia digital en América Latina, 2002-2024”, en *Historia y Grafía*, 64 (2025), pp. 55–96. https\://doi.org/10.48102/hyg.vi64.542.](https://www.zotero.org/google-docs/?161Txm) 

[Ayers, Edward L., “The Pasts and Futures of Digital History”, en *University of Virginia*, 1999\. http\://www\.vcdh.virginia.edu/PastsFutures.html. Consultado el 15 de noviembre de 2017\.](https://www.zotero.org/google-docs/?161Txm) 

[Bellini, Emanuele y Anna Maria Tammaro, “Cybersecurity for digital libraries: an interview with Emanuele Bellini”, en *Digital Library Perspectives*, 40: 2 (14 may 2024), pp. 348–355. https\://doi.org/10.1108/DLP-05-2024-147.](https://www.zotero.org/google-docs/?161Txm) 

[Cioffi, Matt, Julie Goldman y Sarah Marchese, *Harvard Biomedical Research Data Lifecycle*, Zenodo, 2023\. https\://doi.org/10.5281/ZENODO.8076168.](https://www.zotero.org/google-docs/?161Txm) 

[Cohen, Daniel J., Michael Frisch, Patrick Gallagher, Steven Mintz, Kirsten Sword, Amy Murrell Taylor, William G. Thomas y William J. Turkel, “Interchange: The Promise of Digital History”, en *The Journal of American History*, 95: 2 (2008), pp. 452–491. https\://doi.org/10.2307/25095630.](https://www.zotero.org/google-docs/?161Txm) 

[Cohen, Daniel J. y Roy Rosenzweig, *Digital History: A Guide to Gathering, Preserving, and Presenting the Past on the Web*, Philadelphia, University of Pennsylvania Press, 2006\.](https://www.zotero.org/google-docs/?161Txm) 

[Crymble, Adam, *Technology and the historian: transformations in the digital age*, Urbana, University of Illinois Press, 2021\.](https://www.zotero.org/google-docs/?161Txm) 

[Eltis, David, Stephen D. Behrendt, David Richardson y Herbert S. Klein, *The Trans-Atlantic Slave Trade: A Database on CD-ROM*, Cambridge ; New York, Cambridge University Press, 1999, (CD-ROM).](https://www.zotero.org/google-docs/?161Txm) 

[Fickers, Andreas y Juliane Tatarinov, *Digital History and Hermeneutics : Between Theory and Practice*, Berlin/München/Boston, Walter de Gruyter GmbH, 2022\.](https://www.zotero.org/google-docs/?161Txm) 

[Fickers, Andreas, Juliane Tatarinov y Tim Van Der Heijden, “Digital history and hermeneutics – between theory and practice: An introduction”, en Fickers y Tatarinov (coords.), 2022, pp. 1–20. https\://doi.org/10.1515/9783110723991-001.](https://www.zotero.org/google-docs/?161Txm) 

[Fridlund, Mats, Mila Oiva y Petri Paju (coords.), *Digital Histories: Emergent Approaches within the New Digital History*, Helsinki, Helsinki University Press, 2020\. https\://doi.org/10.33134/HUP-5.](https://www.zotero.org/google-docs/?161Txm) 

[Fundación Histórica Tavera, *Colección Clásicos Tavera*, Madrid, Fundación Histórica Tavera; Digibis, 1996, (CD-ROM).](https://www.zotero.org/google-docs/?161Txm) 

[Galison, Peter, *Image and logic: a material culture of microphysics*, Chicago, University of Chicago Press, 1997\.](https://www.zotero.org/google-docs/?161Txm) 

[Hitchcock, Tim, “Confronting the Digital: Or How Academic History Writing Lost the Plot”, en *Cultural and Social History*, 10: 1 (mar. 2013), pp. 9–23. https\://doi.org/10.2752/147800413X13515292098070.](https://www.zotero.org/google-docs/?161Txm) 

[Houghton, Frank, Michael Winterburn y Ken Oakley, “The 2023 Rhysida Ransomware Attack on the British Library: Prioritisation, Expertise, and Funding Issues”, en *Information Technology and Libraries*, 44: 1 (17 mar. 2025). https\://doi.org/10.5860/ital.v44i1.17112.](https://www.zotero.org/google-docs/?161Txm) 

[Hui, Yuk, *On the existence of digital objects*, Minneapolis, University of Minnesota Press, 2016\.](https://www.zotero.org/google-docs/?161Txm) 

[Isasi, Jennifer, Riva Quiroga, Nabeel Siddiqui, Joana Vieira Paulino y Alex Wermer-Colan, “A model for multilingual and multicultural digital scholarship methods publishing: The case of programming historian”, en Viola y Spence (coords.), 2023, pp. 17–30.](https://www.zotero.org/google-docs/?161Txm) 

[Jensen, Richard, “The Microcomputer Revolution for Historians”, en *The Journal of Interdisciplinary History*, 14: 1 (1983), pp. 91–111. https\://doi.org/10.2307/203518.](https://www.zotero.org/google-docs/?161Txm) 

[Johnes, Martin, “Archives, Truths and the Historian at Work: A Reply to Douglas Booth’s ‘Refiguring the Archive’”, en *Sport in History*, 27: 1 (1 mar. 2007), pp. 127–135. https\://doi.org/10.1080/17460260701231091.](https://www.zotero.org/google-docs/?161Txm) 

[Kaßel, Jan y Thomas Köntges, “From Me to You: Peer-to-Peer Collaboration with Linked Data”, (13 abr. 2020). https\://doi.org/10.5281/ZENODO.3750243.](https://www.zotero.org/google-docs/?161Txm) 

[Kemman, Max, *Trading Zones of Digital History*, De Gruyter Oldenbourg, 2021\. https\://doi.org/10.1515/9783110682106.](https://www.zotero.org/google-docs/?161Txm) 

[Le Roy Ladurie, Emmanuel, *Le territoire de l’historien*, Paris, Gallimard, 1973\.](https://www.zotero.org/google-docs/?161Txm) 

[Liu, Alan, Urszula Pawlicka-Deger y James Smithies (coords.), *Critical Infrastructure Studies and Digital Humanities*, Minneapolis, University of Minnesota Press, 2026, vol. 13\. https\://doi.org/10.5749/9781452974880.](https://www.zotero.org/google-docs/?161Txm) 

[Malazita, James, “Epistemic Infrastructure, the Instrumental Turn, and the Digital Humanities”, en Nieves, McGrail y Senier (coords.), 2021, pp. 3–23.](https://www.zotero.org/google-docs/?161Txm) 

[Malazita, James, Ezra J. Teboul y Hined Rafeh, “Digital Humanities as Epistemic Cultures: How DH Labs Make Knowledge, Objects, and Subjects”, en *Digital Humanities Quarterly*, 014: 3 (25 sep. 2020).](https://www.zotero.org/google-docs/?161Txm) 

[Meroño-Peñuela, Albert, Ashkan Ashkpour, Marieke van Erp, Kees Mandemakers, Leen Breure, Andrea Scharnhorst, Stefan Schlobach y Frank van Harmelen, “Semantic technologies for historical research: A survey”, en *Semantic Web*, 6: 6 (1 ene. 2015), pp. 539–564. https\://doi.org/10.3233/SW-140158.](https://www.zotero.org/google-docs/?161Txm) 

[Nicholson, Bob, “The Digital Turn: Exploring the methodological possibilities of digital newspaper archives”, en *Media History*, 19: 1 (2013), pp. 59–73. https\://doi.org/10.1080/13688804.2012.752963.](https://www.zotero.org/google-docs/?161Txm) 

[Nieves, Angel David, Anne B. McGrail y Siobhan Senier (coords.), *People, practice, power: digital humanities outside the center*, Minneapolis, University of Minnesota Press, 2021\.](https://www.zotero.org/google-docs/?161Txm) 

[Paju, Petri, Mila Oiva y Mats Fridlund, “Digital and Distant Histories: Emergent Approaches within the New Digital History”, en Fridlund, Oiva y Paju (coords.), 2020, pp. 3–18. https\://doi.org/10.2307/j.ctv1c9hpt8.6.](https://www.zotero.org/google-docs/?161Txm) 

[Parland-von Essen, Jessica, “Building Historical Knowledge Byte by Byte: Infrastructures and Data Management in Modern Scholarship”, en Fridlund, Oiva y Paju (coords.), 2020, pp. 89–102. https\://doi.org/10.2307/j.ctv1c9hpt8.10.](https://www.zotero.org/google-docs/?161Txm) 

[Pawlicka-Deger, Urszula, “The Laboratory Turn: Exploring Discourses, Landscapes, and Models of Humanities Labs”, en *Digital Humanities Quarterly*, 014: 3 (25 sep. 2020).](https://www.zotero.org/google-docs/?161Txm) 

[Pawlicka-Deger, Urszula, Arianna Ciula y Miguel Vieira, “Critical Studies of Tech Stacks: What Can Technologies Tell Us About a Lab Culture?”, en Liu, Pawlicka-Deger y Smithies (coords.), 2026, pp. 78–95. https\://muse.jhu.edu/book/137862. Consultado el 22 de diciembre de 2026\.](https://www.zotero.org/google-docs/?161Txm) 

[Pons, Anaclet, *El desorden digital: guía para historiadores y humanistas*, Madrid, Siglo XXI, 2013\.](https://www.zotero.org/google-docs/?161Txm) 

[Romein, C. Annemieke, Max Kemman, Julie M. Birkholz, James Baker, Michel De Gruijter, Albert Meroño‐Peñuela, Thorsten Ries, Ruben Ros y Stefania Scagliola, “State of the Field: Digital History”, en *History*, 105: 365 (2020), pp. 291–312. https\://doi.org/10.1111/1468-229X.12969.](https://www.zotero.org/google-docs/?161Txm) 

[Rosenzweig, Roy, “Scarcity or Abundance? Preserving the Past in a Digital Era”, en *The American Historical Review*, 108: 3 (jun. 2003), pp. 735–762. https\://doi.org/10.1086/ahr/108.3.735.](https://www.zotero.org/google-docs/?161Txm) 

[Rosenzweig, Roy, Steve Brier, Joshua Brown, y American Social History Productions, *Who Built America? From the Centennial Celebration of 1876 to the Great War of 1914*, New York, N.Y., Learning Technologies Interactive/Voyager, 1995, (CD-ROM).](https://www.zotero.org/google-docs/?161Txm) 

[Schöch, Christof, “Big? Smart? Clean? Messy? Data in the Humanities”, en *Journal of Digital Humanities*, 2: 3 (2013). http\://journalofdigitalhumanities.org/2-3/big-smart-clean-messy-data-in-the-humanities/. Consultado el 15 de marzo de 2021\.](https://www.zotero.org/google-docs/?161Txm) 

[Slatta, Richard W., “Historians and Microcomputing”, en *Social Science Computer Review*, 7: 4 (dic. 1989), pp. 446–458. https\://doi.org/10.1177/089443938900700405.](https://www.zotero.org/google-docs/?161Txm) 

[Stone, Lawrence, “The Revival of Narrative: Reflections on a New Old History”, en *Past & Present*, 85 (1979), pp. 3–24.](https://www.zotero.org/google-docs/?161Txm) 

[Vázquez de Parga, Margarita, “Digitalizar ¿Para qué? Principios y criterios a tener en cuenta en los proyectos de digitalización del patrimonio documental”, en *Revista del Archivo General de la Nación*, 29: 1 (15 jun. 2014), pp. 445–468. https\://doi.org/10.37840/ragn.v29i1.68.](https://www.zotero.org/google-docs/?161Txm) 

[Viola, Lorella y Paul Spence (coords.), *Multilingual digital humanities*, Abingdon, Oxon ; New York, NY, Routledge, 2023\.](https://www.zotero.org/google-docs/?161Txm) 

[^1]:  [Hitchcock, “Confronting the Digital”, pp. 9–23; Pons, *El desorden digital*; Crymble, *Technology and the historian*.](https://www.zotero.org/google-docs/?cM3KIF)

[^2]:  [Stone, “The Revival of Narrative”, p. 6\.](https://www.zotero.org/google-docs/?bMmnjE)

[^3]:  [Slatta, “Historians and Microcomputing”, pp. 446–458; Jensen, “The Microcomputer Revolution”, pp. 91–111.](https://www.zotero.org/google-docs/?IMQoz6)

[^4]:  [Rosenzweig, Brier, Brown, y American Social History Productions, *Who Built America?*](https://www.zotero.org/google-docs/?Ad5Qi8)

[^5]:  [Eltis, Behrendt, Richardson y Klein, *The Trans-Atlantic Slave Trade*.](https://www.zotero.org/google-docs/?URSTpq)

[^6]:  [Fundación Histórica Tavera, *Colección Clásicos Tavera*.](https://www.zotero.org/google-docs/?Vhy31L)

[^7]:  [Cohen y Rosenzweig, *Digital history*.](https://www.zotero.org/google-docs/?75DWQS)

[^8]:  [Le Roy Ladurie, *Le territoire de l’historien*, pp. 11–14.](https://www.zotero.org/google-docs/?j9POIy)

[^9]:  [Paju, Oiva y Fridlund, “Digital and Distant Histories”, pp. 3–4.](https://www.zotero.org/google-docs/?euSFOM)

[^10]:  [Romein, Kemman, Birkholz, Baker, Gruijter, Meroño‐Peñuela, Ries, Ros y Scagliola, “State of the Field”, p. 310\.](https://www.zotero.org/google-docs/?jgWrV2)

[^11]:  [Fickers, Tatarinov y Heijden, “Digital history and hermeneutics”, p. 7; Ver también Nicholson, “The Digital Turn”, p. 63\.](https://www.zotero.org/google-docs/?f77VcM)

[^12]:  [Fickers, Tatarinov y Heijden, “Digital history and hermeneutics”, p. 7; Johnes, “Archives, Truths and the Historian at Work”, p. 132\.](https://www.zotero.org/google-docs/?kQ7bFM)

[^13]:  [Cohen, Frisch, Gallagher, Mintz, Sword, Taylor, Thomas y Turkel, “Interchange”, pp. 455–456.](https://www.zotero.org/google-docs/?Et8gHw)

[^14]:  [Isasi, Quiroga, Siddiqui, Paulino y Wermer-Colan, “A model for multilingual”, pp. 17–30.](https://www.zotero.org/google-docs/?uIKC3B)

[^15]:  [Afanador Llach, “Trayectorias de producción curricular”, pp. 55–96.](https://www.zotero.org/google-docs/?VbCmeA)

[^16]:  [Paju, Oiva y Fridlund, “Digital and Distant Histories”, p. 14\.](https://www.zotero.org/google-docs/?7WnSB4)

[^17]:  [Ayers, “The Pasts and Futures of Digital History”.](https://www.zotero.org/google-docs/?G5FqTI)

[^18]:  [Malazita, “Epistemic Infrastructure”, pp. 3–23; Malazita, Teboul y Rafeh, “Digital Humanities as Epistemic Cultures”.](https://www.zotero.org/google-docs/?p7vOhv)

[^19]:  [Kemman, *Trading Zones of Digital History*, p. 154; Pawlicka-Deger, “The Laboratory Turn”.](https://www.zotero.org/google-docs/?woYu1v)

[^20]:  [Kemman, *Trading Zones of Digital History*, pp. 114–132.](https://www.zotero.org/google-docs/?XJIiYm)

[^21]:  [Pawlicka-Deger, Ciula y Vieira, “Critical Studies of Tech Stacks”, pp. 82–88; Kaßel y Köntges, “From Me to You”.](https://www.zotero.org/google-docs/?cqezgD)

[^22]:  [Meroño-Peñuela, Ashkpour, van Erp, Mandemakers, Breure, Scharnhorst, Schlobach y van Harmelen, “Semantic technologies”, pp. 542–543; Parland-von Essen, “Building Historical Knowledge”, pp. 92–96.](https://www.zotero.org/google-docs/?dioE9u)

[^23]:  [Hui, *On the existence of digital objects*.](https://www.zotero.org/google-docs/?A6JkAO)

[^24]:  [Creado por el autor a partir de Cioffi, Goldman y Marchese, *Harvard Biomedical Research Data Lifecycle*.](https://www.zotero.org/google-docs/?TG7c10)

[^25]:  Traducción propia. [Schöch, “Big? Smart? Clean? Messy?”](https://www.zotero.org/google-docs/?UhC6Z7)

[^26]:  [Rosenzweig, “Scarcity or Abundance?”, pp. 735–739.](https://www.zotero.org/google-docs/?AN2Ffk)

[^27]:  [Houghton, Winterburn y Oakley, “The 2023 Rhysida Ransomware”; Bellini y Tammaro, “Cybersecurity for digital libraries”, pp. 348–355.](https://www.zotero.org/google-docs/?brQeKE)

[^28]:  [Vázquez de Parga, “Digitalizar ¿Para qué?”, pp. 460–468.](https://www.zotero.org/google-docs/?ntvyzf)

[^29]:  [“Molestia de historiadores por cambios en el Archivo General de la Nación”, *El Colombiano* (18 dic. 2024).](https://www.zotero.org/google-docs/?lm0Sr9)

[^30]:  [Lucas Reynoso, “La cólera de un reputado historiador expone la crisis del Archivo General de Colombia”, *El País* (15 dic. 2024).](https://www.zotero.org/google-docs/?bbBweT)

[^31]:  [Galison, *Image and logic*, pp. 803–844.](https://www.zotero.org/google-docs/?E7Qck2)

[^32]:  [Kemman, *Trading Zones of Digital History*.](https://www.zotero.org/google-docs/?BFKlMK)

[^33]:  [Fickers y Tatarinov, *Digital History and Hermeneutics*; Viola y Spence (coords.), *Multilingual digital humanities*; Fridlund, Oiva y Paju (coords.), *Digital Histories*; Nieves, McGrail y Senier (coords.), *People, practice, power*; Liu, Pawlicka-Deger y Smithies (coords.), *Critical Infrastructure Studies and Digital Humanities*.](https://www.zotero.org/google-docs/?qK737m)