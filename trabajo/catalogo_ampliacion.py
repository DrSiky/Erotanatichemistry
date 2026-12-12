"""Catálogo de la ampliación ordenada: cada tema o concepto del atlas nosológico recibe las láminas
del Atlas clínico-geométrico del espectro afectivo que lo tratan (por número de página de la v5.13 y v5.14, idéntica).

E(id, páginas, rel=[...])           -> nodo que ya existe: recibe las láminas como apartados.
N(id, páginas, n, ab, k, vw, sp, ring, trad, desc, rel=[...], grp=, tags=)  -> concepto nuevo.
Los nodos son temas y conceptos: no hay nodos de capítulo ni de monografía.
"""
CAT = []
def E(i, pages, rel=(), grp=None):
    CAT.append({'id': i, 'new': False, 'pages': list(pages), 'rel': list(rel), 'grp': grp})
def N(i, pages, n, ab, k, vw, sp, ring, trad, desc, rel=(), grp=None, tags=()):
    CAT.append({'id': i, 'new': True, 'pages': list(pages), 'n': n, 'ab': ab, 'k': k, 'vw': vw, 'sp': sp, 'ring': ring,
                'trad': trad, 'desc': desc, 'rel': list(rel), 'grp': grp, 'tags': list(tags)})
R = lambda a, b: range(a, b + 1)

# ------------------------------------------------------------------ 1. gramática, historia y fenomenología
N('tb_criterios_hist', [6, 7, 8, 9, 10, 11, 13, 14, 17],
  'Criterios del trastorno bipolar: del DSM-I al DSM-5-TR y la CIE-11', 'Criterios bipolares: historia',
  'con', 'nos', 'bip', 1, 'dsm',
  'Evolución de la definición operativa del trastorno bipolar en las clasificaciones oficiales: la «reacción maníaco-depresiva» del DSM-I (1952), la separación bipolar-unipolar del DSM-III (1980), la incorporación del bipolar II en el DSM-IV (1994), la exigencia de aumento de energía o actividad en el criterio A del DSM-5 (2013) y la convergencia y las diferencias con la CIE-10 y la CIE-11. Incluye las precisiones temporales (cuatro días para la hipomanía, siete para la manía) y el estatuto de la hipomanía inducida por antidepresivos.',
  rel=['tb1', 'tb2', 'cicl', 'ep_mania', 'ep_hipom', 'aredoc_parker', 'bp3', 'dsm2'], grp='criterios')
E('aredoc_parker', [12], rel=['tb_criterios_hist'])
E('emel', [15, 16])
N('cat_dim_animo', [18],
  'Categorías y dimensiones en los trastornos del ánimo', 'Categorías y dimensiones del ánimo',
  'mod', 'eti', 'mod', 2, 'dimensional',
  'Debate sobre si los trastornos del ánimo se describen mejor como categorías discretas o como dimensiones continuas: validez (si hay puntos de rareza natural entre trastornos), utilidad clínica de las categorías y pruebas de continuidad sintomática entre las formas unipolares, bipolares y subumbrales.',
  rel=['p_factor', 'rdoc', 'hitop_anx', 'continuo_uni_bip', 'espectro_bipolar'])
E('ep_mania', [26, 27, 34])
E('estadios_mania', [28])
N('mania_estructura', [29, 30, 31, 32, 33, 114],
  'Estructura sintomática de la manía: análisis factoriales y subtipos', 'Estructura de la manía',
  'con', 'nos', 'bip', 3, 'dimensional',
  'Los análisis factoriales y de clases latentes de la manía coinciden en un núcleo de activación psicomotora y separan, con matices según la muestra y la escala, factores de euforia-grandiosidad, irritabilidad-hostilidad, psicosis y síntomas depresivos o disfóricos. La «manía disfórica» de las clasificaciones encubre dos componentes distintos: lo depresivo y lo irritable-hostil.',
  rel=['ep_mania', 'mxto', 'ymrs', 'mania_psicotica', 'mania_delirante'], grp='mania')
E('munip', [35, 36, 37])
N('mania_delirante', [38, 39, 40],
  'Manía delirante y catatonía en la fase maníaca', 'Manía delirante y catatonía',
  'sin', 'nos', 'bip', 2, 'classic',
  'Forma de manía de inicio brusco con obnubilación de la conciencia, desorientación, agitación extrema y, a menudo, signos catatónicos (Bell, 1849). Se superpone con la catatonía maníaca y obliga al diagnóstico diferencial con causas orgánicas, como la encefalitis anti-NMDAR. Las series y revisiones señalan la eficacia de las benzodiacepinas y de la terapia electroconvulsiva, y la mala tolerancia a los antipsicóticos.',
  rel=['ep_mania', 'nmda', 'tec_dep', 'mania_estructura'], grp='mania', tags=['emerg', 'organic'])
N('mania_psicotica', [41, 42, 43],
  'Manía con síntomas psicóticos y su frontera con la esquizofrenia', 'Manía psicótica',
  'sin', 'nos', 'brg', 2, 'clinical',
  'La manía con delirios o alucinaciones es más grave en el episodio, pero en las cohortes no se asocia de forma consistente a peor pronóstico a largo plazo. Las comparaciones con la esquizofrenia por dimensiones, por rasgos del habla y por observación en planta muestran solapamiento en la psicosis y diferencias en la desorganización, la afectividad y el curso.',
  rel=['ep_mania', 'esq', 'teasqb', 'mania_estructura', 'continuo_ampliado'], grp='psicosis')
N('prodromo_bip', [44, 413, 429, 430, 431, 432, 433, 434],
  'Pródromo del trastorno bipolar: lo que precede a la primera manía', 'Pródromo bipolar',
  'con', 'nos', 'inf', 3, 'clinical',
  'Síntomas y signos que preceden al primer episodio maníaco o hipomaníaco: labilidad afectiva, síntomas depresivos, ansiedad, alteraciones del sueño e hipomanía subumbral, a menudo durante meses o años. Los estudios retrospectivos de primer ingreso, las entrevistas prospectivas del pródromo (como la BPSS-P) y las cohortes de descendencia de alto riesgo describen un pródromo largo e inespecífico, con un valor predictivo individual aún limitado.',
  rel=['alto_riesgo_bip', 'estadif_tb', 'tb_ped', 'dep_juvenil_bip'], grp='riesgo', tags=['chr', 'child'])
