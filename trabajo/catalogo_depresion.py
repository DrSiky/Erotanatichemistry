# Catálogo página → concepto de «El espectro depresivo mayor» (paginación del 23-dic-2026).
# E: ficha existente que se completa. N: concepto que faltaba. Los nodos son temas; nunca capítulos ni monografías.
CAT = []
def E(id, pages, rel=()): CAT.append({'id': id, 'pages': pages, 'rel': list(rel), 'new': None})
def N(id, pages, n, ab, k, vw, sp, ring, trad, ev, desc, rel=(), grp=None, tags=None, al=None):
    CAT.append({'id': id, 'pages': pages, 'rel': list(rel), 'new': dict(n=n, ab=ab, k=k, vw=vw, sp=sp, ring=ring, trad=trad, ev=ev, desc=desc, grp=grp, tags=tags, al=al)})

# --- la categoría
E('ep_depmay', [6, 7]); E('ddm', [8, 9, 88]); E('dduelo', [10]); E('endog', [12]); E('hamd_madrs', [16])
N('dm_heterogeneidad', [5, 15, 17, 71], 'Heterogeneidad de la depresión mayor', 'Heterogeneidad de la DM', 'con', 'nos', 'dep', 3, 'clinical', 'obs',
  'Problema nosológico central de la categoría: una sola etiqueta reúne cuadros muy distintos. La regla de cinco síntomas entre nueve admite 227 combinaciones, y 170 de ellas se observaron en 1.566 pacientes ambulatorios (⟦Zimmerman 2015⟧). '
  'Contados síntoma a síntoma, 3.703 participantes de STAR*D presentaban 1.030 perfiles, y el más común reunía al 1,8 % (⟦Fried y Nesse 2015a⟧). Los métodos estadísticos no lo han resuelto: en 34 análisis de variables latentes, '
  '62 de las 71 diferencias entre clases seguían la gravedad, sin subtipos sintomáticos estables (⟦van Loo 2012⟧). La diversidad depende en parte del grano con que se cuente, de modo que el número de perfiles no prueba por sí solo que existan varias enfermedades.',
  ['ddm', 'ep_depmay', 'emel', 'eatip', 'endog'], al=['heterogeneidad diagnóstica de la depresión', 'perfiles sintomáticos de la depresión'])
N('dep_neurotica', [13], 'Depresión neurótica o reactiva', 'Dep. neurótica', 'con', 'nos', 'dep', 5, 'classic', 'hist',
  'Concepto anterior al DSM-III que reunía depresiones tenidas por leves, crónicas, comprensibles o ligadas al carácter, definido sobre todo por oposición a la forma endógena. En el seguimiento de cien pacientes con depresión «neurótica», «reactiva» o «situacional», '
  'a los tres o cuatro años 40 tenían un trastorno afectivo primario, 38 otro trastorno psiquiátrico, 10 una enfermedad médica y 12 ningún diagnóstico; dieciocho eran bipolares, catorce de ellos de tipo II (⟦Akiskal 1978⟧). '
  'No se comportó, por tanto, como una entidad única. Su recuperación se discute: Ghaemi propone criterios para cuadros crónicos y ansiosos con ánimo reactivo (⟦Ghaemi 2008⟧), y Kessing no halla en el curso apoyo para volver a ese sistema (⟦Kessing 2004⟧).',
  ['endog', 'ddp', 'ddm'], al=['depresión reactiva', 'depresión situacional', 'neurosis depresiva'])
