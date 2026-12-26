"""Catálogo de la ampliación ordenada: cada tema o concepto del atlas nosológico recibe las láminas
del Atlas clínico-geométrico del espectro afectivo que lo tratan (por número de página de la v5.19).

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
N('tb_criterios_hist', [6, 7, 8, 9, 10, 11, 13, 14, 19],
  'Criterios del trastorno bipolar: del DSM-I al DSM-5-TR y la CIE-11', 'Criterios bipolares: historia',
  'con', 'nos', 'bip', 1, 'dsm',
  'Evolución de la definición operativa del trastorno bipolar en las clasificaciones oficiales: la «reacción maníaco-depresiva» del DSM-I (1952), la separación bipolar-unipolar del DSM-III (1980), la incorporación del bipolar II en el DSM-IV (1994), la exigencia de aumento de energía o actividad en el criterio A del DSM-5 (2013) y la convergencia y las diferencias con la CIE-10 y la CIE-11. Incluye las precisiones temporales (cuatro días para la hipomanía, siete para la manía) y el estatuto de la hipomanía inducida por antidepresivos.',
  rel=['tb1', 'tb2', 'cicl', 'ep_mania', 'ep_hipom', 'aredoc_parker', 'bp3', 'dsm2'], grp='criterios')
E('aredoc_parker', [12], rel=['tb_criterios_hist'])
E('emel', [15, 16, 17])
E('ep_depmay', [18], rel=['emel'])
N('cat_dim_animo', [20],
  'Categorías y dimensiones en los trastornos del ánimo', 'Categorías y dimensiones del ánimo',
  'mod', 'eti', 'mod', 2, 'dimensional',
  'Debate sobre si los trastornos del ánimo se describen mejor como categorías discretas o como dimensiones continuas: validez (si hay puntos de rareza natural entre trastornos), utilidad clínica de las categorías y pruebas de continuidad sintomática entre las formas unipolares, bipolares y subumbrales.',
  rel=['p_factor', 'rdoc', 'hitop_anx', 'continuo_uni_bip', 'espectro_bipolar'])
E('ep_mania', [28, 29, 31, 37])
E('estadios_mania', [30])
N('mania_estructura', [32, 33, 34, 35, 36, 118],
  'Estructura sintomática de la manía: análisis factoriales y subtipos', 'Estructura de la manía',
  'con', 'nos', 'bip', 3, 'dimensional',
  'Los análisis factoriales y de clases latentes de la manía coinciden en un núcleo de activación psicomotora y separan, con matices según la muestra y la escala, factores de euforia-grandiosidad, irritabilidad-hostilidad, psicosis y síntomas depresivos o disfóricos. La «manía disfórica» de las clasificaciones encubre dos componentes distintos: lo depresivo y lo irritable-hostil.',
  rel=['ep_mania', 'mxto', 'ymrs', 'mania_psicotica', 'mania_delirante'], grp='mania')
E('munip', [38, 39, 40])
N('mania_delirante', [41, 42, 43],
  'Manía delirante y catatonía en la fase maníaca', 'Manía delirante y catatonía',
  'sin', 'nos', 'bip', 2, 'classic',
  'Forma de manía de inicio brusco con obnubilación de la conciencia, desorientación, agitación extrema y, a menudo, signos catatónicos (Bell, 1849). Se superpone con la catatonía maníaca y obliga al diagnóstico diferencial con causas orgánicas, como la encefalitis anti-NMDAR. Las series y revisiones señalan la eficacia de las benzodiacepinas y de la terapia electroconvulsiva, y la mala tolerancia a los antipsicóticos.',
  rel=['ep_mania', 'nmda', 'tec_dep', 'mania_estructura'], grp='mania', tags=['emerg', 'organic'])
N('mania_psicotica', [44, 45, 46],
  'Manía con síntomas psicóticos y su frontera con la esquizofrenia', 'Manía psicótica',
  'sin', 'nos', 'brg', 2, 'clinical',
  'La manía con delirios o alucinaciones es más grave en el episodio, pero en las cohortes no se asocia de forma consistente a peor pronóstico a largo plazo. Las comparaciones con la esquizofrenia por dimensiones, por rasgos del habla y por observación en planta muestran solapamiento en la psicosis y diferencias en la desorganización, la afectividad y el curso.',
  rel=['ep_mania', 'esq', 'teasqb', 'mania_estructura', 'continuo_ampliado'], grp='psicosis')
N('prodromo_bip', [47, 417, 433, 434, 435, 436, 437, 438],
  'Pródromo del trastorno bipolar: lo que precede a la primera manía', 'Pródromo bipolar',
  'con', 'nos', 'inf', 3, 'clinical',
  'Síntomas y signos que preceden al primer episodio maníaco o hipomaníaco: labilidad afectiva, síntomas depresivos, ansiedad, alteraciones del sueño e hipomanía subumbral, a menudo durante meses o años. Los estudios retrospectivos de primer ingreso, las entrevistas prospectivas del pródromo (como la BPSS-P) y las cohortes de descendencia de alto riesgo describen un pródromo largo e inespecífico, con un valor predictivo individual aún limitado.',
  rel=['alto_riesgo_bip', 'estadif_tb', 'tb_ped', 'dep_juvenil_bip'], grp='riesgo', tags=['chr', 'child'])
N('dep_bipolar', [48, 49, 50, 51],
  'Depresión bipolar: fenomenología del episodio', 'Depresión bipolar',
  'sin', 'nos', 'bip', 1, 'clinical',
  'El episodio depresivo del trastorno bipolar cumple los mismos criterios que la depresión mayor, pero se asocia con más frecuencia a hipersomnia, enlentecimiento psicomotor, síntomas atípicos, rasgos psicóticos y síntomas mixtos. Los análisis de clases latentes separan subtipos (como una depresión hiporreactiva y otra hiperreactiva), y los síntomas tienden a repetirse de un episodio al siguiente.',
  rel=['ep_depmay', 'dep_bip_vs_unip', 'ind_bipdep', 'dep_mixta_bz', 'dep_atip_bip', 'dep_bip_tx'], grp='depresion')
E('minkowski', [52])
N('tb_tlp', [53, 224, 225, 226, 229, 487, 488, 490],
  'Trastorno bipolar y trastorno límite de la personalidad', 'TB y trastorno límite',
  'con', 'nos', 'tp', 2, 'clinical',
  'Frontera diagnóstica y comorbilidad entre el trastorno bipolar, sobre todo el tipo II, y el trastorno límite de la personalidad. Comparten inestabilidad afectiva e impulsividad, pero difieren en la reactividad interpersonal de los cambios de ánimo, la duración de los estados, la autoimagen y el curso. La comorbilidad empeora el pronóstico, y la impulsividad rasgo se asocia al consumo de sustancias y a la agresión.',
  rel=['tlp', 'tb2', 'cicl', 'comorb_tb', 'dep_atip_bip'], grp='frontera')
E('tiempo_mania', [56, 57, 58])
N('fen_mania', [59, 60, 61, 63],
  'Fenomenología de la manía y de los estados mixtos: cuerpo, otros y mundo', 'Fenomenología de la manía',
  'mod', 'eti', 'fen', 3, 'phenom',
  'Descripciones fenomenológicas de la manía y de los estados mixtos centradas en la corporalidad, el temple de ánimo y la relación con los demás: la «volatilización» del mundo en Binswanger, la desincronización intersubjetiva y la desregulación de la identidad en autores contemporáneos (Fuchs, Sass, Stanghellini), y la lectura de los estados mixtos como transiciones entre estructuras de la experiencia. Se apoya en la descripción clínica y en estudios cualitativos, con escasa contrastación empírica.',
  rel=['tiempo_mania', 'binswang', 'minkowski', 'tellenbach', 'mxto', 'ep_mania'], grp='fen')
E('tellenbach', [62])

# ------------------------------------------------------------------ 2. espectro bipolar
N('espectro_bipolar', [70, 71, 74, 78, 79, 80, 82, 83, 84, 97],
  'Espectro bipolar: concepto, propuestas y objeciones', 'Espectro bipolar',
  'con', 'nos', 'bip', 3, 'akiskal',
  'Propuesta de que entre el trastorno bipolar I y la depresión unipolar existe un continuo de formas (bipolar II, ciclotimia, hipomanía breve o inducida, temperamentos hipertímico y ciclotímico, depresión con historia familiar bipolar). Las propuestas de Klerman (1981), Akiskal, Angst (Zúrich) y Ghaemi difieren en los umbrales y en los criterios; las objeciones se refieren a la inflación de las cifras de prevalencia, a la heterogeneidad de las definiciones y a su escaso valor predictivo.',
  rel=['bipsft', 'ghaemi_bsd', 'tb2', 'cicl', 'bp3b', 'tempcicl', 'bip_subumbral', 'continuo_uni_bip'], grp='espectro', tags=['akiskal'])
E('locura_md', [72, 73], rel=['kraepelin_1913', 'melinv', 'mixtos_krp'])
N('bip_subumbral', [75, 77, 81, 119, 282],
  'Bipolaridad subumbral: hipomanía breve y síntomas maníacos subsindrómicos', 'Bipolaridad subumbral',
  'sin', 'nos', 'bip', 2, 'zurich',
  'Hipomanías de menos de cuatro días o con menos síntomas de los exigidos y síntomas maníacos aislados en la población. Los estudios de Zúrich, Pisa y Seattle y la cohorte NEMESIS-2 muestran que son frecuentes, que se asocian a historia familiar, deterioro y uso de servicios, y que una parte evoluciona hacia un trastorno bipolar. La duración de dos o tres días no distingue validadores de la de cuatro o más.',
  rel=['bp3b', 'espectro_bipolar', 'emsu', 'floa', 'tb2'], grp='espectro', tags=['chr'])
E('bp3b', [76])
E('epi_bip', [85])
E('ghaemi_bsd', [87])
E('bipsft', [88, 621])
E('tempcicl', [55, 89, 91, 106, 107])
E('bp2h', [90])
E('cicl', [92, 93, 424])
E('tb2', [94, 95, 96, 98, 99, 213])
N('continuo_uni_bip', [100, 101, 102, 103, 104, 105, 120],
  'Continuo o discontinuidad entre depresión unipolar y trastorno bipolar', 'Continuo unipolar-bipolar',
  'con', 'nos', 'dep', 3, 'dimensional',
  'Debate entre la separación de Leonhard, Angst y Perris (1957–1966) de las formas unipolares y bipolares y la hipótesis de un continuo. A favor del continuo se citan la depresión mixta, las conversiones de unipolar a bipolar y la contrapolaridad en la depresión mayor; a favor de la discontinuidad, las diferencias en la edad de inicio, la historia familiar y la genética.',
  rel=['perris', 'conv_bip', 'dep_mixta_bz', 'espectro_bipolar', 'dep_bip_vs_unip', 'cat_dim_animo'], grp='continuo')
N('rasgos_uni_bip', [108, 109, 110, 111],
  'Personalidad, impulsividad y estilos cognitivos: depresión unipolar frente a trastorno bipolar', 'Personalidad: unipolar y bipolar',
  'fac', 'eti', 'psi', 2, 'clinical',
  'Comparaciones en eutimia de rasgos de personalidad (cinco factores), impulsividad rasgo, estilos cognitivos y autoimagen implícita entre personas con depresión unipolar, con trastorno bipolar y sus familiares. Las diferencias son de grado y dependen del estado residual; la impulsividad rasgo aparece también en familiares no afectados.',
  rel=['tempcicl', 'continuo_uni_bip', 'tb_tlp'])
E('insight', [112, 401])
E('dep_atip_bip', [113, 114, 115, 116, 117])
N('creatividad_bip', [121, 122, 123, 124, 677],
  'Creatividad y trastorno bipolar', 'Creatividad y TB',
  'fac', 'eti', 'psi', 3, 'clinical',
  'Asociación entre trastornos del ánimo y creatividad, documentada en escritores y artistas, en sus familiares y en registros poblacionales: el exceso de trastorno bipolar se observa más en los familiares sanos y en formas leves que en los pacientes graves, lo que sugiere una relación en U invertida. El metaanálisis de 2023 sobre pensamiento divergente no muestra una ventaja consistente en los pacientes. El litio no reduce la productividad creativa en la mayoría de los estudios.',
  rel=['tempcicl', 'lm_bip', 'hered_bip'])

# ------------------------------------------------------------------ 3. modelos
E('p_factor', [130, 131])
E('rdoc', [132])
N('modelo_ace', [133, 152, 155],
  'Modelo ACE: actividad, cognición y emoción en los estados afectivos', 'Modelo ACE',
  'mod', 'eti', 'mod', 3, 'kraepelin',
  'Descomposición de los estados afectivos en tres dominios (actividad, cognición y emoción), heredera de las formas mixtas de Kraepelin y Weygandt. Los estados mixtos se entienden como dominios fuera de sincronía, y la cronología de los cambios en cada dominio sirve para describir las transiciones entre fases.',
  rel=['mixtos_krp', 'mxto', 'emsu', 'kraep_grund'], grp='mixtos', tags=['kouk'])
N('eje_md_modelos', [135, 136, 528],
  'Modelos del eje maníaco-depresivo: unitario, bipolar o biaxial', 'Modelos del eje maníaco-depresivo',
  'mod', 'eti', 'mod', 3, 'dimensional',
  'Modelos que sitúan la manía y la depresión como polos opuestos de una sola dimensión, como dos dimensiones independientes o como un sistema con dos ejes (rango y tonicidad del ánimo, en el modelo biaxial de Askland y Parsons, 2006). Cada modelo predice de forma distinta los estados mixtos y la herencia.',
  rel=['continuo_uni_bip', 'modelo_ace', 'primacia_mania', 'mxto'])
N('neurodes_tb', [137],
  'Subfenotipo del neurodesarrollo en el trastorno bipolar', 'Neurodesarrollo en el TB',
  'fac', 'eti', 'ndv', 3, 'neurobio',
  'Propuesta de un subgrupo de pacientes con trastorno bipolar con marcadores del neurodesarrollo (signos neurológicos menores, antecedentes de trastornos del neurodesarrollo, inicio precoz) y peor evolución, descrito en la cohorte FACE-BD (2025). Se opone o se complementa con el modelo de neuroprogresión.',
  rel=['neuroprog_bip', 'edad_inicio_bip'])
E('kindling', [138])
N('primacia_mania', [139, 140, 345],
  'Primacía de la manía: la hipótesis de Koukopoulos', 'Primacía de la manía',
  'mod', 'eti', 'mod', 3, 'koukopoulos',
  'Hipótesis de que la excitación maníaca es el fenómeno primario del ciclo y la depresión su consecuencia, con implicaciones terapéuticas: tratar la manía para prevenir la depresión y evitar los antidepresivos. Carece de prueba directa; se ha formulado también como «hipertensión del ánimo» y como extensión de la depresión por plasticidad y carga alostática.',
  rel=['secuencia_ciclo', 'dmko', 'kindling', 'eje_md_modelos'], tags=['kouk'])
E('zeitgebers', [141])
N('recompensa_bas', [142, 143, 461],
  'Hipersensibilidad a la recompensa (BAS) y modelos computacionales de la manía', 'Recompensa y BAS',
  'mod', 'eti', 'cmp', 3, 'behavioral',
  'Modelo de rasgo según el cual la vulnerabilidad bipolar consiste en una hipersensibilidad del sistema de activación conductual (BAS) ante metas y recompensas: los acontecimientos de logro desencadenarían la hipomanía y los de pérdida, la depresión. Tiene apoyo preliminar en estudios prospectivos. Los modelos computacionales del ruido neural y de las redes de atractores proponen mecanismos para la inestabilidad del ánimo.',
  rel=['recompensa', 'zeitgebers', 'hvulest'])
N('neuroprog_bip', [144, 585, 586, 587, 588, 589, 590, 591, 592, 593, 594, 595, 596, 597, 598, 599, 600, 601],
  'Neuroprogresión en el trastorno bipolar: hipótesis, pruebas y debate', 'Neuroprogresión',
  'mod', 'eti', 'ndv', 3, 'neurobio',
  'Hipótesis de que la repetición de episodios produce cambios biológicos acumulativos (inflamación, estrés oxidativo, disfunción mitocondrial, pérdida de neurotrofinas) que se traducen en ciclos más rápidos, peor respuesta y deterioro cognitivo. Los estudios longitudinales de cognición y de neuroimagen no han mostrado un deterioro medible desde el inicio en la mayoría de los pacientes, y el debate de 2023–2024 enfrenta a quienes la consideran refutada con quienes la defienden como modelo útil para la estadificación.',
  rel=['kindling', 'estadif_tb', 'biomark_bip', 'cog_tb', 'neurodes_tb'], grp='estadios')
N('dopamina_bip', [145],
  'Hipótesis dopaminérgica del trastorno bipolar', 'Dopamina y TB',
  'mec', 'eti', 'nq', 3, 'neurobio',
  'Propuesta de que la manía se asocia a un aumento de la transmisión dopaminérgica y la depresión bipolar a su descenso, apoyada en la inducción de manía por anfetamina y levodopa, en la eficacia antimaníaca de los antagonistas D2 y en estudios de neuroimagen con resultados parciales.',
  rel=['dopa_hyp', 'mecanismos_antibip', 'viraje_mania'])

# ------------------------------------------------------------------ 4. mixticidad
E('mxto', [151, 153, 156, 157, 158, 162, 164, 165, 181])
E('mixtos_krp', [154])
E('dep_mixta_bz', [159, 160, 163, 166, 168, 169, 170, 171, 172, 173, 174])
E('dmko', [167])
E('emsu', [161])
E('tx_mania_mixta', [175, 176, 177, 178, 179, 180])

# ------------------------------------------------------------------ 5. evaluación y diferencial
E('caract_mcintyre', [186])
N('cribado_bip', [86, 187, 190, 191, 192],
  'Cribado de la bipolaridad: instrumentos y exactitud', 'Cribado de bipolaridad',
  'ins', 'ter', 'ins', 2, 'clinical',
  'Comparación de los cuestionarios de cribado (MDQ, HCL-32, BSDS) y de las entrevistas estructuradas en la detección del trastorno bipolar. Su sensibilidad y especificidad dependen del ámbito (población general, atención primaria o consulta especializada) y del subtipo, y ninguno sustituye a la entrevista clínica con informantes.',
  rel=['mdq', 'hcl32', 'bsds', 'ind_bipdep', 'infradx_bip'], grp='cribado')
N('escalas_tb', [188, 189, 194],
  'Escalas de evaluación en el trastorno bipolar', 'Escalas en el TB',
  'ins', 'ter', 'ins', 1, 'clinical',
  'Escalas de gravedad de la manía y de la depresión, de temperamento y de dominios psicométricos usadas en el trastorno bipolar, desde las de observación en planta (MSRS, 1971) hasta las entrevistas actuales (CARS-M, YMRS, MADRS), con su ámbito de uso y sus limitaciones.',
  rel=['ymrs', 'cribado_bip', 'caract_mcintyre'], grp='cribado')
E('ymrs', [195])
E('hcl32', [193])
E('ind_bipdep', [196, 202, 203, 204, 205, 206, 207, 208, 210, 216])
N('dep_bip_vs_unip', [197, 198, 199, 200, 201, 209, 211, 212, 215],
  'Depresión bipolar frente a depresión unipolar: diferencias clínicas', 'Depresión bipolar o unipolar',
  'con', 'nos', 'dep', 2, 'clinical',
  'Rasgos que, sin ser patognomónicos, son más frecuentes en la depresión bipolar que en la unipolar: inicio temprano, historia familiar de trastorno bipolar, episodios breves y recurrentes, inicio o final bruscos, síntomas atípicos, psicosis, rasgos mixtos y viraje con antidepresivos. Las clases latentes y las grandes muestras clínicas confirman un gradiente más que una frontera.',
  rel=['ind_bipdep', 'dep_bipolar', 'conv_bip', 'continuo_uni_bip', 'cribado_bip'], grp='depresion')
E('isbd_diag_2008', [214])
N('infradx_bip', [217, 218, 219, 451, 452],
  'Infradiagnóstico y retraso diagnóstico del trastorno bipolar', 'Infradiagnóstico del TB',
  'con', 'nos', 'bip', 2, 'clinical',
  'El trastorno bipolar se diagnostica con años de retraso desde el primer episodio, sobre todo cuando el curso empieza con depresión. Las encuestas de 1994–2000 y las revisiones posteriores cifran la latencia en varios años; el metaanálisis de 2025 estima la duración del trastorno sin diagnosticar ni tratar, y la estabilidad del diagnóstico a lo largo del tiempo es moderada.',
  rel=['ind_bipdep', 'cribado_bip', 'conv_bip', 'tb_dx_retos'], grp='diagnostico')
E('mania_sec', [220, 222])
E('kls', [221])
E('tb_dx_retos', [223])
N('toc_bip', [227, 560],
  'Trastorno obsesivo-compulsivo y trastorno bipolar', 'TOC y TB',
  'con', 'nos', 'toc', 3, 'clinical',
  'Comorbilidad entre el trastorno bipolar y el obsesivo-compulsivo: los síntomas obsesivos aparecen con frecuencia ligados a las fases depresivas o mixtas y remiten con ellas. Se discute si se trata de comorbilidad verdadera o de síntomas del ánimo, y la genómica a gran escala no confirma la red de genes candidatos propuesta.',
  rel=['toc_dsm', 'comorb_tb'])
E('tb_ped', [228, 421, 422, 423, 425, 426, 427, 428, 460, 497, 499, 500, 501, 502, 503, 504, 511], rel=['dmdd', 'pdm2', 'pers_emergente'])
E('ppp', [230])
E('pcicloid', [231])
E('teasqb', [232, 233])
E('dpsic', [234])

# ------------------------------------------------------------------ 6. curso, polaridad y residuo
E('conv_bip', [252, 258, 259, 260, 261, 262])
N('secuencia_ciclo', [253, 254, 255, 256],
  'Secuencia de las fases: ciclos MDI y DMI', 'Secuencia MDI/DMI',
  'con', 'nos', 'bip', 3, 'koukopoulos',
  'Orden en que se suceden las fases dentro del ciclo: manía, depresión e intervalo libre (MDI) o depresión, manía e intervalo (DMI), además del ciclo continuo y de las formas irregulares. Koukopoulos (1980) describió cinco cursos y su respuesta al tratamiento; los estudios posteriores atribuyen al patrón MDI mejor respuesta al litio.',
  rel=['primacia_mania', 'lm_bip', 'curso_tb', 'dmko'], tags=['kouk'], grp='curso')
N('curso_tb', [257, 263, 264, 265, 266, 267, 268, 269, 270, 271, 277, 278, 279, 280, 403],
  'Curso longitudinal del trastorno bipolar', 'Curso del TB',
  'con', 'nos', 'bip', 2, 'clinical',
  'Historia natural del trastorno bipolar en las cohortes prospectivas (Zúrich, NIMH-CDS, Stanley, Prechter): los pacientes pasan con síntomas cerca de la mitad de las semanas de seguimiento, sobre todo depresivos, y el bipolar II acumula más tiempo en depresión que el I. Las remisiones completas y sostenidas son minoritarias, y los estudios con redes de síntomas y subclases fenotípicas describen trayectorias distintas.',
  rel=['tb1', 'tb2', 'poldom', 'recurrencia_bip', 'funcionamiento_tb', 'life_chart', 'floa'], grp='curso')
N('life_chart', [272, 273, 274, 275, 276],
  'Gráfico vital (life chart) del trastorno bipolar', 'Life chart',
  'ins', 'ter', 'ins', 2, 'clinical',
  'Registro gráfico, retrospectivo o prospectivo, de los episodios, los síntomas subsindrómicos, los tratamientos y los acontecimientos vitales a lo largo del tiempo. La red Stanley lo usó como medida principal de curso; los estudios metodológicos comparan las reglas para contar episodios y su concordancia con las entrevistas retrospectivas y las escalas.',
  rel=['curso_tb', 'escalas_tb'], grp='cribado')
N('edad_inicio_bip', [281, 283, 284, 285, 286, 287, 288],
  'Edad de inicio del trastorno bipolar', 'Edad de inicio',
  'con', 'nos', 'bip', 2, 'clinical',
  'La edad de inicio sigue una distribución trimodal (inicio temprano, intermedio y tardío). El inicio temprano se asocia a más carga familiar, comorbilidad, ciclación rápida, intentos de suicidio y peor evolución; el inicio tardío, a causas médicas y a un subgrupo sin carga familiar. La media publicada ha bajado con el tiempo.',
  rel=['tb_ped', 'bpvi', 'tb_mayor', 'curso_tb'], grp='curso')
E('poldom', [289, 290, 291, 292, 293, 294, 295, 296, 297, 298, 299, 300, 301, 302])
E('crapid', [303, 313, 314, 315, 316, 317, 318, 319, 320, 321, 322, 323, 324])
N('estacionalidad_bip', [304, 305, 306, 307, 308, 309, 310, 311, 312],
  'Estacionalidad del trastorno bipolar', 'Estacionalidad del TB',
  'fac', 'eti', 'cro', 2, 'neurobio',
  'Variación estacional de los episodios y de los ingresos: picos de manía en primavera y verano y de depresión en otoño e invierno, con diferencias por latitud y hemisferio. El especificador de patrón estacional del DSM exige una relación temporal regular durante dos años; los registros a largo plazo relacionan los ingresos con el fotoperiodo, y se ha propuesto que la velocidad de cambio de la luz solar actúe como señal.',
  rel=['zeitgebers', 'cronotipo', 'fototer', 'crapid'])
N('recurrencia_bip', [325, 326, 327, 328, 329, 330, 331, 332, 333, 334, 336],
  'Recurrencia, recaída y pródromos en el trastorno bipolar', 'Recurrencia y recaída',
  'con', 'nos', 'bip', 2, 'clinical',
  'Riesgo de nuevos episodios tras el primero y tras cada episodio índice: la recurrencia es la norma, y la polaridad del episodio índice predice la de la recaída. Los episodios maníacos y mixtos tienden a repetirse fieles a su tipo. Los pródromos de recaída (sobre todo la reducción del sueño antes de la manía) son reconocibles por el paciente y la familia y permiten la intervención precoz.',
  rel=['curso_tb', 'poldom', 'mantenimiento_tb', 'zeitgebers'], grp='curso')
N('viraje_mania', [337, 338, 339, 340, 341, 342, 343, 344],
  'Viraje de la depresión a la manía: proceso y mecanismos', 'Viraje a la manía',
  'mec', 'eti', 'nq', 3, 'neurobio',
  'Transición de la depresión a la manía, descrita en observaciones longitudinales desde Bunney (1972): reducción del sueño, aumento de catecolaminas y precipitación por fármacos. Los mecanismos propuestos incluyen las catecolaminas, el eje hipotalámico-hipofisario-suprarrenal, la privación de sueño y el BDNF, y la neuroimagen implica a la amígdala, la corteza orbitofrontal y la ínsula. Las tasas y los predictores del viraje con antidepresivos varían según la clase.',
  rel=['riad', 'bp3', 'dopamina_bip', 'ad_tb_cautela'])
E('floa', [348, 349])
N('funcionamiento_tb', [346, 347, 350, 393, 394, 395, 396, 397, 398, 399, 400, 402, 404, 405],
  'Funcionamiento psicosocial, carga y calidad de vida en el trastorno bipolar', 'Funcionamiento en el TB',
  'con', 'nos', 'bip', 2, 'clinical',
  'Gran parte de los pacientes no recupera el nivel de funcionamiento previo aun en remisión sintomática. La discapacidad laboral y social se asocia a los síntomas depresivos subumbrales, a los déficits cognitivos, al número de episodios y a la comorbilidad; los factores protectores y las intervenciones específicas (remediación funcional) son objeto de estudio.',
  rel=['floa', 'cog_tb', 'curso_tb', 'tx_cognicion'], grp='residuo')
N('cog_tb', [351, 352, 353, 355, 356, 357, 358, 359, 360, 361, 362, 363, 364, 367, 368, 369, 370, 371, 374, 385],
  'Cognición en el trastorno bipolar', 'Cognición en el TB',
  'fac', 'eti', 'cmp', 1, 'neurobio',
  'Los pacientes con trastorno bipolar muestran, también en eutimia, déficits de atención, memoria verbal, función ejecutiva y velocidad de procesamiento, de menor magnitud que en la esquizofrenia y mayores en la fase aguda. La heterogeneidad es grande: una parte de los pacientes tiene un perfil cognitivo normal. La psicosis previa, la edad, la carga de episodios, la resistencia a la insulina y la reserva cognitiva modulan el déficit; las quejas subjetivas se relacionan más con el ánimo que con el rendimiento objetivo.',
  rel=['cogn', 'cog_social_tb', 'funcionamiento_tb', 'farmacos_cognicion', 'tx_cognicion', 'neuroprog_bip'], grp='cognicion')
E('continuo_ampliado', [365, 366, 379])
E('bpvi', [372, 373])
N('cog_social_tb', [375, 376, 377, 378, 380, 381],
  'Cognición social y procesamiento emocional en el trastorno bipolar', 'Cognición social en el TB',
  'fac', 'eti', 'cmp', 2, 'neurobio',
  'Alteraciones del reconocimiento de emociones, de la teoría de la mente y de la gestión emocional en el trastorno bipolar, más marcadas en las formas con psicosis. La revisión de la ISBD (2019) sobre cognición afectiva y los modelos integradores proponen la cognición social como objetivo terapéutico.',
  rel=['cogn_soc', 'cog_tb', 'continuo_ampliado'], grp='cognicion')
N('farmacos_cognicion', [354, 382, 383, 384],
  'Psicofármacos y cognición en el trastorno bipolar', 'Fármacos y cognición en el TB',
  'tx', 'ter', 'est', 2, 'clinical',
  'Efecto de los tratamientos del trastorno bipolar sobre la cognición: el litio tiene un efecto leve y en parte reversible; el valproato y los antipsicóticos de segunda generación muestran resultados heterogéneos; los estudios a dos años con antipsicóticos añadidos en el bipolar II no muestran deterioro.',
  rel=['cog_tb', 'lm_bip', 'vpa_bip'], grp='cognicion')
N('tx_cognicion', [386, 387, 388, 389, 390, 391, 392],
  'Tratamiento del déficit cognitivo en el trastorno bipolar', 'Tratar la cognición en el TB',
  'tx', 'ter', 'tcc', 3, 'clinical',
  'Ensayos dirigidos a mejorar la cognición en pacientes remitidos: remediación cognitiva y funcional, entrenamiento metacognitivo y fármacos procognitivos. La ISBD propone criterios para el diseño de estos ensayos; los resultados hasta 2021 son modestos e inconsistentes.',
  rel=['cog_tb', 'funcionamiento_tb'], grp='cognicion')

# ------------------------------------------------------------------ 7. riesgo y estadificación
N('alto_riesgo_bip', [416, 418, 419, 420, 429, 450, 454, 455, 456, 457, 458, 459],
  'Alto riesgo de trastorno bipolar: descendencia y criterios BAR', 'Alto riesgo de TB',
  'con', 'nos', 'inf', 2, 'clinical',
  'Identificación de jóvenes con riesgo elevado de trastorno bipolar a partir de la historia familiar (hijos de padres bipolares), de síntomas subumbrales y de la labilidad afectiva. Los criterios de riesgo bipolar (BAR) y las calculadoras de riesgo a cinco años predicen la conversión con exactitud moderada; las cohortes muestran trayectorias de ansiedad y depresión que preceden a la manía.',
  rel=['prodromo_bip', 'estadif_tb', 'tb_ped', 'hered_bip', 'dep_juvenil_bip'], grp='riesgo', tags=['chr', 'child'])
N('dep_juvenil_bip', [430, 431, 432],
  'Depresión juvenil y riesgo de bipolaridad', 'Depresión juvenil y TB',
  'con', 'nos', 'inf', 2, 'clinical',
  'Rasgos que, en la depresión de inicio infantil o adolescente, se asocian a una evolución bipolar: historia familiar de trastorno bipolar, síntomas maníacos subumbrales, psicosis, inicio brusco y viraje con antidepresivos. Las revisiones de veinte años de estudios describen diferencias de grado entre la depresión juvenil bipolar y la unipolar.',
  rel=['alto_riesgo_bip', 'dep_bip_vs_unip', 'tb_ped', 'conv_bip'], grp='riesgo', tags=['child'])
N('estadif_tb', [439, 440, 441, 442, 443, 444, 445, 446, 447, 448, 449],
  'Estadificación clínica del trastorno bipolar', 'Estadificación del TB',
  'mod', 'eti', 'mod', 2, 'clinical',
  'Modelos que ordenan el trastorno bipolar en estadios, desde el riesgo y el pródromo hasta la recurrencia y la forma persistente (McGorry, Kapczinski, Berk, consenso de la ISBD), con intervenciones distintas por estadio. Las cohortes holandesa y danesa muestran validez parcial; el valor añadido sobre el número de episodios y la respuesta a tratamientos tempranos siguen en estudio.',
  rel=['neuroprog_bip', 'prodromo_bip', 'alto_riesgo_bip', 'kindling', 'rdoc'], grp='estadios')
E('biomark_bip', [453, 568, 569, 570, 571, 572, 573, 574])

# ------------------------------------------------------------------ 8. moduladores
E('ad_tb_cautela', [467, 477, 478, 479, 786],
  rel=['agomelatina', 'moclobemida', 'tianeptina', 'mianserina', 'reboxetina', 'amisulprida', 'sulpirida', 'sertindol'])
E('riad', [468, 469, 471, 476])
E('tb_induc', [470, 482])
E('bp3', [472])
E('tb_embarazo', [480, 508, 678])
N('comorb_tb', [483, 484, 485, 486, 489, 509, 510],
  'Comorbilidad psiquiátrica y médica del trastorno bipolar', 'Comorbilidad del TB',
  'con', 'nos', 'bip', 2, 'clinical',
  'El trastorno bipolar se asocia con elevada comorbilidad psiquiátrica (trastornos de ansiedad, consumo de alcohol y otras sustancias, TDAH, trastornos de la personalidad) y médica (enfermedad cardiovascular, síndrome metabólico, diabetes). Las tasas agrupadas varían con el método y la fecha de los estudios. La mortalidad por todas las causas y por causas naturales es mayor que en la población general.',
  rel=['tb_tlp', 'toc_bip', 'tb_induc', 'monitorizacion_tb', 'suicidio_tb'], grp='residuo')
E('genero', [491])
E('hvulest', [492])

# ------------------------------------------------------------------ 9. poblaciones
E('tb_mayor', [505, 506])

# ------------------------------------------------------------------ 10. biología
E('hered_bip', [515, 516, 517, 521, 522, 529])
N('gwas_tb', [519, 523, 534, 537, 541, 561],
  'Genómica del trastorno bipolar: estudios de asociación del genoma completo', 'GWAS del TB',
  'fac', 'eti', 'gen', 1, 'neurobio',
  'Los estudios de asociación del genoma completo han pasado de un locus a casi trescientos con muestras crecientes y multiancestrales. La arquitectura es poligénica: muchas variantes comunes de efecto pequeño, con aportación menor de variantes raras y de variaciones en el número de copias. Las puntuaciones poligénicas explican una fracción pequeña del riesgo individual.',
  rel=['hered_bip', 'genes_tb', 'genet_compartida', 'subtipos_genetica'], grp='genetica')
N('genes_tb', [524, 526, 527, 531, 533, 538, 539, 540, 542, 543],
  'Genes y vías candidatos en el trastorno bipolar', 'Genes candidatos del TB',
  'fac', 'eti', 'gen', 3, 'neurobio',
  'De la era del ligamiento y los genes candidatos (BDNF, transportador de serotonina), con resultados no replicados, a los genes señalados por el GWAS: CACNA1C y ANK3, los canales iónicos y variantes raras de efecto grande como AKAP11. Los modelos en el ratón y el embudo del locus a la variante funcional buscan los mecanismos.',
  rel=['gwas_tb', 'clock_genes', 'hered_bip'], grp='genetica')
N('genet_compartida', [518, 520, 530, 532, 536, 544, 545, 546, 552, 553, 554],
  'Genética compartida del trastorno bipolar con otros trastornos', 'Genética compartida',
  'fac', 'eti', 'gen', 2, 'neurobio',
  'El trastorno bipolar comparte buena parte de su carga genética con la esquizofrenia y, en menor medida, con la depresión mayor, el TDAH y el consumo de sustancias; los estudios familiares suecos y los de correlación genética lo confirman. La psicosis estructura el espectro genético, y la genética separa el trastorno bipolar de la depresión mayor pese al solapamiento.',
  rel=['gwas_tb', 'continuo_ampliado', 'hered_bip', 'subtipos_genetica'], grp='genetica')
N('subtipos_genetica', [535, 547, 548, 549, 550, 551, 555, 556, 557, 558, 559],
  'Genética de los subtipos y de los cursos del trastorno bipolar', 'Genética de los subtipos',
  'fac', 'eti', 'gen', 2, 'neurobio',
  'El bipolar I tiene más carga genética compartida con la esquizofrenia y el bipolar II con la depresión mayor; la psicosis maníaca y la depresiva difieren en su carga. Las puntuaciones poligénicas se asocian con subfenotipos, con la comorbilidad con TDAH y con trayectorias de curso, y la genética de los diagnósticos actuales difiere de la de los antiguos.',
  rel=['genet_compartida', 'gwas_tb', 'tb1', 'tb2'], grp='genetica')
E('clock_genes', [525])
N('neuroimagen_tb', [562, 563, 564, 565, 566, 567],
  'Neuroimagen del trastorno bipolar', 'Neuroimagen del TB',
  'fac', 'eti', 'cir', 2, 'neurobio',
  'Hallazgos de neuroimagen estructural y funcional: aumento de los ventrículos y de los surcos en los metaanálisis clásicos, redes frontolímbicas en la manía, diferencias de sustancia blanca (anisotropía fraccional) entre la depresión bipolar y la unipolar, y alteraciones de la señalización intracelular. Los efectos son pequeños y no sirven para el diagnóstico individual.',
  rel=['biomark_bip', 'neuroprog_bip', 'genet_compartida'])
N('farmacogen_litio', [575, 576, 577, 578, 579, 580, 581, 582, 583, 584],
  'Genética de la respuesta al litio', 'Genética de la respuesta al litio',
  'fac', 'eti', 'gen', 3, 'neurobio',
  'La respuesta al litio tiene un componente familiar. En el consorcio ConLiGen, una mayor carga poligénica de esquizofrenia, depresión o TDAH se asocia a peor respuesta, y las puntuaciones de respuesta y las vías biológicas propuestas explican una fracción modesta. La respuesta difiere entre el bipolar I y el II.',
  rel=['lm_bip', 'gwas_tb', 'hered_bip'], grp='litio')

# ------------------------------------------------------------------ 11. evidencia y guías
E('interv_fam', [609, 610, 611, 614])
E('ipsrt', [612, 613])
E('fototer', [615, 616])
E('guias_comparadas_tb', [618, 622, 623, 624, 625, 626, 627, 630, 631, 632, 633, 634])
E('canmat_isbd_2018', [628, 629])
N('estabilizador_concepto', [620, 659, 785],
  'Concepto de eutimizante (estabilizador del ánimo)', 'Concepto de eutimizante',
  'tx', 'ter', 'est', 1, 'clinical',
  'Definición de lo que es un estabilizador del ánimo: eficacia en la fase aguda y en la prevención de al menos un polo sin empeorar el otro (criterio de Ghaemi), o en las dos fases y los dos polos (criterio estricto). Solo el litio cumple de forma consistente el criterio amplio; la lamotrigina previene sobre todo la depresión, y los anticonvulsivos no forman una clase homogénea.',
  rel=['lm_bip', 'lamotrig', 'vpa_bip', 'carbamaz', 'mantenimiento_tb'], grp='mant')

# ------------------------------------------------------------------ 12. eficacia por fase
N('tx_mania_aguda', [639, 640, 641, 642],
  'Tratamiento de la manía aguda: eficacia comparada', 'Tratamiento de la manía',
  'tx', 'ter', 'ap', 1, 'clinical',
  'Los antipsicóticos y los eutimizantes (litio, valproato, carbamazepina) son superiores al placebo en la manía aguda, con tamaños del efecto moderados y números necesarios a tratar de un solo dígito. Los metaanálisis en red sitúan al haloperidol, la risperidona y la olanzapina entre los más eficaces, con diferencias de tolerabilidad.',
  rel=['tx_mania_mixta', 'lm_bip', 'vpa_bip', 'olanzapina', 'risperidona', 'aripiprazol', 'quetiapina'], grp='fase')
E('dep_bip_tx', [643, 644, 645, 646, 647, 648, 649, 671])
N('mantenimiento_tb', [650, 651, 652, 653, 654, 655, 656],
  'Tratamiento de mantenimiento del trastorno bipolar', 'Mantenimiento del TB',
  'tx', 'ter', 'est', 1, 'clinical',
  'Prevención de recaídas tras el episodio agudo. Los fármacos difieren en el polo que previenen: el litio previene la manía y, en menor medida, la depresión; la lamotrigina, sobre todo la depresión; los antipsicóticos, sobre todo la manía, con la quetiapina como excepción. El índice de polaridad resume esta asimetría, y la elección se ajusta a la polaridad predominante.',
  rel=['lm_bip', 'lamotrig', 'quetiapina', 'poldom', 'estabilizador_concepto', 'recurrencia_bip'], grp='mant')

# ------------------------------------------------------------------ 13. exposición y seguridad
N('mecanismos_antibip', [663, 664],
  'Mecanismos de acción de los fármacos antibipolares', 'Mecanismos antibipolares',
  'mec', 'eti', 'nq', 2, 'neurobio',
  'Perfiles receptoriales y dianas intracelulares de los tratamientos del trastorno bipolar: antagonismo D2 y 5-HT2A, inhibición de GSK-3 y de la inositol-monofosfatasa por el litio, bloqueo de canales de sodio por los anticonvulsivos. El modelo de Kato (2022) integra estos mecanismos con la fisiopatología.',
  rel=['dopamina_bip', 'lm_bip', 'dep_bip_tx'])
N('monitorizacion_tb', [665, 666, 667, 668, 669, 670, 672, 673, 674],
  'Exposición, monitorización y seguridad de los fármacos antibipolares', 'Monitorización y seguridad',
  'tx', 'ter', 'est', 1, 'clinical',
  'Lo que hay que vigilar con cada fármaco: ocupación D2 y tiempo hasta la dosis de referencia, interacciones que cambian la exposición, controles analíticos (litemia, función renal y tiroidea, perfil metabólico), alertas de seguridad, carga motora y metabólica comparada. Los metaanálisis en red de 2024 ordenan los antipsicóticos por su efecto en el peso y el metabolismo.',
  rel=['lm_bip', 'litio_renal_tiroid', 'comorb_tb', 'vpa_bip', 'carbamaz'], grp='mant')
N('adherencia_tb', [675],
  'Adherencia al tratamiento en el trastorno bipolar', 'Adherencia en el TB',
  'tx', 'ter', 'soc', 2, 'clinical',
  'La falta de adherencia es frecuente, sobre todo con el litio, y se asocia a recaídas, ingresos y suicidio. Sus causas incluyen los efectos adversos, la falta de conciencia de enfermedad, las creencias sobre la medicación y el consumo de sustancias.',
  rel=['lai_tb', 'interv_fam', 'insight', 'lm_bip'])
N('lai_tb', [676],
  'Antipsicóticos inyectables de liberación prolongada en el trastorno bipolar', 'Inyectables de liberación prolongada',
  'tx', 'ter', 'ap', 2, 'clinical',
  'Los antipsicóticos de liberación prolongada (risperidona, aripiprazol, paliperidona) previenen sobre todo las recaídas maníacas y son una opción cuando la adherencia oral es mala. Los metaanálisis de 2016 a 2026 y las revisiones de expertos precisan su lugar en el mantenimiento.',
  rel=['adherencia_tb', 'risperidona', 'aripiprazol', 'mantenimiento_tb'])

# ------------------------------------------------------------------ 14. monografías: apartados en los nodos de cada fármaco
E('asenapina', [685, 686])
E('lm_bip', [687, 688, 689, 690, 691, 692, 693, 694, 695, 696])
E('litio_renal_tiroid', [697])
E('vpa_bip', R(698, 701))
E('carbamaz', R(702, 705))
E('olanzapina', R(706, 709))
E('lurasidona', R(710, 713))
E('aripiprazol', R(714, 717))
E('risperidona', R(718, 721))
E('venlafaxina', R(722, 725))
E('lamotrig', R(726, 729))
E('quetiapina', R(730, 733))
E('oxcarbazepina', R(734, 737))
E('ziprasidona', R(738, 741))
E('clozapina', R(742, 745))
E('brexpiprazol', R(746, 749))
E('cariprazina', R(750, 754))
E('lumateperona', [755])
E('dxm_bupropion', [756])
E('isrs', R(757, 760))
E('bupropion', R(761, 764))
E('clonidina', R(765, 768))
N('tamoxifeno_mania', R(769, 772),
  'Tamoxifeno y la inhibición de la proteína cinasa C en la manía', 'Tamoxifeno en la manía',
  'tx', 'ter', 'otr', 3, 'neurobio',
  'El tamoxifeno, inhibidor de la proteína cinasa C, mostró efecto antimaníaco en ensayos pequeños, en línea con la hipótesis de que el litio y el valproato actúan sobre esta vía. No tiene autorización para esta indicación, y las guías lo consideran experimental.',
  rel=['mecanismos_antibip', 'tx_mania_aguda'])
E('pax_bd', R(773, 776))
N('tiroides_tb', R(777, 780),
  'Hormona tiroidea (T3 y levotiroxina) en el trastorno bipolar', 'Hormona tiroidea en el TB',
  'tx', 'ter', 'otr', 2, 'clinical',
  'Uso de la triyodotironina y de la levotiroxina a dosis suprafisiológicas como tratamiento añadido en la depresión bipolar resistente y en la ciclación rápida. La evidencia procede de ensayos pequeños y de estudios abiertos.',
  rel=['crapid', 'resistencia_tb', 'litio_renal_tiroid'])
N('combinaciones_tb', R(781, 784),
  'Combinaciones de fármacos en el trastorno bipolar', 'Combinaciones en el TB',
  'tx', 'ter', 'est', 2, 'clinical',
  'Las combinaciones de un eutimizante con un antipsicótico son más eficaces que la monoterapia en la manía aguda y en la prevención, a costa de más efectos adversos. Las guías las incluyen entre las opciones de la manía aguda y tras la respuesta insuficiente a la monoterapia, y la polifarmacia es la regla en la práctica.',
  rel=['tx_mania_aguda', 'mantenimiento_tb', 'resistencia_tb'], grp='mant')

# ------------------------------------------------------------------ 16. resistencia y suicidio
N('resistencia_tb', [811, 812, 813, 814, 815, 819],
  'Resistencia al tratamiento en el trastorno bipolar', 'Resistencia en el TB',
  'tx', 'ter', 'est', 2, 'clinical',
  'Definiciones de resistencia en la manía, la depresión y el mantenimiento, con la propuesta del CINP (2020) y sus niveles. Las estrategias incluyen la combinación, la clozapina, la terapia electroconvulsiva, la ketamina y otros fármacos añadidos con evidencia limitada; los ensayos en depresión con dos fracasos previos son escasos.',
  rel=['clozapina', 'tec_dep', 'ketamina', 'esketamina', 'pax_bd', 'combinaciones_tb', 'tiroides_tb'])
E('ketamina', [816])
E('tec_dep', [817])
E('esketamina', [818])
N('suicidio_tb', [823, 824, 825, 826, 832],
  'Suicidio en el trastorno bipolar', 'Suicidio en el TB',
  'con', 'nos', 'bip', 2, 'clinical',
  'El trastorno bipolar es uno de los trastornos con mayor riesgo de suicidio: la mortalidad estandarizada por suicidio multiplica varias veces la de la población general. El riesgo se concentra en las fases depresivas y mixtas, en los primeros años de enfermedad y tras el alta, y requiere una evaluación independiente en cada fase con un plan de seguridad.',
  rel=['ideac_suic', 'antisuic_comp', 'lm_bip', 'cssrs', 'comorb_tb'], grp='residuo', tags=['risk'])
E('antisuic_comp', [827, 828, 829, 830, 831])

# ------------------------------------------------------------------ apartados por fármaco de una lámina común
# La p. 786 reúne ocho fármacos: la lámina entera está en ad_tb_cautela y cada fármaco recibe su parte.
# A(id, página, título, texto con las claves del atlas) -> apartado adicional en un nodo existente.
APARTES = []
def A(i, p, t, x): APARTES.append({'id': i, 'p': p, 't': t, 'x': x})
A('agomelatina', 786, 'Agomelatina en el trastorno bipolar: sin indicación (2007–2016)',
  'Añadida a litio o valpromida, 81 % de respuesta en 21 pacientes en un estudio abierto (P1392). En el ensayo aleatorizado posterior, con 172 pacientes por grupo, no hubo diferencias frente a placebo a 8 ni a 52 semanas (P1391). Su ficha técnica española la autoriza en la depresión mayor y pide precaución en el trastorno bipolar (N79).')
A('moclobemida', 786, 'Moclobemida en la depresión bipolar: sin indicación (2001)',
  'En 156 pacientes durante 8 semanas tuvo la misma eficacia que la imipramina, con menos efectos anticolinérgicos. Se retiraron por síntomas maníacos el 3,7 % con moclobemida y el 11,0 % con imipramina (2 frente a 6 pacientes), diferencia no significativa (P1393). No se comparó con placebo. Su ficha técnica española la autoriza en la depresión mayor (N79).')
A('tianeptina', 786, 'Tianeptina en el trastorno bipolar: sin indicación (2019)',
  'De 161 pacientes tratados en fase abierta, 69 respondedores se aleatorizaron: a las 24 semanas no hubo diferencias en el tiempo hasta un nuevo episodio (P1394). Su ficha técnica española la autoriza en la depresión mayor (N79).')
A('mianserina', 786, 'Mianserina en el trastorno bipolar: viraje sin litio (1977)',
  'En una serie sin control de 13 pacientes mantenidos antes con litio, 6 de 10 presentaron manía en tres meses (P1395). Su ficha técnica española la autoriza en la depresión mayor (N79).')
A('reboxetina', 786, 'Reboxetina en el trastorno bipolar: sin indicación',
  'La lámina no recoge ningún estudio de la reboxetina en el trastorno bipolar. Su ficha técnica española la autoriza en la depresión mayor aguda y en su mantenimiento (N79).')
A('amisulprida', 786, 'Amisulprida en el trastorno bipolar: sin indicación (2005–2022)',
  'En la manía hay dos estudios abiertos: mejoría de la YMRS en 20 pacientes (P1398) y, asociada a valproato, un 72,6 % de respuesta frente al 65,5 % con haloperidol en 123 pacientes aleatorizados (P1396). La forma no racémica 85:15 se probó en 337 pacientes con depresión bipolar I: tamaños del efecto de 0,31 y 0,29, con p 0,054 en el análisis principal, por lo que es una prueba de concepto que pide confirmación (P1397). Su ficha técnica española autoriza la amisulprida en la esquizofrenia (N79).')
A('sulpirida', 786, 'Sulpirida y L-sulpirida en el trastorno bipolar: sin indicación (1989–1993)',
  'En la manía, 8 de 8 pacientes respondieron sin otro antipsicótico, en una serie sin control (P1400). En la depresión bipolar, la L-sulpirida igualó a la amitriptilina en 30 pacientes, sin grupo placebo (P1399). Su ficha técnica española autoriza la sulpirida en la depresión psicótica o resistente, el vértigo y la psicosis (N79).')
A('sertindol', 786, 'Sertindol en el trastorno bipolar: sin indicación',
  'La lámina no recoge ningún estudio del sertindol en el trastorno bipolar. Su ficha técnica española lo autoriza en la esquizofrenia y, por su seguridad cardiovascular, lo reserva para intolerantes al menos a otro antipsicótico (N79).')
A('inflam', 819, 'Antiinflamatorios añadidos en la depresión bipolar (2008–2023)',
  'La hipótesis inflamatoria llevó a probar estos fármacos como coadyuvantes (P1382). Un metaanálisis de 8 ensayos con 312 pacientes dio una diferencia de medias estandarizada de −0,40 (IC 95 %: −0,65 a −0,14) a favor de los antiinflamatorios (P1382), pero en el ensayo mayor, con 266 pacientes, ni la minociclina ni el celecoxib separaron del placebo (P1386). Ninguno tiene indicación en el trastorno bipolar.')

# ------------------------------------------------------------------ recuadros que no se leen bien del PDF
# RUBRO[(página, comienzo del recuadro)] -> encabezado del recuadro.
RUBRO = {(17, 'Defendía ya'): 'Guislain, 1852', (18, 'Sus signos'): 'Kraepelin hacia 1905', (18, 'Los textos'): 'Curso descrito',
         (31, 'Sus signos'): 'Kraepelin hacia 1905', (31, 'Una transmisión'): 'De dónde salen los criterios',
         (73, 'Las fichas'): 'Las fichas, releídas', (73, 'En 1921'): 'El otro lado de la frontera', (73, 'La unidad'): 'Lectura'}
# RECUADROS[página] -> recuadros de la lámina transcritos con sus claves; sustituyen a la lectura automática.
# «pág.» es la página del manual citado, no la del atlas.
RECUADROS = {
 501: [('Propuesta', 'Hablar de trastorno bipolar del adolescente solo tras la pubertad; antes, tratar los síntomas y revisarlos en el tiempo sin fijar el diagnóstico (P1377).'),
       ('Práctica', 'En Medicaid de Kentucky, entre 2012 y 2017, el DMDD pasó del 0,06 al 0,67 %; el TB solo bajó del 0,34 al 0,23 % y el ánimo no especificado, del 1,25 al 0,55 % (P1379). En 2016–2018, el 58,9 % de los jóvenes con DMDD y el 51,0 % de los que tenían TB recibían antipsicóticos; ingresaron el 45,0 y el 33,0 % (P1380, estudio del fabricante).'),
       ('Síntomas', 'En una red transversal de 272 adolescentes con TB o en alto riesgo, la fatiga, el ánimo deprimido y la hiperactividad motora fueron los síntomas más centrales; la labilidad y la irritabilidad unían los dos polos, aunque los índices de puente resultaron inestables (P1378).'),
       ('CIE-11: un subtipo, no un trastorno', 'La revisión preparatoria descartó el DMDD y propuso el negativista desafiante con irritabilidad-ira crónica (P1381).'),
       ('Lectura', 'El DMDD sustituyó a una etiqueta inespecífica sin reducir los antipsicóticos. La historia del DMDD, en la p. 500; la labilidad como predictor, en la p. 420.')],
 502: [('Infancia', 'El manual llama «denominación errónea» al «TB pediátrico» que mezcla niños y adolescentes; la validez en preescolares no está establecida, y trata juntos al niño y a los padres (L30).'),
       ('Adolescencia', 'Diagnóstico discutido antes de la pubertad y, después, provisional, con un umbral más alto que en el adulto y evaluaciones repetidas (L30).'),
       ('Diferencial', 'La episodicidad separa el TB de las personalidades emergentes límite, antisocial y narcisista; en el adulto, tomar la hipomanía por narcisismo o histrionismo es un error frecuente (L30).'),
       ('Una errata del manual', 'La pág. 302 del PDM-3 dice que en el DMDD la irritabilidad es periódica y en el TB, persistente: lo contrario de sus págs. 64, 299 y 553. El atlas sigue estas últimas y el DSM-5.'),
       ('Lectura', 'Aporta lo que los criterios callan: la vivencia y la contratransferencia. La manía como defensa es una hipótesis, no una causa. La cifra de riesgo familiar de 4 a 6 veces va sin fuente en el manual. Datos en las pp. 501 y 511.')],
 786: [('Antidepresivos', 'La agomelatina añadida no se diferenció del placebo a 8 ni a 52 semanas en 344 pacientes (P1391), ni la tianeptina en el mantenimiento de 69 respondedores (P1394). La moclobemida igualó a la imipramina en 156 pacientes (P1393). Con mianserina, 6 de 10 presentaron manía en tres meses (P1395). La reboxetina no tiene estudios en el TB en esta serie.'),
       ('Antipsicóticos', 'La amisulprida cuenta con dos estudios abiertos en la manía (P1398; P1396) y su forma no racémica quedó en p 0,054 en la depresión bipolar I (P1397). La sulpirida se apoya en una serie sin control en la manía (P1400) y en un ensayo de la L-sulpirida frente a amitriptilina (P1399). El sertindol no tiene estudios en el TB en esta serie.'),
       ('Lectura', 'Ningún ensayo con placebo fue positivo; la moclobemida y la L-sulpirida solo se compararon con tricíclicos. ISRS, p. 757; lumateperona, p. 755.')],
 819: [('Metaanálisis', 'Ocho ensayos con 312 pacientes: diferencia de medias estandarizada de −0,40 (−0,65 a −0,14), sin viraje (P1382). En la red de 2023, la N-acetilcisteína superó al placebo (−0,65; −0,99 a −0,31) (P1383).'),
       ('Ensayos', 'La N-acetilcisteína redujo la MADRS 8,05 puntos en el mantenimiento de 75 pacientes (P1384), pero no tuvo efecto en 80 con depresión aguda (P1385). En 266 pacientes, ni la minociclina ni el celecoxib separaron del placebo (P1386).'),
       ('Minociclina con aspirina', 'Ensayo adaptativo de 6 semanas con 95 analizados: respuesta OR 2,93 con las dos frente a doble placebo, con p unilateral de 0,034 (P1387).'),
       ('Pioglitazona', 'Dos ensayos de signo opuesto: mejor que el placebo añadida al litio en 44 pacientes (P1388) y peor, sin alcanzar la significación (p 0,056), en 37 (P1389).'),
       ('Lectura', 'Hipótesis mecanicista con apoyo empírico inconstante: no es una pauta. Ninguno tiene indicación en el TB. Los nutracéuticos en red, en la p. 611; los ensayos con dos fracasos previos, en la p. 814.')],
}