N('dep_bipolar', [45, 46, 47, 48],
  'Depresión bipolar: fenomenología del episodio', 'Depresión bipolar',
  'sin', 'nos', 'bip', 1, 'clinical',
  'El episodio depresivo del trastorno bipolar cumple los mismos criterios que la depresión mayor, pero se asocia con más frecuencia a hipersomnia, enlentecimiento psicomotor, síntomas atípicos, rasgos psicóticos y síntomas mixtos. Los análisis de clases latentes separan subtipos (como una depresión hiporreactiva y otra hiperreactiva), y los síntomas tienden a repetirse de un episodio al siguiente.',
  rel=['ep_depmay', 'dep_bip_vs_unip', 'ind_bipdep', 'dep_mixta_bz', 'dep_atip_bip', 'dep_bip_tx'], grp='depresion')
E('minkowski', [49])
N('tb_tlp', [50, 220, 221, 222, 225, 483, 484, 486],
  'Trastorno bipolar y trastorno límite de la personalidad', 'TB y trastorno límite',
  'con', 'nos', 'tp', 2, 'clinical',
  'Frontera diagnóstica y comorbilidad entre el trastorno bipolar, sobre todo el tipo II, y el trastorno límite de la personalidad. Comparten inestabilidad afectiva e impulsividad, pero difieren en la reactividad interpersonal de los cambios de ánimo, la duración de los estados, la autoimagen y el curso. La comorbilidad empeora el pronóstico, y la impulsividad rasgo se asocia al consumo de sustancias y a la agresión.',
  rel=['tlp', 'tb2', 'cicl', 'comorb_tb', 'dep_atip_bip'], grp='frontera')
E('tiempo_mania', [53, 54, 55])
N('fen_mania', [56, 57, 58, 60],
  'Fenomenología de la manía y de los estados mixtos: cuerpo, otros y mundo', 'Fenomenología de la manía',
  'mod', 'eti', 'fen', 3, 'phenom',
  'Descripciones fenomenológicas de la manía y de los estados mixtos centradas en la corporalidad, el temple de ánimo y la relación con los demás: la «volatilización» del mundo en Binswanger, la desincronización intersubjetiva y la desregulación de la identidad en autores contemporáneos (Fuchs, Sass, Stanghellini), y la lectura de los estados mixtos como transiciones entre estructuras de la experiencia. Se apoya en la descripción clínica y en estudios cualitativos, con escasa contrastación empírica.',
  rel=['tiempo_mania', 'binswang', 'minkowski', 'tellenbach', 'mxto', 'ep_mania'], grp='fen')
E('tellenbach', [59])

# ------------------------------------------------------------------ 2. espectro bipolar
N('espectro_bipolar', [67, 68, 70, 74, 75, 76, 78, 79, 80, 93],
  'Espectro bipolar: concepto, propuestas y objeciones', 'Espectro bipolar',
  'con', 'nos', 'bip', 3, 'akiskal',
  'Propuesta de que entre el trastorno bipolar I y la depresión unipolar existe un continuo de formas (bipolar II, ciclotimia, hipomanía breve o inducida, temperamentos hipertímico y ciclotímico, depresión con historia familiar bipolar). Las propuestas de Klerman (1981), Akiskal, Angst (Zúrich) y Ghaemi difieren en los umbrales y en los criterios; las objeciones se refieren a la inflación de las cifras de prevalencia, a la heterogeneidad de las definiciones y a su escaso valor predictivo.',
  rel=['bipsft', 'ghaemi_bsd', 'tb2', 'cicl', 'bp3b', 'tempcicl', 'bip_subumbral', 'continuo_uni_bip'], grp='espectro', tags=['akiskal'])
E('locura_md', [69])
N('bip_subumbral', [71, 73, 77, 115, 278],
  'Bipolaridad subumbral: hipomanía breve y síntomas maníacos subsindrómicos', 'Bipolaridad subumbral',
  'sin', 'nos', 'bip', 2, 'zurich',
  'Hipomanías de menos de cuatro días o con menos síntomas de los exigidos y síntomas maníacos aislados en la población. Los estudios de Zúrich, Pisa y Seattle y la cohorte NEMESIS-2 muestran que son frecuentes, que se asocian a historia familiar, deterioro y uso de servicios, y que una parte evoluciona hacia un trastorno bipolar. La duración de dos o tres días no distingue validadores de la de cuatro o más.',
  rel=['bp3b', 'espectro_bipolar', 'emsu', 'floa', 'tb2'], grp='espectro', tags=['chr'])
E('bp3b', [72])
E('epi_bip', [81])
E('ghaemi_bsd', [83])
E('bipsft', [84, 615])
E('tempcicl', [52, 85, 87, 102, 103])
E('bp2h', [86])
E('cicl', [88, 89, 420])
E('tb2', [90, 91, 92, 94, 95, 209])
N('continuo_uni_bip', [96, 97, 98, 99, 100, 101, 116],
  'Continuo o discontinuidad entre depresión unipolar y trastorno bipolar', 'Continuo unipolar-bipolar',
  'con', 'nos', 'dep', 3, 'dimensional',
  'Debate entre la separación de Leonhard, Angst y Perris (1957–1966) de las formas unipolares y bipolares y la hipótesis de un continuo. A favor del continuo se citan la depresión mixta, las conversiones de unipolar a bipolar y la contrapolaridad en la depresión mayor; a favor de la discontinuidad, las diferencias en la edad de inicio, la historia familiar y la genética.',
  rel=['perris', 'conv_bip', 'dep_mixta_bz', 'espectro_bipolar', 'dep_bip_vs_unip', 'cat_dim_animo'], grp='continuo')
N('rasgos_uni_bip', [104, 105, 106, 107],
  'Personalidad, impulsividad y estilos cognitivos: depresión unipolar frente a trastorno bipolar', 'Personalidad: unipolar y bipolar',
  'fac', 'eti', 'psi', 2, 'clinical',
  'Comparaciones en eutimia de rasgos de personalidad (cinco factores), impulsividad rasgo, estilos cognitivos y autoimagen implícita entre personas con depresión unipolar, con trastorno bipolar y sus familiares. Las diferencias son de grado y dependen del estado residual; la impulsividad rasgo aparece también en familiares no afectados.',
  rel=['tempcicl', 'continuo_uni_bip', 'tb_tlp'])