# --- las formas
E('emel', [19, 20, 22, 23]); E('hha_dep', [21]); E('dpsic', [25, 26, 27, 28, 29]); E('ddp', [31, 32, 33, 34], ['cbasp'])
N('cbasp', [35], 'Sistema de psicoterapia de análisis cognitivo-conductual (CBASP)', 'CBASP', 'tx', 'ter', '3g', 2, 'clinical', 'ecr',
  'Psicoterapia que McCullough diseñó para la depresión crónica. Trabaja sobre las consecuencias que la propia conducta tiene en los demás y usa la relación con el terapeuta como material (⟦Furukawa 2018⟧). Con datos individuales de tres ensayos y 1.036 pacientes, '
  'la combinación con fármaco superó a cada tratamiento por separado (⟦Furukawa 2018⟧). La ventaja sobre la psicoterapia de apoyo a corto plazo (⟦Schramm 2017⟧) se había perdido a los dos años (⟦Schramm 2019⟧), y añadirla a quien no había remitido con el fármaco '
  'no aumentó la remisión (⟦Kocsis 2009⟧). El mayor beneficio en personas con trauma o negligencia tempranos procede de análisis posteriores a los ensayos (⟦Nemeroff 2003⟧, ⟦Goerigk 2024⟧).',
  ['ddp', 'psicoter_dep', 'maltrato_inf'], al=['Cognitive Behavioral Analysis System of Psychotherapy', 'terapia de McCullough'])
E('danx', [37]); E('eatip', [38]); E('inmunometab_dep', [39]); E('dsm2', [40]); E('tx_depmixta', [41])
# --- los bordes
E('sub', [43, 45])
N('desmoraliz', [46], 'Desmoralización', 'Desmoralización', 'sin', 'nos', 'dep', 3, 'clinical', 'meta',
  'Incapacidad persistente de afrontar, con impotencia y pérdida de sentido, descrita por Jerome Frank. La define la incompetencia percibida, y a la depresión la anhedonia (⟦Clarke 2002⟧). En la enfermedad avanzada es relevante en el 13 a 18 % de las personas y '
  'crece con los síntomas físicos mal controlados, el aislamiento y el paro (⟦Robinson 2015⟧). La CIE-11 la recoge solo como síntoma (⟦OMS 2026⟧, p. 560), y los instrumentos que la miden usan definiciones distintas (⟦Tecuta 2015⟧). '
  'Se solapa con la depresión mayor sin coincidir con ella, y debe separarse también del trastorno de adaptación y del cuadro mixto de ansiedad y depresión.',
  ['tAdapt', 'ddm', 'sub', 'duelo'], al=['síndrome de desmoralización'])
E('duelo', [47])
# --- los contextos
E('genero_sm', [49]); E('pmdd', [50]); E('dpp', [51, 53]); E('dep_embarazo', [52]); E('perimenop', [54])
E('dep_inf', [56, 57]); E('dvascular', [59]); E('dep_tardia_dem', [60]); E('dep_tardia', [61])
E('dep_med', [63, 64]); E('inflam', [65, 66]); E('dep_induc', [67]); E('alcohol', [68], ['dep_induc']); E('chemsex_s', [69])
# --- las dimensiones
E('anhed', [72]); E('inhib', [73]); E('dcog', [74]); E('insomnio_riesgo', [75]); E('sad', [76])
N('dep_vivida', [77], 'La experiencia vivida de la depresión', 'Experiencia depresiva', 'mod', 'eti', 'fen', 2, 'phenom', 'fen',
  'Lectura fenomenológica que entiende el síntoma desde la vida en que aparece. Quienes han estado deprimidos describen un cuerpo pesado, un yo preso y un tiempo detenido. Stanghellini propone identificar en cada persona la estructura vulnerable y los valores que la sostienen, '
  'y distingue varias figuras: la melancólica, que se sobrecarga de tareas y enferma de culpa; la del rendimiento, en la que predominan el agotamiento y la quiebra del proyecto; la de la intensidad, que vive la distancia como abandono y se deprime en forma de vacío; '
  'y la neurótica, crónica y menos llamativa (⟦Stanghellini 2023⟧). Son prototipos descriptivos para orientar la comprensión, y no subtipos validados por el curso ni por la respuesta al tratamiento.',
  ['emel', 'fuchs_cuerpo', 'dep_neurotica', 'dm_heterogeneidad'], al=['fenomenología de la depresión', 'prototipos depresivos de Stanghellini'])