E('insight', [108, 397])
E('dep_atip_bip', [109, 110, 111, 112, 113])
N('creatividad_bip', [117, 118, 119, 120, 671],
  'Creatividad y trastorno bipolar', 'Creatividad y TB',
  'fac', 'eti', 'psi', 3, 'clinical',
  'Asociación entre trastornos del ánimo y creatividad, documentada en escritores y artistas, en sus familiares y en registros poblacionales: el exceso de trastorno bipolar se observa más en los familiares sanos y en formas leves que en los pacientes graves, lo que sugiere una relación en U invertida. El metaanálisis de 2023 sobre pensamiento divergente no muestra una ventaja consistente en los pacientes. El litio no reduce la productividad creativa en la mayoría de los estudios.',
  rel=['tempcicl', 'lm_bip', 'hered_bip'])

# ------------------------------------------------------------------ 3. modelos
E('p_factor', [126, 127])
E('rdoc', [128])
N('modelo_ace', [129, 148, 151],
  'Modelo ACE: actividad, cognición y emoción en los estados afectivos', 'Modelo ACE',
  'mod', 'eti', 'mod', 3, 'kraepelin',
  'Descomposición de los estados afectivos en tres dominios (actividad, cognición y emoción), heredera de las formas mixtas de Kraepelin y Weygandt. Los estados mixtos se entienden como dominios fuera de sincronía, y la cronología de los cambios en cada dominio sirve para describir las transiciones entre fases.',
  rel=['mixtos_krp', 'mxto', 'emsu', 'kraep_grund'], grp='mixtos', tags=['kouk'])
N('eje_md_modelos', [131, 132, 522],
  'Modelos del eje maníaco-depresivo: unitario, bipolar o biaxial', 'Modelos del eje maníaco-depresivo',
  'mod', 'eti', 'mod', 3, 'dimensional',
  'Modelos que sitúan la manía y la depresión como polos opuestos de una sola dimensión, como dos dimensiones independientes o como un sistema con dos ejes (rango y tonicidad del ánimo, en el modelo biaxial de Askland y Parsons, 2006). Cada modelo predice de forma distinta los estados mixtos y la herencia.',
  rel=['continuo_uni_bip', 'modelo_ace', 'primacia_mania', 'mxto'])
N('neurodes_tb', [133],
  'Subfenotipo del neurodesarrollo en el trastorno bipolar', 'Neurodesarrollo en el TB',
  'fac', 'eti', 'ndv', 3, 'neurobio',
  'Propuesta de un subgrupo de pacientes con trastorno bipolar con marcadores del neurodesarrollo (signos neurológicos menores, antecedentes de trastornos del neurodesarrollo, inicio precoz) y peor evolución, descrito en la cohorte FACE-BD (2025). Se opone o se complementa con el modelo de neuroprogresión.',
  rel=['neuroprog_bip', 'edad_inicio_bip'])
E('kindling', [134])
N('primacia_mania', [135, 136, 341],
  'Primacía de la manía: la hipótesis de Koukopoulos', 'Primacía de la manía',
  'mod', 'eti', 'mod', 3, 'koukopoulos',
  'Hipótesis de que la excitación maníaca es el fenómeno primario del ciclo y la depresión su consecuencia, con implicaciones terapéuticas: tratar la manía para prevenir la depresión y evitar los antidepresivos. Carece de prueba directa; se ha formulado también como «hipertensión del ánimo» y como extensión de la depresión por plasticidad y carga alostática.',
  rel=['secuencia_ciclo', 'dmko', 'kindling', 'eje_md_modelos'], tags=['kouk'])
E('zeitgebers', [137])
N('recompensa_bas', [138, 139, 457],
  'Hipersensibilidad a la recompensa (BAS) y modelos computacionales de la manía', 'Recompensa y BAS',
  'mod', 'eti', 'cmp', 3, 'behavioral',
  'Modelo de rasgo según el cual la vulnerabilidad bipolar consiste en una hipersensibilidad del sistema de activación conductual (BAS) ante metas y recompensas: los acontecimientos de logro desencadenarían la hipomanía y los de pérdida, la depresión. Tiene apoyo preliminar en estudios prospectivos. Los modelos computacionales del ruido neural y de las redes de atractores proponen mecanismos para la inestabilidad del ánimo.',
  rel=['recompensa', 'zeitgebers', 'hvulest'])
N('neuroprog_bip', [140, 579, 580, 581, 582, 583, 584, 585, 586, 587, 588, 589, 590, 591, 592, 593, 594, 595],
  'Neuroprogresión en el trastorno bipolar: hipótesis, pruebas y debate', 'Neuroprogresión',
  'mod', 'eti', 'ndv', 3, 'neurobio',
  'Hipótesis de que la repetición de episodios produce cambios biológicos acumulativos (inflamación, estrés oxidativo, disfunción mitocondrial, pérdida de neurotrofinas) que se traducen en ciclos más rápidos, peor respuesta y deterioro cognitivo. Los estudios longitudinales de cognición y de neuroimagen no han mostrado un deterioro medible desde el inicio en la mayoría de los pacientes, y el debate de 2023–2024 enfrenta a quienes la consideran refutada con quienes la defienden como modelo útil para la estadificación.',
  rel=['kindling', 'estadif_tb', 'biomark_bip', 'cog_tb', 'neurodes_tb'], grp='estadios')
N('dopamina_bip', [141],
  'Hipótesis dopaminérgica del trastorno bipolar', 'Dopamina y TB',
  'mec', 'eti', 'nq', 3, 'neurobio',
  'Propuesta de que la manía se asocia a un aumento de la transmisión dopaminérgica y la depresión bipolar a su descenso, apoyada en la inducción de manía por anfetamina y levodopa, en la eficacia antimaníaca de los antagonistas D2 y en estudios de neuroimagen con resultados parciales.',
  rel=['dopa_hyp', 'mecanismos_antibip', 'viraje_mania'])

# ------------------------------------------------------------------ 4. mixticidad
E('mxto', [147, 149, 152, 153, 154, 158, 160, 161, 177])
E('mixtos_krp', [150])
E('dep_mixta_bz', [155, 156, 159, 162, 164, 165, 166, 167, 168, 169, 170])
E('dmko', [163])
E('emsu', [157])
E('tx_mania_mixta', [171, 172, 173, 174, 175, 176])

# ------------------------------------------------------------------ 5. evaluación y diferencial
E('caract_mcintyre', [182])
N('cribado_bip', [82, 183, 186, 187, 188],
  'Cribado de la bipolaridad: instrumentos y exactitud', 'Cribado de bipolaridad',
  'ins', 'ter', 'ins', 2, 'clinical',
  'Comparación de los cuestionarios de cribado (MDQ, HCL-32, BSDS) y de las entrevistas estructuradas en la detección del trastorno bipolar. Su sensibilidad y especificidad dependen del ámbito (población general, atención primaria o consulta especializada) y del subtipo, y ninguno sustituye a la entrevista clínica con informantes.',
  rel=['mdq', 'hcl32', 'bsds', 'ind_bipdep', 'infradx_bip'], grp='cribado')
N('escalas_tb', [184, 185, 190],
  'Escalas de evaluación en el trastorno bipolar', 'Escalas en el TB',
  'ins', 'ter', 'ins', 1, 'clinical',
  'Escalas de gravedad de la manía y de la depresión, de temperamento y de dominios psicométricos usadas en el trastorno bipolar, desde las de observación en planta (MSRS, 1971) hasta las entrevistas actuales (CARS-M, YMRS, MADRS), con su ámbito de uso y sus limitaciones.',
  rel=['ymrs', 'cribado_bip', 'caract_mcintyre'], grp='cribado')
E('ymrs', [191])
E('hcl32', [189])
E('ind_bipdep', [192, 198, 199, 200, 201, 202, 203, 204, 206, 212])
N('dep_bip_vs_unip', [193, 194, 195, 196, 197, 205, 207, 208, 211],
  'Depresión bipolar frente a depresión unipolar: diferencias clínicas', 'Depresión bipolar o unipolar',
  'con', 'nos', 'dep', 2, 'clinical',
  'Rasgos que, sin ser patognomónicos, son más frecuentes en la depresión bipolar que en la unipolar: inicio temprano, historia familiar de trastorno bipolar, episodios breves y recurrentes, inicio o final bruscos, síntomas atípicos, psicosis, rasgos mixtos y viraje con antidepresivos. Las clases latentes y las grandes muestras clínicas confirman un gradiente más que una frontera.',
  rel=['ind_bipdep', 'dep_bipolar', 'conv_bip', 'continuo_uni_bip', 'cribado_bip'], grp='depresion')
E('isbd_diag_2008', [210])
N('infradx_bip', [213, 214, 215, 447, 448],
  'Infradiagnóstico y retraso diagnóstico del trastorno bipolar', 'Infradiagnóstico del TB',
  'con', 'nos', 'bip', 2, 'clinical',
  'El trastorno bipolar se diagnostica con años de retraso desde el primer episodio, sobre todo cuando el curso empieza con depresión. Las encuestas de 1994–2000 y las revisiones posteriores cifran la latencia en varios años; el metaanálisis de 2025 estima la duración del trastorno sin diagnosticar ni tratar, y la estabilidad del diagnóstico a lo largo del tiempo es moderada.',
  rel=['ind_bipdep', 'cribado_bip', 'conv_bip', 'tb_dx_retos'], grp='diagnostico')
E('mania_sec', [216, 218])
E('kls', [217])
E('tb_dx_retos', [219])
N('toc_bip', [223, 554],
  'Trastorno obsesivo-compulsivo y trastorno bipolar', 'TOC y TB',
  'con', 'nos', 'toc', 3, 'clinical',
  'Comorbilidad entre el trastorno bipolar y el obsesivo-compulsivo: los síntomas obsesivos aparecen con frecuencia ligados a las fases depresivas o mixtas y remiten con ellas. Se discute si se trata de comorbilidad verdadera o de síntomas del ánimo, y la genómica a gran escala no confirma la red de genes candidatos propuesta.',
  rel=['toc_dsm', 'comorb_tb'])
E('tb_ped', [224, 417, 418, 419, 421, 422, 423, 424, 456, 493, 495, 496, 497, 498, 505])
E('ppp', [226])
E('pcicloid', [227])
E('teasqb', [228, 229])
E('dpsic', [230])

# ------------------------------------------------------------------ 6. curso, polaridad y residuo
E('conv_bip', [248, 254, 255, 256, 257, 258])
N('secuencia_ciclo', [249, 250, 251, 252],
  'Secuencia de las fases: ciclos MDI y DMI', 'Secuencia MDI/DMI',
  'con', 'nos', 'bip', 3, 'koukopoulos',
  'Orden en que se suceden las fases dentro del ciclo: manía, depresión e intervalo libre (MDI) o depresión, manía e intervalo (DMI), además del ciclo continuo y de las formas irregulares. Koukopoulos (1980) describió cinco cursos y su respuesta al tratamiento; los estudios posteriores atribuyen al patrón MDI mejor respuesta al litio.',
  rel=['primacia_mania', 'lm_bip', 'curso_tb', 'dmko'], tags=['kouk'], grp='curso')
N('curso_tb', [253, 259, 260, 261, 262, 263, 264, 265, 266, 267, 273, 274, 275, 276, 399],
  'Curso longitudinal del trastorno bipolar', 'Curso del TB',
  'con', 'nos', 'bip', 2, 'clinical',
  'Historia natural del trastorno bipolar en las cohortes prospectivas (Zúrich, NIMH-CDS, Stanley, Prechter): los pacientes pasan con síntomas cerca de la mitad de las semanas de seguimiento, sobre todo depresivos, y el bipolar II acumula más tiempo en depresión que el I. Las remisiones completas y sostenidas son minoritarias, y los estudios con redes de síntomas y subclases fenotípicas describen trayectorias distintas.',
  rel=['tb1', 'tb2', 'poldom', 'recurrencia_bip', 'funcionamiento_tb', 'life_chart', 'floa'], grp='curso')
N('life_chart', [268, 269, 270, 271, 272],
  'Gráfico vital (life chart) del trastorno bipolar', 'Life chart',
  'ins', 'ter', 'ins', 2, 'clinical',
  'Registro gráfico, retrospectivo o prospectivo, de los episodios, los síntomas subsindrómicos, los tratamientos y los acontecimientos vitales a lo largo del tiempo. La red Stanley lo usó como medida principal de curso; los estudios metodológicos comparan las reglas para contar episodios y su concordancia con las entrevistas retrospectivas y las escalas.',
  rel=['curso_tb', 'escalas_tb'], grp='cribado')