# --- causas y curso
E('hered_dep', [79]); E('gen_candidatos', [80]); E('gwas_pgc', [81]); E('stres_vital', [82]); E('maltrato_inf', [83]); E('monoamin', [84])
N('neuroimagen_dep', [85, 86], 'Neuroimagen y biotipos de la depresión', 'Neuroimagen de la DM', 'fac', 'eti', 'cir', 2, 'neurobio', 'obs',
  'Búsqueda en la imagen cerebral de marcadores y subgrupos de la depresión mayor. En la mayor comparación con varias técnicas en los mismos pacientes, ninguna medida explicó más del 1,7 % de la variación entre enfermos y sanos (⟦Winter 2022⟧), y combinar técnicas '
  'o separar por edad, sexo, tratamiento o remisión no mejoró la clasificación individual (⟦Winter 2024⟧). Los cuatro biotipos por conectividad propuestos en 2017 (⟦Drysdale 2017⟧) no se sostuvieron en una réplica con otra muestra (⟦Dinga 2019⟧). Un trabajo de 2024 partió de una teoría previa y de una puntuación por circuito '
  'en cada persona, y describió seis grupos (⟦Tozzi 2024⟧). No se ha ensayado si elegir el tratamiento según el biotipo mejora el resultado.',
  ['neuroimagen_tb', 'maltrato_inf', 'dm_heterogeneidad'], al=['biotipos depresivos', 'resonancia magnética en la depresión mayor'])
N('curso_dm', [44, 89, 90, 92, 95], 'Curso, recurrencia y cronicidad de la depresión mayor', 'Curso de la DM', 'con', 'nos', 'dep', 2, 'clinical', 'obs',
  'La mediana del episodio en la población general fue de 3 meses en el primer estudio holandés y de 6 en el segundo (⟦Spijker 2002⟧, ⟦ten Have 2017⟧), y casi un 20 % seguía enfermo a los dos años (⟦Spijker 2002⟧). La recurrencia depende de dónde se reúna a los pacientes: '
  'el 85 % que citan los manuales procede de hospitales universitarios, y en la población general es la mitad o menos (⟦Hardeveld 2010⟧, ⟦Hardeveld 2013⟧). En una cohorte de Baltimore seguida veintitrés años, cerca de la mitad de los 92 primeros episodios no se repitió (⟦Eaton 2008⟧). '
  'En las cohortes hospitalarias el riesgo crece con cada episodio (⟦Kessing 1998⟧, ⟦Solomon 2000⟧), y los síntomas residuales anuncian la recaída: 76 % frente a 25 % (⟦Paykel 1995⟧). Falta aclarar si el episodio daña o si los más vulnerables acumulan episodios.',
  ['ddm', 'ddp', 'fatdep', 'curso_tb', 'conv_bip', 'ad_mantenimiento'], grp='curso', al=['pronóstico de la depresión mayor', 'recurrencia depresiva', 'cronicidad depresiva'])
E('fatdep', [91]); E('conv_bip', [93])
N('suicidio_dm', [94], 'Suicidio en la depresión mayor', 'Suicidio en la DM', 'con', 'nos', 'dep', 2, 'clinical', 'meta',
  'El riesgo de suicidio a lo largo de la vida crece con la intensidad de la atención que se necesitó: va del 2 % en pacientes ambulatorios y mixtos al 9 % en los ingresados por riesgo suicida (⟦Bostwick 2000⟧). El 15 % clásico procede de contar qué parte de los fallecidos había muerto por suicidio, '
  'en vez de qué parte de los enfermos. En el registro danés, tras el primer contacto con psiquiatría, el riesgo absoluto en la depresión unipolar fue del 6,67 % en hombres y del 3,77 % en mujeres, frente al 0,72 % y al 0,26 % de la población (⟦Nordentoft 2011⟧). '
  'El intento previo es el factor de riesgo más fuerte en la revisión sistemática (⟦Hawton 2013⟧).',
  ['ddm', 'suicidio_tb', 'anhed', 'ad_suic_edad', 'curso_dm'], tags=['risk'], al=['riesgo suicida en la depresión unipolar'])