N('edad_inicio_bip', [277, 279, 280, 281, 282, 283, 284],
  'Edad de inicio del trastorno bipolar', 'Edad de inicio',
  'con', 'nos', 'bip', 2, 'clinical',
  'La edad de inicio sigue una distribución trimodal (inicio temprano, intermedio y tardío). El inicio temprano se asocia a más carga familiar, comorbilidad, ciclación rápida, intentos de suicidio y peor evolución; el inicio tardío, a causas médicas y a un subgrupo sin carga familiar. La media publicada ha bajado con el tiempo.',
  rel=['tb_ped', 'bpvi', 'tb_mayor', 'curso_tb'], grp='curso')
E('poldom', [285, 286, 287, 288, 289, 290, 291, 292, 293, 294, 295, 296, 297, 298])
E('crapid', [299, 309, 310, 311, 312, 313, 314, 315, 316, 317, 318, 319, 320])
N('estacionalidad_bip', [300, 301, 302, 303, 304, 305, 306, 307, 308],
  'Estacionalidad del trastorno bipolar', 'Estacionalidad del TB',
  'fac', 'eti', 'cro', 2, 'neurobio',
  'Variación estacional de los episodios y de los ingresos: picos de manía en primavera y verano y de depresión en otoño e invierno, con diferencias por latitud y hemisferio. El especificador de patrón estacional del DSM exige una relación temporal regular durante dos años; los registros a largo plazo relacionan los ingresos con el fotoperiodo, y se ha propuesto que la velocidad de cambio de la luz solar actúe como señal.',
  rel=['zeitgebers', 'cronotipo', 'fototer', 'crapid'])
N('recurrencia_bip', [321, 322, 323, 324, 325, 326, 327, 328, 329, 330, 332],
  'Recurrencia, recaída y pródromos en el trastorno bipolar', 'Recurrencia y recaída',
  'con', 'nos', 'bip', 2, 'clinical',
  'Riesgo de nuevos episodios tras el primero y tras cada episodio índice: la recurrencia es la norma, y la polaridad del episodio índice predice la de la recaída. Los episodios maníacos y mixtos tienden a repetirse fieles a su tipo. Los pródromos de recaída (sobre todo la reducción del sueño antes de la manía) son reconocibles por el paciente y la familia y permiten la intervención precoz.',
  rel=['curso_tb', 'poldom', 'mantenimiento_tb', 'zeitgebers'], grp='curso')
N('viraje_mania', [333, 334, 335, 336, 337, 338, 339, 340],
  'Viraje de la depresión a la manía: proceso y mecanismos', 'Viraje a la manía',
  'mec', 'eti', 'nq', 3, 'neurobio',
  'Transición de la depresión a la manía, descrita en observaciones longitudinales desde Bunney (1972): reducción del sueño, aumento de catecolaminas y precipitación por fármacos. Los mecanismos propuestos incluyen las catecolaminas, el eje hipotalámico-hipofisario-suprarrenal, la privación de sueño y el BDNF, y la neuroimagen implica a la amígdala, la corteza orbitofrontal y la ínsula. Las tasas y los predictores del viraje con antidepresivos varían según la clase.',
  rel=['riad', 'bp3', 'dopamina_bip', 'ad_tb_cautela'])
E('floa', [344, 345])
N('funcionamiento_tb', [342, 343, 346, 389, 390, 391, 392, 393, 394, 395, 396, 398, 400, 401],
  'Funcionamiento psicosocial, carga y calidad de vida en el trastorno bipolar', 'Funcionamiento en el TB',
  'con', 'nos', 'bip', 2, 'clinical',
  'Gran parte de los pacientes no recupera el nivel de funcionamiento previo aun en remisión sintomática. La discapacidad laboral y social se asocia a los síntomas depresivos subumbrales, a los déficits cognitivos, al número de episodios y a la comorbilidad; los factores protectores y las intervenciones específicas (remediación funcional) son objeto de estudio.',
  rel=['floa', 'cog_tb', 'curso_tb', 'tx_cognicion'], grp='residuo')
N('cog_tb', [347, 348, 349, 351, 352, 353, 354, 355, 356, 357, 358, 359, 360, 363, 364, 365, 366, 367, 370, 381],
  'Cognición en el trastorno bipolar', 'Cognición en el TB',
  'fac', 'eti', 'cmp', 1, 'neurobio',
  'Los pacientes con trastorno bipolar muestran, también en eutimia, déficits de atención, memoria verbal, función ejecutiva y velocidad de procesamiento, de menor magnitud que en la esquizofrenia y mayores en la fase aguda. La heterogeneidad es grande: una parte de los pacientes tiene un perfil cognitivo normal. La psicosis previa, la edad, la carga de episodios, la resistencia a la insulina y la reserva cognitiva modulan el déficit; las quejas subjetivas se relacionan más con el ánimo que con el rendimiento objetivo.',
  rel=['cogn', 'cog_social_tb', 'funcionamiento_tb', 'farmacos_cognicion', 'tx_cognicion', 'neuroprog_bip'], grp='cognicion')
E('continuo_ampliado', [361, 362, 375])
E('bpvi', [368, 369])
N('cog_social_tb', [371, 372, 373, 374, 376, 377],
  'Cognición social y procesamiento emocional en el trastorno bipolar', 'Cognición social en el TB',
  'fac', 'eti', 'cmp', 2, 'neurobio',
  'Alteraciones del reconocimiento de emociones, de la teoría de la mente y de la gestión emocional en el trastorno bipolar, más marcadas en las formas con psicosis. La revisión de la ISBD (2019) sobre cognición afectiva y los modelos integradores proponen la cognición social como objetivo terapéutico.',
  rel=['cogn_soc', 'cog_tb', 'continuo_ampliado'], grp='cognicion')
N('farmacos_cognicion', [350, 378, 379, 380],
  'Psicofármacos y cognición en el trastorno bipolar', 'Fármacos y cognición en el TB',
  'tx', 'ter', 'est', 2, 'clinical',
  'Efecto de los tratamientos del trastorno bipolar sobre la cognición: el litio tiene un efecto leve y en parte reversible; el valproato y los antipsicóticos de segunda generación muestran resultados heterogéneos; los estudios a dos años con antipsicóticos añadidos en el bipolar II no muestran deterioro.',
  rel=['cog_tb', 'lm_bip', 'vpa_bip'], grp='cognicion')
N('tx_cognicion', [382, 383, 384, 385, 386, 387, 388],
  'Tratamiento del déficit cognitivo en el trastorno bipolar', 'Tratar la cognición en el TB',
  'tx', 'ter', 'tcc', 3, 'clinical',
  'Ensayos dirigidos a mejorar la cognición en pacientes remitidos: remediación cognitiva y funcional, entrenamiento metacognitivo y fármacos procognitivos. La ISBD propone criterios para el diseño de estos ensayos; los resultados hasta 2021 son modestos e inconsistentes.',
  rel=['cog_tb', 'funcionamiento_tb'], grp='cognicion')

# ------------------------------------------------------------------ 7. riesgo y estadificación
N('alto_riesgo_bip', [412, 414, 415, 416, 425, 446, 450, 451, 452, 453, 454, 455],
  'Alto riesgo de trastorno bipolar: descendencia y criterios BAR', 'Alto riesgo de TB',
  'con', 'nos', 'inf', 2, 'clinical',
  'Identificación de jóvenes con riesgo elevado de trastorno bipolar a partir de la historia familiar (hijos de padres bipolares), de síntomas subumbrales y de la labilidad afectiva. Los criterios de riesgo bipolar (BAR) y las calculadoras de riesgo a cinco años predicen la conversión con exactitud moderada; las cohortes muestran trayectorias de ansiedad y depresión que preceden a la manía.',
  rel=['prodromo_bip', 'estadif_tb', 'tb_ped', 'hered_bip', 'dep_juvenil_bip'], grp='riesgo', tags=['chr', 'child'])
N('dep_juvenil_bip', [426, 427, 428],
  'Depresión juvenil y riesgo de bipolaridad', 'Depresión juvenil y TB',
  'con', 'nos', 'inf', 2, 'clinical',
  'Rasgos que, en la depresión de inicio infantil o adolescente, se asocian a una evolución bipolar: historia familiar de trastorno bipolar, síntomas maníacos subumbrales, psicosis, inicio brusco y viraje con antidepresivos. Las revisiones de veinte años de estudios describen diferencias de grado entre la depresión juvenil bipolar y la unipolar.',
  rel=['alto_riesgo_bip', 'dep_bip_vs_unip', 'tb_ped', 'conv_bip'], grp='riesgo', tags=['child'])
N('estadif_tb', [435, 436, 437, 438, 439, 440, 441, 442, 443, 444, 445],
  'Estadificación clínica del trastorno bipolar', 'Estadificación del TB',
  'mod', 'eti', 'mod', 2, 'clinical',
  'Modelos que ordenan el trastorno bipolar en estadios, desde el riesgo y el pródromo hasta la recurrencia y la forma persistente (McGorry, Kapczinski, Berk, consenso de la ISBD), con intervenciones distintas por estadio. Las cohortes holandesa y danesa muestran validez parcial; el valor añadido sobre el número de episodios y la respuesta a tratamientos tempranos siguen en estudio.',
  rel=['neuroprog_bip', 'prodromo_bip', 'alto_riesgo_bip', 'kindling', 'rdoc'], grp='estadios')
E('biomark_bip', [449, 562, 563, 564, 565, 566, 567, 568])

# ------------------------------------------------------------------ 8. moduladores
E('ad_tb_cautela', [463, 473, 474, 475])
E('riad', [464, 465, 467, 472])
E('tb_induc', [466, 478])
E('bp3', [468])
E('tb_embarazo', [476, 502, 672])
N('comorb_tb', [479, 480, 481, 482, 485, 503, 504],
  'Comorbilidad psiquiátrica y médica del trastorno bipolar', 'Comorbilidad del TB',
  'con', 'nos', 'bip', 2, 'clinical',
  'El trastorno bipolar se asocia con elevada comorbilidad psiquiátrica (trastornos de ansiedad, consumo de alcohol y otras sustancias, TDAH, trastornos de la personalidad) y médica (enfermedad cardiovascular, síndrome metabólico, diabetes). Las tasas agrupadas varían con el método y la fecha de los estudios. La mortalidad por todas las causas y por causas naturales es mayor que en la población general.',
  rel=['tb_tlp', 'toc_bip', 'tb_induc', 'monitorizacion_tb', 'suicidio_tb'], grp='residuo')
E('genero', [487])
E('hvulest', [488])

# ------------------------------------------------------------------ 9. poblaciones
E('tb_mayor', [499, 500])

# ------------------------------------------------------------------ 10. biología
E('hered_bip', [509, 510, 511, 515, 516, 523])
N('gwas_tb', [513, 517, 528, 531, 535, 555],
  'Genómica del trastorno bipolar: estudios de asociación del genoma completo', 'GWAS del TB',
  'fac', 'eti', 'gen', 1, 'neurobio',
  'Los estudios de asociación del genoma completo han pasado de un locus a casi trescientos con muestras crecientes y multiancestrales. La arquitectura es poligénica: muchas variantes comunes de efecto pequeño, con aportación menor de variantes raras y de variaciones en el número de copias. Las puntuaciones poligénicas explican una fracción pequeña del riesgo individual.',
  rel=['hered_bip', 'genes_tb', 'genet_compartida', 'subtipos_genetica'], grp='genetica')
N('genes_tb', [518, 520, 521, 525, 527, 532, 533, 534, 536, 537],
  'Genes y vías candidatos en el trastorno bipolar', 'Genes candidatos del TB',
  'fac', 'eti', 'gen', 3, 'neurobio',
  'De la era del ligamiento y los genes candidatos (BDNF, transportador de serotonina), con resultados no replicados, a los genes señalados por el GWAS: CACNA1C y ANK3, los canales iónicos y variantes raras de efecto grande como AKAP11. Los modelos en el ratón y el embudo del locus a la variante funcional buscan los mecanismos.',
  rel=['gwas_tb', 'clock_genes', 'hered_bip'], grp='genetica')