# --- tratamiento
N('ad_eficacia', [97, 98, 99, 100, 101, 102], 'Eficacia de los antidepresivos: magnitud, sesgo y relevancia', 'Eficacia de los AD', 'con', 'ter', 'ad', 2, 'clinical', 'meta',
  'Los veintiún antidepresivos comparados en el mayor metaanálisis en red superan al placebo en la depresión mayor aguda del adulto, con una diferencia media de 0,30 desviaciones estándar (⟦Cipriani 2018⟧), unos dos puntos en la escala de Hamilton. Otro grupo rehízo el análisis, halló 1,97 puntos '
  'y consideró muy baja la certeza (⟦Munkholm 2019⟧). La bibliografía había exagerado el efecto un 32 % de media por la publicación selectiva (⟦Turner 2008⟧); en los informes posteriores la publicación transparente de los ensayos negativos subió del 11 al 47 % (⟦Turner 2022⟧). '
  'La ventaja media la produce una minoría: en 73.388 personas, alrededor del 15 % obtuvo una mejoría grande que no habría tenido con placebo, y el efecto aumenta poco con la gravedad inicial (⟦Stone 2022⟧). Si dos puntos de diferencia media son relevantes para el paciente sigue en discusión (⟦Hengartner 2022⟧, ⟦Hieronymus 2016⟧).',
  ['isrs', 'hamd_madrs', 'dep_eleccion_tto', 'drt'], al=['sesgo de publicación de los antidepresivos', 'eficacia frente a placebo de los antidepresivos'])
E('drt', [103])
N('ad_mantenimiento', [104, 106], 'Mantenimiento y retirada planificada del antidepresivo', 'Mantenimiento con AD', 'con', 'ter', 'ad', 2, 'clinical', 'meta',
  'En quien ha respondido, continuar el antidepresivo reduce las recaídas aproximadamente a la mitad, y la ventaja parece durar hasta 36 meses, aunque casi todos los ensayos terminan al año (⟦Geddes 2003⟧). En ANTLER, con personas que se sentían capaces de dejarlo, recayó el 39 % de quienes siguieron, '
  'y el 44 % de quienes lo dejaron no recayó en un año (⟦Lewis 2021⟧). La interpretación tiene un límite: los síntomas de retirada pueden confundirse con una recaída. Para dejarlo, el descenso en más de cuatro semanas con apoyo psicológico iguala a la continuación en las estimaciones, con números '
  'necesarios a tratar de 5,4 y 5,3 (⟦Zaccoletti 2026⟧).',
  ['discont_ad', 'fatdep', 'curso_dm', 'mbct', 'isrs'], al=['prevención de recaídas con antidepresivos', 'deprescripción de antidepresivos'])
E('discont_ad', [105])
N('ad_suic_edad', [58], 'Antidepresivos y conducta suicida según la edad', 'AD y suicidio por edad', 'con', 'ter', 'ad', 3, 'clinical', 'meta',
  'En los ensayos, el antidepresivo aumentó las ideas y conductas suicidas de los más jóvenes y las redujo en los mayores, con el cruce en torno a los veinticinco años (⟦Stone 2009⟧). En menores con depresión mayor, los ISRS dieron un riesgo relativo de 1,66 (IC 95 %: 1,02 a 2,68), sin ningún suicidio en los 24 ensayos (⟦Hammad 2006⟧). '
  'Un metaanálisis posterior cifró la diferencia absoluta en un 0,7 %, un caso por cada 143 tratados frente a uno que responde por cada 10 (⟦Bridge 2007⟧). Los suicidios consumados fueron demasiado pocos para compararlos.',
  ['dep_inf', 'isrs', 'suicidio_dm', 'dep_tardia'], tags=['risk', 'child'], al=['advertencia de recuadro de los antidepresivos', 'ideación suicida emergente con antidepresivos'])