N('genet_compartida', [512, 514, 524, 526, 530, 538, 539, 540, 546, 547, 548],
  'Genética compartida del trastorno bipolar con otros trastornos', 'Genética compartida',
  'fac', 'eti', 'gen', 2, 'neurobio',
  'El trastorno bipolar comparte buena parte de su carga genética con la esquizofrenia y, en menor medida, con la depresión mayor, el TDAH y el consumo de sustancias; los estudios familiares suecos y los de correlación genética lo confirman. La psicosis estructura el espectro genético, y la genética separa el trastorno bipolar de la depresión mayor pese al solapamiento.',
  rel=['gwas_tb', 'continuo_ampliado', 'hered_bip', 'subtipos_genetica'], grp='genetica')
N('subtipos_genetica', [529, 541, 542, 543, 544, 545, 549, 550, 551, 552, 553],
  'Genética de los subtipos y de los cursos del trastorno bipolar', 'Genética de los subtipos',
  'fac', 'eti', 'gen', 2, 'neurobio',
  'El bipolar I tiene más carga genética compartida con la esquizofrenia y el bipolar II con la depresión mayor; la psicosis maníaca y la depresiva difieren en su carga. Las puntuaciones poligénicas se asocian con subfenotipos, con la comorbilidad con TDAH y con trayectorias de curso, y la genética de los diagnósticos actuales difiere de la de los antiguos.',
  rel=['genet_compartida', 'gwas_tb', 'tb1', 'tb2'], grp='genetica')
E('clock_genes', [519])
N('neuroimagen_tb', [556, 557, 558, 559, 560, 561],
  'Neuroimagen del trastorno bipolar', 'Neuroimagen del TB',
  'fac', 'eti', 'cir', 2, 'neurobio',
  'Hallazgos de neuroimagen estructural y funcional: aumento de los ventrículos y de los surcos en los metaanálisis clásicos, redes frontolímbicas en la manía, diferencias de sustancia blanca (anisotropía fraccional) entre la depresión bipolar y la unipolar, y alteraciones de la señalización intracelular. Los efectos son pequeños y no sirven para el diagnóstico individual.',
  rel=['biomark_bip', 'neuroprog_bip', 'genet_compartida'])
N('farmacogen_litio', [569, 570, 571, 572, 573, 574, 575, 576, 577, 578],
  'Genética de la respuesta al litio', 'Genética de la respuesta al litio',
  'fac', 'eti', 'gen', 3, 'neurobio',
  'La respuesta al litio tiene un componente familiar. En el consorcio ConLiGen, una mayor carga poligénica de esquizofrenia, depresión o TDAH se asocia a peor respuesta, y las puntuaciones de respuesta y las vías biológicas propuestas explican una fracción modesta. La respuesta difiere entre el bipolar I y el II.',
  rel=['lm_bip', 'gwas_tb', 'hered_bip'], grp='litio')

# ------------------------------------------------------------------ 11. evidencia y guías
E('interv_fam', [603, 604, 605, 608])
E('ipsrt', [606, 607])
E('fototer', [609, 610])
E('guias_comparadas_tb', [612, 616, 617, 618, 619, 620, 621, 624, 625, 626, 627, 628])
E('canmat_isbd_2018', [622, 623])
N('estabilizador_concepto', [614, 653, 779],
  'Concepto de eutimizante (estabilizador del ánimo)', 'Concepto de eutimizante',
  'tx', 'ter', 'est', 1, 'clinical',
  'Definición de lo que es un estabilizador del ánimo: eficacia en la fase aguda y en la prevención de al menos un polo sin empeorar el otro (criterio de Ghaemi), o en las dos fases y los dos polos (criterio estricto). Solo el litio cumple de forma consistente el criterio amplio; la lamotrigina previene sobre todo la depresión, y los anticonvulsivos no forman una clase homogénea.',
  rel=['lm_bip', 'lamotrig', 'vpa_bip', 'carbamaz', 'mantenimiento_tb'], grp='mant')

# ------------------------------------------------------------------ 12. eficacia por fase
N('tx_mania_aguda', [633, 634, 635, 636],
  'Tratamiento de la manía aguda: eficacia comparada', 'Tratamiento de la manía',
  'tx', 'ter', 'ap', 1, 'clinical',
  'Los antipsicóticos y los eutimizantes (litio, valproato, carbamazepina) son superiores al placebo en la manía aguda, con tamaños del efecto moderados y números necesarios a tratar de un solo dígito. Los metaanálisis en red sitúan al haloperidol, la risperidona y la olanzapina entre los más eficaces, con diferencias de tolerabilidad.',
  rel=['tx_mania_mixta', 'lm_bip', 'vpa_bip', 'olanzapina', 'risperidona', 'aripiprazol', 'quetiapina'], grp='fase')
E('dep_bip_tx', [637, 638, 639, 640, 641, 642, 643, 665])
N('mantenimiento_tb', [644, 645, 646, 647, 648, 649, 650],
  'Tratamiento de mantenimiento del trastorno bipolar', 'Mantenimiento del TB',
  'tx', 'ter', 'est', 1, 'clinical',
  'Prevención de recaídas tras el episodio agudo. Los fármacos difieren en el polo que previenen: el litio previene la manía y, en menor medida, la depresión; la lamotrigina, sobre todo la depresión; los antipsicóticos, sobre todo la manía, con la quetiapina como excepción. El índice de polaridad resume esta asimetría, y la elección se ajusta a la polaridad predominante.',
  rel=['lm_bip', 'lamotrig', 'quetiapina', 'poldom', 'estabilizador_concepto', 'recurrencia_bip'], grp='mant')

# ------------------------------------------------------------------ 13. exposición y seguridad
N('mecanismos_antibip', [657, 658],
  'Mecanismos de acción de los fármacos antibipolares', 'Mecanismos antibipolares',
  'mec', 'eti', 'nq', 2, 'neurobio',
  'Perfiles receptoriales y dianas intracelulares de los tratamientos del trastorno bipolar: antagonismo D2 y 5-HT2A, inhibición de GSK-3 y de la inositol-monofosfatasa por el litio, bloqueo de canales de sodio por los anticonvulsivos. El modelo de Kato (2022) integra estos mecanismos con la fisiopatología.',
  rel=['dopamina_bip', 'lm_bip', 'dep_bip_tx'])