N('dep_eleccion_tto', [108, 109, 110], 'Elección inicial del tratamiento en la depresión mayor', 'Elección inicial en DM', 'con', 'ter', 'ad', 1, 'clinical', 'guia',
  'La elección inicial depende más de la gravedad, el riesgo y la preferencia que del nombre del fármaco. En la guía CANMAT, la depresión leve empieza por psicoterapia, la moderada admite psicoterapia o fármaco y la grave combina los dos (⟦Lam 2024⟧). Los especificadores melancólico y atípico no tienen un fármaco recomendado (⟦Lam 2024⟧). '
  'Con eficacias parecidas, deciden los efectos adversos: los antidepresivos difieren en el peso, la presión arterial y la frecuencia cardíaca (⟦Pillinger 2025⟧), y el bupropión es el más favorable para el peso (⟦Petimar 2024⟧). Las formas psicótica, crónica, mixta, puerperal, estacional y el duelo prolongado cuentan con ensayos propios.',
  ['isrs', 'psicoter_dep', 'ad_eficacia', 'potenciacion_dep', 'ddm'], al=['primera línea en la depresión mayor', 'tolerabilidad comparada de los antidepresivos'])
E('tca_dep', [111, 112]); E('maois', [113]); E('mirtazapina', [114]); E('trazodona', [115]); E('vortioxetina', [116]); E('agomelatina', [117]); E('duloxetina', [118]); E('esketamina', [119])
N('psicoter_dep', [120], 'Psicoterapias de la depresión: eficacia comparada', 'Psicoterapias en DM', 'con', 'ter', 'tcc', 2, 'clinical', 'meta',
  'Casi todas las psicoterapias estructuradas mejoran la depresión en grado parecido y superan al cuidado habitual; la diferencia más firme entre ellas es frente al apoyo no directivo. La terapia cognitivo-conductual aporta dos de cada tres ensayos y supera a la pastilla de placebo con una razón de 1,89 (IC 95 %: 1,20 a 2,94), '
  'y solo tres de cada diez ensayos tenían bajo riesgo de sesgo (⟦Cuijpers 2021⟧). Fármaco y psicoterapia juntos responden mejor que cualquiera por separado (⟦Cuijpers 2020b⟧).',
  ['tcc_dep', 'ipt_dep', 'mbct', 'cbasp', 'dep_eleccion_tto'], al=['metaanálisis en red de psicoterapias', 'combinación de fármaco y psicoterapia'])
N('potenciacion_dep', [121, 122], 'Cambio y potenciación tras un primer antidepresivo', 'Potenciación en DM', 'con', 'ter', 'ad', 2, 'clinical', 'meta',
  'Decisión ante la falta de respuesta al primer antidepresivo. La guía CANMAT concluye que cambiar no supera a continuar y que añadir otro tratamiento supera a cambiar (⟦Lam 2024⟧). El efecto medio de los antipsicóticos añadidos es pequeño, de 0,11 a 0,28 desviaciones (⟦Bai 2025⟧). '
  'Tres ensayos compararon tratamientos activos: la esketamina logró más remisiones que la quetiapina a las ocho semanas (⟦Reif 2023⟧); la quetiapina alivió más los síntomas a lo largo de un año que el litio (⟦Cleare 2025⟧), y en el mayor añadir aripiprazol mejoró el bienestar más que cambiar a bupropión (⟦Lenze 2023⟧). '
  'Los tres fueron abiertos, lo que limita la comparación.',
  ['drt', 'esketamina', 'quetiapina', 'aripiprazol', 'dep_eleccion_tto'], al=['aumentación antidepresiva', 'ESCAPE-TRD', 'estudio LQD', 'OPTIMUM'])
E('psilocib', [123])

# --- remisiones que solo tienen sentido dentro del libro: (página, texto original, texto en la ficha)
OMITIR = {(93, 'Más en el otro atlas'), (94, 'Otras láminas'), (121, 'Monografías'), (122, 'El litio, en otro sitio'), (76, 'Criterios y picos del año'),
          (86, '¿Y frente al bipolar?'), (51, 'Si hay bipolaridad'), (56, 'La bipolaridad'), (66, 'En la depresión bipolar'), (60, 'Demencia y manía'), (69, 'Psicosis y abstinencia')}