N('monitorizacion_tb', [659, 660, 661, 662, 663, 664, 666, 667, 668],
  'Exposición, monitorización y seguridad de los fármacos antibipolares', 'Monitorización y seguridad',
  'tx', 'ter', 'est', 1, 'clinical',
  'Lo que hay que vigilar con cada fármaco: ocupación D2 y tiempo hasta la dosis de referencia, interacciones que cambian la exposición, controles analíticos (litemia, función renal y tiroidea, perfil metabólico), alertas de seguridad, carga motora y metabólica comparada. Los metaanálisis en red de 2024 ordenan los antipsicóticos por su efecto en el peso y el metabolismo.',
  rel=['lm_bip', 'litio_renal_tiroid', 'comorb_tb', 'vpa_bip', 'carbamaz'], grp='mant')
N('adherencia_tb', [669],
  'Adherencia al tratamiento en el trastorno bipolar', 'Adherencia en el TB',
  'tx', 'ter', 'soc', 2, 'clinical',
  'La falta de adherencia es frecuente, sobre todo con el litio, y se asocia a recaídas, ingresos y suicidio. Sus causas incluyen los efectos adversos, la falta de conciencia de enfermedad, las creencias sobre la medicación y el consumo de sustancias.',
  rel=['lai_tb', 'interv_fam', 'insight', 'lm_bip'])
N('lai_tb', [670],
  'Antipsicóticos inyectables de liberación prolongada en el trastorno bipolar', 'Inyectables de liberación prolongada',
  'tx', 'ter', 'ap', 2, 'clinical',
  'Los antipsicóticos de liberación prolongada (risperidona, aripiprazol, paliperidona) previenen sobre todo las recaídas maníacas y son una opción cuando la adherencia oral es mala. Los metaanálisis de 2016 a 2026 y las revisiones de expertos precisan su lugar en el mantenimiento.',
  rel=['adherencia_tb', 'risperidona', 'aripiprazol', 'mantenimiento_tb'])

# ------------------------------------------------------------------ 14. monografías: apartados en los nodos de cada fármaco
E('asenapina', [679, 680])
E('lm_bip', [681, 682, 683, 684, 685, 686, 687, 688, 689, 690])
E('litio_renal_tiroid', [691])
E('vpa_bip', R(692, 695))
E('carbamaz', R(696, 699))
E('olanzapina', R(700, 703))
E('lurasidona', R(704, 707))
E('aripiprazol', R(708, 711))
E('risperidona', R(712, 715))
E('venlafaxina', R(716, 719))
E('lamotrig', R(720, 723))
E('quetiapina', R(724, 727))
E('oxcarbazepina', R(728, 731))
E('ziprasidona', R(732, 735))
E('clozapina', R(736, 739))
E('brexpiprazol', R(740, 743))
E('cariprazina', R(744, 748))
E('lumateperona', [749])
E('dxm_bupropion', [750])
E('isrs', R(751, 754))
E('bupropion', R(755, 758))
E('clonidina', R(759, 762))
N('tamoxifeno_mania', R(763, 766),
  'Tamoxifeno y la inhibición de la proteína cinasa C en la manía', 'Tamoxifeno en la manía',
  'tx', 'ter', 'otr', 3, 'neurobio',
  'El tamoxifeno, inhibidor de la proteína cinasa C, mostró efecto antimaníaco en ensayos pequeños, en línea con la hipótesis de que el litio y el valproato actúan sobre esta vía. No tiene autorización para esta indicación, y las guías lo consideran experimental.',
  rel=['mecanismos_antibip', 'tx_mania_aguda'])
E('pax_bd', R(767, 770))
N('tiroides_tb', R(771, 774),
  'Hormona tiroidea (T3 y levotiroxina) en el trastorno bipolar', 'Hormona tiroidea en el TB',
  'tx', 'ter', 'otr', 2, 'clinical',
  'Uso de la triyodotironina y de la levotiroxina a dosis suprafisiológicas como tratamiento añadido en la depresión bipolar resistente y en la ciclación rápida. La evidencia procede de ensayos pequeños y de estudios abiertos.',
  rel=['crapid', 'resistencia_tb', 'litio_renal_tiroid'])
N('combinaciones_tb', R(775, 778),
  'Combinaciones de fármacos en el trastorno bipolar', 'Combinaciones en el TB',
  'tx', 'ter', 'est', 2, 'clinical',
  'Las combinaciones de un eutimizante con un antipsicótico son más eficaces que la monoterapia en la manía aguda y en la prevención, a costa de más efectos adversos. Las guías las incluyen entre las opciones de la manía aguda y tras la respuesta insuficiente a la monoterapia, y la polifarmacia es la regla en la práctica.',
  rel=['tx_mania_aguda', 'mantenimiento_tb', 'resistencia_tb'], grp='mant')

# ------------------------------------------------------------------ 16. resistencia y suicidio
N('resistencia_tb', [804, 805, 806, 807, 808],
  'Resistencia al tratamiento en el trastorno bipolar', 'Resistencia en el TB',
  'tx', 'ter', 'est', 2, 'clinical',
  'Definiciones de resistencia en la manía, la depresión y el mantenimiento, con la propuesta del CINP (2020) y sus niveles. Las estrategias incluyen la combinación, la clozapina, la terapia electroconvulsiva, la ketamina y otros fármacos añadidos con evidencia limitada; los ensayos en depresión con dos fracasos previos son escasos.',
  rel=['clozapina', 'tec_dep', 'ketamina', 'esketamina', 'pax_bd', 'combinaciones_tb', 'tiroides_tb'])
E('ketamina', [809])
E('tec_dep', [810])
E('esketamina', [811])
N('suicidio_tb', [815, 816, 817, 818, 824],
  'Suicidio en el trastorno bipolar', 'Suicidio en el TB',
  'con', 'nos', 'bip', 2, 'clinical',
  'El trastorno bipolar es uno de los trastornos con mayor riesgo de suicidio: la mortalidad estandarizada por suicidio multiplica varias veces la de la población general. El riesgo se concentra en las fases depresivas y mixtas, en los primeros años de enfermedad y tras el alta, y requiere una evaluación independiente en cada fase con un plan de seguridad.',
  rel=['ideac_suic', 'antisuic_comp', 'lm_bip', 'cssrs', 'comorb_tb'], grp='residuo', tags=['risk'])
E('antisuic_comp', [819, 820, 821, 822, 823])