CAMBIO = [
 (14, ' La propuesta se expone en el Atlas clínico-geométrico y se desarrolla en el capítulo 4.', ''),
 (17, ' entre melancólica y atípica que recogen los capítulos 4 y 7.', ' entre melancólica y atípica.'),
 (18, ', y esa comparación queda para el capítulo 15.', '.'),
 (22, ' El Atlas clínico-geométrico recoge esa defensa en las pp. 15 y 16.', ''),
 (40, ' Umbrales y bipolaridad: Atlas, pp. 160 y 164–166.', ''),
 (44, ' (Atlas, p. 349).', '.'),
 (53, 'ningún ensayo de la figura', 'ninguno de esos ensayos'),
 (74, ': Atlas clínico-geométrico, p. 358.', '.'),
 (77, ' Es la figura clásica de Tellenbach: Atlas clínico-geométrico, p. 62.', ' Es la figura clásica de Tellenbach.'),
 (79, '; Atlas clínico-geométrico, p. 536). La del bipolar está en su p. 516.', ').'),
 (48, 'síntomas subumbral.', 'síntomas subumbrales.'),
 (83, 'de este capítulo', 'de los revisados en la obra'),
 (84, ' (capítulo 15).', '.'),
 (87, 'Si las formas de los capítulos 4 a 10 tienen', 'Si las formas clínicas de la depresión tienen'),
]
# --- datos que la lámina da al pie de su figura y que se entienden sin ella
DATO = {
 9: 'La repetición de episodios no complicados no elevó la recurrencia de forma significativa: 3,7 % con varios episodios y 3,0 % con uno solo.',
 21: 'Al separar ingresados y ambulatorios, la melancolía dejó de asociarse a la no supresión.',
 27: 'La ventaja de la combinación se vio desde la octava semana. El 45,2 % abandonó el estudio antes de terminar, y ganaron peso el 65,0 % de los jóvenes y el 45,1 % de los mayores (⟦Meyers 2009⟧).',
 29: 'En cinco ensayos reunidos, el número necesario a tratar fue de 7 con nivel alto de mifepristona y de 48 con nivel bajo (⟦Block 2018⟧). Es un análisis vinculado al fabricante, y los pacientes no se sortearon entre niveles.',
 35: 'En REVAMP se añadió psicoterapia a quien no había remitido con doce semanas de fármaco, y remitió el 15 % del conjunto. En los dos años siguientes, el 62,8 % volvió a tener un episodio, sin diferencias entre los grupos (⟦Yasinski 2026⟧).',
 40: 'La definición de Koukopoulos exige depresión mayor con al menos dos de tres: agitación motora, agitación psíquica o tensión interior intensa, y pensamiento acelerado o agolpado (⟦Koukopoulos 1999⟧).',
 46: 'Siete de cada diez personas desmoralizadas no tenían depresión mayor.',
 47: 'La terapia dirigida al duelo superó al placebo (RR 1,51; IC 95 %: 1,16 a 1,95). El citalopram no se distinguió del placebo en el duelo ni lo mejoró al sumarse a la terapia, pero alivió más los síntomas depresivos.',
 75: 'La diferencia del ensayo mayor no fue significativa. Aun así, mejorar el sueño en la sexta semana anticipó la remisión de la depresión en el grupo tratado.',
 76: 'El tratamiento preventivo redujo la recaída con un RR de 0,56 (IC 95 %: 0,44 a 0,72). Aumentan las cefaleas, el insomnio y las náuseas (⟦Gartlehner 2019⟧).',
 79: 'Los dos efectos se sumaron: el hijo adoptado con un padre biológico y otro adoptivo deprimidos acumuló ambos riesgos. El registro solo cuenta la depresión tratada.',
 88: 'Tres de cada cuatro personas con depresión alguna vez en la vida (72,1 %) tuvieron además otro trastorno, y la depresión rara vez fue el primero (⟦Kessler 2003⟧).',
 104: 'Los dos factores de riesgo de recaída mejor probados son los síntomas residuales y el maltrato infantil (⟦Lam 2024⟧).',
}
