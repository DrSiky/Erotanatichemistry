#!/usr/bin/env python3
"""Serie de láminas HiTOP (galería): jerarquía, evidencia y tres superespectros.
Uso: python3 trabajo/figuras_hitop.py && for k in mod_hitop_jerarquia mat_hitop_evidencia mat_hitop_psicosis mat_hitop_externalizante mat_hitop_emocional; do node tools/fig.js $k; done
Fuentes: artículos originales (PMID comprobados en PubMed el 12-12-2026)."""
import json, os
R = os.path.join(os.path.dirname(__file__), '..', 'src', 'figsrc')
K17 = 'Kotov R, Krueger RF, Watson D, et al. (2017). The Hierarchical Taxonomy of Psychopathology (HiTOP): a dimensional alternative to traditional nosologies. J Abnorm Psychol 126(4):454–477 · doi:10.1037/abn0000258 · PMID 28333488'
K18 = 'Kotov R, Krueger RF, Watson D (2018). A paradigm shift in psychiatric classification: the Hierarchical Taxonomy Of Psychopathology (HiTOP). World Psychiatry 17(1):24–25 · doi:10.1002/wps.20478 · PMID 29352543'
K20 = 'Kotov R, Jonas KG, Carpenter WT, et al. (2020). Validity and utility of Hierarchical Taxonomy of Psychopathology (HiTOP): I. Psychosis superspectrum. World Psychiatry 19(2):151–172 · doi:10.1002/wps.20730 · PMID 32394571'
K21 = 'Kotov R, Krueger RF, Watson D, et al. (2021). The Hierarchical Taxonomy of Psychopathology (HiTOP): a quantitative nosology based on consensus of evidence. Annu Rev Clin Psychol 17:83–108 · PMID 33577350'
KR21 = 'Krueger RF, Hobbs KA, Conway CC, et al.; HiTOP Utility Workgroup (2021). Validity and utility of Hierarchical Taxonomy of Psychopathology (HiTOP): II. Externalizing superspectrum. World Psychiatry 20(2):171–193 · doi:10.1002/wps.20844 · PMID 34002506'
W22 = 'Watson D, Levin-Aspenson HF, Waszczuk MA, et al.; HiTOP Utility Workgroup (2022). Validity and utility of Hierarchical Taxonomy of Psychopathology (HiTOP): III. Emotional dysfunction superspectrum. World Psychiatry 21(1):26–54 · doi:10.1002/wps.20943 · PMID 35015357'
RW23 = 'Ringwald WR, Forbes MK, Wright AGC (2023; en línea 2021). Meta-analysis of structural evidence for the Hierarchical Taxonomy of Psychopathology (HiTOP) model. Psychol Med 53(2):533–546 · doi:10.1017/S0033291721001902 · PMID 33988108'
J24 = 'Jonas KG, Cannon TD, Docherty AR, et al. (2024). Psychosis superspectrum I: nosology, etiology, and lifespan development. Mol Psychiatry 29(4):1005–1019 · doi:10.1038/s41380-023-02388-2 · PMID 38200290'
K24 = 'Kotov R, Carpenter WT, Cicero DC, et al. (2024). Psychosis superspectrum II: neurobiology, treatment, and implications. Mol Psychiatry 29(5):1293–1309 · doi:10.1038/s41380-024-02410-1 · PMID 38351173'
SERIE = 'HiTOP: jerarquía y superespectros'
LIM = ('Esquema docente a partir de los artículos citados, fechado a 12 de diciembre de 2026. Los superespectros de disfunción emocional, psicosis y externalizante son '
       'hipotéticos y no forman parte formal del modelo según Kotov et al. (2021); el espectro somatomorfo y el subfactor de manía son provisionales. HiTOP no contiene los '
       'diagnósticos DSM: modela sus signos y síntomas, y la correspondencia con las categorías es orientativa. No es una guía diagnóstica ni de tratamiento.')
J = lambda o: json.dumps(o, ensure_ascii=False)

def module(key, kind, i, title, cap, refs, nodes, body):
    return (f'// Serie HiTOP (generado por trabajo/figuras_hitop.py; se edita allí).\n'
            f'const KEY = {J(key)}, TITLE = {J(title)}, CAP = {J(cap)}, LIM = {J(LIM)};\nconst REFS = {J(refs)};\n'
            f'module.exports = {{\n  key: KEY,\n  meta: {{ title: TITLE, kind: {J(kind)}, cap: CAP, refs: REFS, nodes: {J(nodes)}, serie: {{ id: \'hitop\', t: {J(SERIE)}, i: {i} }} }},\n'
            f'  draw(Fig) {{\n    const W = 2300, X = 50, IW = W - 2 * X;\n    const F = new Fig({{ key: KEY, title: TITLE, w: W, desc: CAP.slice(0, 220) }});\n{body}\n'
            f'    return F;\n  }}\n}};\n')

# ------------------------------------------------------------ 1. jerarquía
body1 = r'''
    let y = F.band(100, 'Del factor p a los síntomas: los niveles del modelo', { n: 1 }) + 26;
    // rejilla de 11 columnas: cada subfactor bajo su espectro, cada espectro bajo su superespectro
    const G = 16, U = (IW - 10 * G) / 11, cx = c => X + c * (U + G), span = (a, b) => ({ x: cx(a), w: cx(b) - cx(a) + U });
    const V = (a, b) => { const A = typeof a === 'string' ? F.boxes[a] : a, B = typeof b === 'string' ? F.boxes[b] : b; const fa = Math.min(0.95, Math.max(0.05, (B.x + B.w / 2 - A.x) / A.w)); F.arrow(A, B, { from: 'b', to: 't', fa }); };
    const p = F.box('p', { x: 850, y, w: 600, type: 'head', fs: 22, node: 'p_factor', title: 'Factor p (superespectro general)', text: 'Lo común a toda la psicopatología' });
    y = p.y + p.h + 70;
    const ss = [['ed', 'Disfunción emocional', 'Hipotético · internalizante y somatomorfo', 'hitop_anx', 0, 5], ['ps', 'Psicosis', 'Hipotético · pensamiento y desapego', 'esqtclin', 6, 7], ['ex', 'Externalizante', 'Hipotético · desinhibido y antagonista', 'desinhib', 8, 10]]
      .map(([id, t, x, n, a, b]) => F.box(id, Object.assign(span(a, b), { y, type: 'mec', fs: 19, node: n, title: t, text: x })));
    const sh = Math.max(...ss.map(b => b.h)); ss.forEach(b => { b.h = sh; V(p, b); }); F._grow(y + sh);
    y += sh + 70;
    const half = (U + G) / 2;
    const SP = [['so', 'Somatomorfo (provisional)', 'ed', 'somat_sint', cx(0), U], ['in', 'Internalizante', 'ed', 'hitop_anx', cx(1), cx(5) - cx(1) + U], ['td', 'Trastorno del pensamiento', 'ps', 'esqtclin', cx(6), U], ['de', 'Desapego', 'ps', 'tp_esquizoide', cx(7), U],
      ['di', 'Externalizante desinhibido', 'ex', 'desinhib', cx(8), cx(9) + half - G - cx(8)], ['an', 'Externalizante antagonista', 'ex', 'tpnarc', cx(9) + half, cx(10) + U - cx(9) - half]];
    const sp = SP.map(([id, t, par, n, x, w]) => { const b = F.box(id, { x, y, w, type: 'dx', fs: 17, node: n, title: t, text: '' }); V(par, b); return b; });
    const ph = Math.max(...sp.map(b => b.h)); sp.forEach(b => b.h = ph); F._grow(y + ph);
    y += ph + 70;
    const SF = [['sx', 'Problemas sexuales', 'in', null, 1], ['ea', 'Patología alimentaria', 'in', 'anor', 2], ['fe', 'Miedo', 'in', 'panic', 3], ['ds', 'Malestar', 'in', 'ddm', 4], ['ma', 'Manía (provisional)', 'in', 'tb1', 5], ['su', 'Abuso de sustancias', 'di', 'alcohol', 8], ['ab', 'Conducta antisocial', 'di', 'tpanti', 9.5]];
    const sf = SF.map(([id, t, par, n, c]) => { const b = F.box(id, { x: X + c * (U + G), y, w: U, type: 'info', fs: 16, node: n || undefined, title: t, text: '' }); V(par, b); if (id === 'ab') V('an', b); return b; });
    const fh = Math.max(...sf.map(b => b.h)); sf.forEach(b => b.h = fh); F._grow(y + fh);
    const nt = F.box('nt', { x: cx(6), y, w: cx(7) - cx(6) + U, type: 'info', fs: 15, align: 'left', title: 'Doble filiación', text: 'La manía se vincula también al trastorno del pensamiento (provisional).' });
    y += Math.max(fh, nt.h) + 40;
    const lv = F.table({ x: X, y, fs: 17, cols: [{ w: 330, label: 'Nivel' }, { w: IW - 330, label: 'Qué contiene (Kotov et al., 2017 y 2021)' }], rows: [
      [{ t: 'Superespectros', bold: true }, 'El factor p y tres agrupaciones hipotéticas de espectros: disfunción emocional, psicosis y externalizante (Kotov et al., 2020; 2021).'],
      [{ t: 'Espectros', bold: true }, 'Seis incluidos hasta ahora: internalizante, somatomorfo (provisional), trastorno del pensamiento, desapego, externalizante desinhibido y externalizante antagonista.'],
      [{ t: 'Subfactores', bold: true }, 'Agrupaciones de síndromes dentro de un espectro: miedo, malestar, patología alimentaria, problemas sexuales, manía (provisional, también ligada al trastorno del pensamiento), abuso de sustancias y conducta antisocial (compartida por los dos externalizantes).'],
      [{ t: 'Síndromes empíricos', bold: true }, 'Agrupaciones dimensionales de componentes muy relacionados (por ejemplo, ansiedad social); no coinciden necesariamente con los trastornos tradicionales.'],
      [{ t: 'Componentes y rasgos', bold: true }, 'Más de cien dimensiones de síntomas y rasgos desadaptativos propuestas (por ejemplo, ansiedad de actuación, inseguridad por separación).'],
      [{ t: 'Signos y síntomas', bold: true }, 'Los mismos que describen el DSM y la CIE, y otros, reorganizados según su covariación. Las dimensiones son descriptivas y agnósticas respecto a la causa.']] });
    y = lv.y + 34;
    y = F.band(y, 'Dónde caen los diagnósticos DSM (aproximación, no equivalencia)', { n: 2 }) + 20;
    const L = (t, n) => ({ t, node: n });
    const dsm = F.table({ x: X, y, fs: 17, cols: [{ w: 430, label: 'Espectro (subfactor)' }, { w: IW - 430, label: 'Diagnósticos DSM cuyos síntomas recoge (figura 1 de Kotov et al., 2021)' }], rows: [
      ['Somatomorfo', L('Trastorno de síntomas somáticos; ansiedad por enfermedad (hipocondría)', 'somat_sint')],
      ['Internalizante · miedo', L('Agorafobia, TOC, pánico, fobia social, fobia específica', 'agora')],
      ['Internalizante · malestar', L('TLP, distimia, TAG, depresión mayor, TEPT', 'ddm')],
      ['Internalizante · alimentaria', L('Anorexia, bulimia, trastorno por atracón', 'anor')],
      ['Internalizante · manía', L('Trastorno bipolar I y II (también vinculado al trastorno del pensamiento)', 'tb1')],
      ['Trastorno del pensamiento', L('Espectro de la esquizofrenia, trastornos del ánimo con psicosis, TP paranoide y esquizotípico', 'esq')],
      ['Desapego', L('TP evitativo, dependiente y esquizoide; el histriónico se relaciona en sentido inverso', 'tpev')],
      ['Externalizante desinhibido', L('Trastornos por consumo de sustancias, TDAH, TP antisocial, trastorno de conducta, explosivo intermitente, negativista desafiante', 'tdah')],
      ['Externalizante antagonista', L('TP límite, histriónico, narcisista y paranoide; TP antisocial (conducta antisocial compartida)', 'tlp')]] });
    y = dsm.y + 30;
    F.box('lim', { x: X, y, w: IW, type: 'lim', fs: 17, align: 'left', title: 'Límites', text: LIM });
    F.footer('Fuentes: Kotov et al. (2017; 2021), figura 1 y texto; Kotov, Krueger y Watson (2018). Esquema docente.');'''
cap1 = ('Jerarquía del modelo HiTOP según Kotov et al. (2017) y su actualización de 2021: del factor p y los tres superespectros hipotéticos a los seis espectros, '
        'los subfactores, los síndromes empíricos, los componentes y los síntomas. Las flechas van de lo general a lo específico; la discontinua marca la doble filiación '
        'provisional de la manía. Debajo, dónde caen los síntomas de los diagnósticos DSM, con enlace a sus fichas. HiTOP no contiene los diagnósticos DSM: '
        'reorganiza sus signos y síntomas según cómo covarían.')
# ------------------------------------------------------------ 2. evidencia y fiabilidad
body2 = r'''
    let y = F.band(100, 'Solidez de la evidencia por clase diagnóstica del DSM-5', { n: 1 }) + 20;
    const t1 = F.table({ x: X, y, fs: 16, cols: [{ w: 520, label: 'Clase DSM-5' }, { w: 640, label: 'Espectro HiTOP (subfactor)' }, { w: 520, label: 'Evidencia estructural' }, { w: IW - 1680, label: 'Validación' }], rows: [
      [{ t: 'Relacionados con sustancias', node: 'alcohol' }, 'Desinhibido (abuso de sustancias)', 'Sólida', 'Sólida'],
      [{ t: 'Disruptivos, del control de impulsos y de conducta', node: 'tcond' }, 'Desinhibido (conducta antisocial)', 'Sólida; cleptomanía y piromanía sin estudiar', 'Sólida'],
      [{ t: 'Depresivos', node: 'ddm' }, 'Internalizante (malestar)', 'Sólida', 'Sólida'],
      [{ t: 'Ansiedad', node: 'tag' }, 'Internalizante (TAG en malestar; el resto en miedo)', 'Sólida', 'Sólida'],
      [{ t: 'Personalidad', node: 'hitop_tp' }, 'Varios espectros', 'Sólida; limitada para el TP obsesivo-compulsivo', 'Variable, de sólida a nula'],
      [{ t: 'Espectro de la esquizofrenia', node: 'esq' }, 'Trastorno del pensamiento', 'Sólida', 'Sólida'],
      [{ t: 'Bipolar y relacionados', node: 'tb1' }, 'Internalizante y trastorno del pensamiento (provisional)', 'Moderada', 'Moderada'],
      ['Disfunciones sexuales', 'Internalizante (problemas sexuales)', 'Moderada', 'Limitada'],
      [{ t: 'Trauma y estrés', node: 'ptsd' }, 'Internalizante (malestar)', 'Sólida (solo TEPT)', 'Moderada (solo TEPT)'],
      [{ t: 'Obsesivo-compulsivos y relacionados', node: 'toc_dsm' }, 'Internalizante', 'Moderada (solo TOC)', 'Limitada (solo TOC)'],
      [{ t: 'Conducta alimentaria', node: 'anor' }, 'Internalizante (alimentaria)', 'Moderada; los de la ingesta, sin estudiar', 'Limitada'],
      [{ t: 'Síntomas somáticos', node: 'somat_sint' }, 'Somatomorfo (provisional)', 'Limitada', 'Limitada'],
      [{ t: 'Neurodesarrollo', node: 'tdah' }, 'TDAH en desinhibido (conducta antisocial); el resto, desconocido', 'Moderada para TDAH; limitada para el resto', 'Sólida'],
      [{ t: 'Sueño-vigilia', node: 'insomnio_riesgo' }, 'Insomnio en internalizante (malestar); el resto, desconocido', 'Sólida (solo insomnio)', 'Limitada (solo insomnio)'],
      ['Neurocognitivos', 'Desconocido', 'Ninguna', 'Sólida'],
      ['Disociativos', 'Desconocido', 'Limitada', 'Limitada'],
      ['Eliminación, disforia de género, parafilias', 'Desconocido', 'Ninguna', 'Ninguna']] });
    y = t1.y + 14;
    const nt = F.box('nt', { x: X, y, w: IW, type: 'info', fs: 16, align: 'left', title: 'Cómo se gradúa', text: 'Sólida: muchos estudios con resultados coherentes. Moderada: varios coherentes o muchos discrepantes. Limitada: pocos estudios. Ninguna: sin estudios (tabla 1 de Kotov et al., 2021).' });
    y = nt.y + nt.h + 34;
    y = F.band(y, 'Comprobación metaanalítica de la estructura', { n: 2 }) + 24;
    const m1 = F.box('m1', { x: X, y, w: 1080, type: 'act', fs: 18, align: 'left', node: 'hitop_tp', title: 'Ringwald, Forbes y Wright (2021): 35 estudios, 120.596 participantes, 23 diagnósticos DSM', text: 'Cinco dimensiones transdiagnósticas ajustan bien los diagnósticos (CFI 0,92; RMSEA 0,07; SRMR 0,03). La mayoría de los diagnósticos cargan más de |0,30| en el factor esperado, y los coeficientes de congruencia entre niveles muestran una jerarquía coherente con HiTOP.' });
    const m2 = F.box('m2', { x: X + 1120, y, w: IW - 1120, type: 'info', fs: 18, align: 'left', title: 'Lo que el metaanálisis pide a la investigación', text: 'Usar rasgos, síntomas estrechos y medidas dimensionales en lugar de diagnósticos DSM; evaluar un abanico más amplio de constructos; estudiar más las patologías poco estudiadas.' });
    const mh = Math.max(m1.h, m2.h); m1.h = m2.h = mh; F._grow(y + mh);
    y += mh + 34;
    y = F.band(y, 'Fiabilidad: categorías DSM frente a dimensiones', { n: 3 }) + 20;
    const t3 = F.table({ x: X, y, fs: 16, cols: [{ w: 560, label: 'Medida' }, { w: 360, label: 'Valor' }, { w: IW - 920, label: 'Fuente y contexto' }], rows: [
      [{ t: 'Esquizofrenia', node: 'esq' }, 'kappa 0,46', 'Ensayos de campo del DSM-5 (Kotov et al., 2020)'],
      [{ t: 'Trastorno esquizoafectivo', node: 'teasqb' }, 'kappa 0,50', 'Ídem'],
      [{ t: 'Trastorno bipolar I', node: 'tb1' }, 'kappa 0,56', 'Ídem'],
      [{ t: 'Depresión mayor', node: 'ddm' }, 'kappa 0,28', 'Ídem (Watson et al., 2022)'],
      [{ t: 'TAG', node: 'tag' }, 'kappa 0,20', 'Ídem'],
      [{ t: 'TEPT', node: 'ptsd' }, 'kappa 0,67', 'Ídem'],
      [{ t: 'TP antisocial', node: 'tpanti' }, 'kappa 0,21', 'Fiabilidad cuestionable (Krueger et al., 2021)'],
      ['Síntomas positivos, ítem dimensional de 5 puntos', '0,65', 'Mismo ensayo de campo (Kotov et al., 2020)'],
      ['Psicoticismo y desapego, estabilidad a 2 semanas', '0,88 y 0,89', 'Frente a 0,44–0,63 de los TP esquizotípico, esquizoide, paranoide y evitativo (Kotov et al., 2020)'],
      ['Dominio externalizante, fiabilidad metaanalítica de medidas continuas', '0,77', 'Krueger et al. (2021)']] });
    y = t3.y + 30;
    F.box('lim', { x: X, y, w: IW, type: 'lim', fs: 17, align: 'left', title: 'Límites', text: LIM + ' Los kappa proceden de ensayos de campo con diseño exigente; la CIE-11 publicó cifras más altas con un diseño menos estricto.' });
    F.footer('Fuentes: Kotov et al. (2021), tabla 1; Ringwald, Forbes y Wright (2021); Kotov et al. (2020); Krueger et al. (2021); Watson et al. (2022). Esquema docente.');'''
cap2 = ('Cuánto respalda la evidencia cada pieza del modelo: la tabla 1 de Kotov et al. (2021) gradúa, por clase diagnóstica del DSM-5, la evidencia estructural y la de validación; '
        'el metaanálisis de Ringwald, Forbes y Wright (2021) comprueba la estructura con 120.596 participantes; y la última tabla compara la fiabilidad de las categorías DSM '
        'con la de las dimensiones, con las cifras fechadas de los tres artículos de validez y utilidad.')
# ------------------------------------------------------------ superespectros
def ss_body(sec_title, spectra, rows, util, dsm, foot):
    sp = J(spectra); rw = J(rows); ut = J(util); ds = J(dsm)
    return f'''
    let y = F.band(100, {J(sec_title)}, {{ n: 1 }}) + 24;
    const SP = {sp};
    const sw = (IW - 30 * (SP.length - 1)) / SP.length;
    const bs = SP.map((s, i) => F.box('s' + i, {{ x: X + i * (sw + 30), y, w: sw, type: 'dx', fs: 18, node: s[2], title: s[0], text: s[1] }}));
    const bh = Math.max(...bs.map(b => b.h)); bs.forEach(b => b.h = bh); F._grow(y + bh);
    y += bh + 34;
    y = F.band(y, 'Validadores: qué comparten y qué los distingue', {{ n: 2 }}) + 20;
    const t = F.table({{ x: X, y, fs: 17, cols: [{{ w: 360, label: 'Validador' }}, {{ w: IW - 360, label: 'Hallazgo (con su fuente y año)' }}], rows: {rw}.map(r => [{{ t: r[0], bold: true }}, r[1]]) }});
    y = t.y + 34;
    y = F.band(y, 'Utilidad frente a las categorías', {{ n: 3 }}) + 20;
    const U = {ut};
    const uw = (IW - 30 * (U.length - 1)) / U.length;
    const ub = U.map((u, i) => F.box('u' + i, {{ x: X + i * (uw + 30), y, w: uw, type: 'act', fs: 18, title: u[0], text: u[1] }}));
    const uh = Math.max(...ub.map(b => b.h)); ub.forEach(b => b.h = uh); F._grow(y + uh);
    y += uh + 34;
    y = F.band(y, 'Diagnósticos DSM cuyos síntomas reúne', {{ n: 4 }}) + 20;
    const D = {ds};
    const half = Math.ceil(D.length / 2), cw = (IW - 30) / 2;
    const mk = L => L.map(([a, n]) => [{{ t: a, node: n }}]);
    const d1 = F.table({{ x: X, y, fs: 17, cols: [{{ w: cw, label: 'Ficha (enlace)' }}], rows: mk(D.slice(0, half)) }});
    const d2 = F.table({{ x: X + cw + 30, y, fs: 17, cols: [{{ w: cw, label: 'Ficha (enlace)' }}], rows: mk(D.slice(half)) }});
    y = Math.max(d1.y, d2.y) + 30;
    F.box('lim', {{ x: X, y, w: IW, type: 'lim', fs: 17, align: 'left', title: 'Límites', text: LIM }});
    F.footer({J(foot)});'''

ps = ss_body('Superespectro de psicosis: dos espectros y dominios auxiliares',
  [['Trastorno del pensamiento (psicoticismo)', 'Del juicio de realidad normal al rasgo desadaptativo de psicoticismo y a las alucinaciones y los delirios.', 'esqtclin'],
   ['Desapego', 'De la introversión al desapego desadaptativo y al afecto aplanado y la abulia.', 'tp_esquizoide'],
   ['Dominios auxiliares', 'Déficit cognitivo y deterioro funcional completan el perfil (Jonas et al., 2024; Kotov et al., 2024). Catorce componentes estrechos dentro de los dos espectros.', 'esq']],
  [['Genética', 'El psicoticismo y el desapego medidos directamente son heredables; el superespectro, muy heredable: el 73 % de su varianza es genética (Kotov et al., 2020). La estructura de espectros y componentes reproduce la estructura genética de la psicosis (Jonas et al., 2024).'],
   ['Ambiente', 'Urbanicidad, condición de migrante o minoría étnica, adversidad infantil y consumo de cannabis se asocian de forma distinta al psicoticismo y al desapego (Jonas et al., 2024).'],
   ['Curso', 'Los componentes son relativamente estables; los cambios del psicoticismo predicen el inicio, y los del desapego y la cognición definen el curso posterior (Jonas et al., 2024).'],
   ['Neurobiología', 'Patrones de alteración neural parecidos en la psicopatología del superespectro (Kotov et al., 2024).'],
   ['Tratamiento', 'El espectro del trastorno del pensamiento responde de forma común a los antipsicóticos (Kotov et al., 2020); unos tratamientos actúan sobre el psicoticismo, otros sobre el desapego y otros sobre una subdimensión (Kotov et al., 2024).'],
   ['Pendiente', 'Si la manía y la disociación pertenecen al trastorno del pensamiento (Kotov et al., 2020); estudios con pacientes con psicosis franca sobre la utilidad clínica (Kotov et al., 2024).']],
  [['Fiabilidad', 'Más de un 50 % de mejora frente al DSM (Kotov et al., 2020); estabilidad a 2 semanas de 0,81–0,89 y a 17 meses de 0,62–0,74.'],
   ['Fiabilidad, poder explicativo y pronóstico', 'Aproximadamente el doble que los sistemas tradicionales (Kotov et al., 2024).'],
   ['Clínicos', 'Lo consideran más útil que los diagnósticos tradicionales (Kotov et al., 2020; 2024).']],
  [['Esquizofrenia', 'esq'], ['Esquizotipia clínica', 'esqtclin'], ['TP esquizotípico', 'esqtpersonalidad'], ['TP paranoide', 'tparano'], ['TP esquizoide', 'tp_esquizoide'], ['TP evitativo', 'tpev'], ['TP dependiente', 'tpdep'], ['Trastorno esquizoafectivo', 'teasqb'], ['Trastorno delirante', 'tdelirant'], ['Trastorno bipolar I (con psicosis)', 'tb1']],
  'Fuentes: Kotov et al. (2020); Jonas et al. (2024); Kotov et al. (2024). Esquema docente.')
cap3 = ('Superespectro de psicosis de HiTOP (Kotov et al., 2020; Jonas et al., 2024; Kotov et al., 2024): los espectros de trastorno del pensamiento y de desapego, con sus dominios auxiliares; '
        'los validadores genéticos, ambientales, de curso, neurobiológicos y terapéuticos; la utilidad frente a las categorías, con cifras fechadas; y los diagnósticos DSM cuyos síntomas reúne.')
ex = ss_body('Superespectro externalizante: desinhibido y antagonista',
  [['Externalizante desinhibido', 'Del control normal de impulsos a la desinhibición desadaptativa y al policonsumo; incluye el abuso de sustancias y, compartida, la conducta antisocial.', 'desinhib'],
   ['Externalizante antagonista', 'De la autoafirmación normal al antagonismo desadaptativo y a la patología de la personalidad del grupo B.', 'tpnarc']],
  [['Genética', 'Un factor genético común, muy heredable (alrededor del 80 %), recoge problemas de conducta infantiles, conducta antisocial adulta, descontrol e impulsividad (Krueger et al., 2021). Trastorno de conducta: heredabilidad moderada (en torno al 50 %).'],
   ['Genética molecular', 'Las puntuaciones poligénicas explican poco: un GWAS de alrededor de un millón de participantes explicó cerca del 2,5 % de la varianza del consumo de alcohol (Krueger et al., 2021).'],
   ['Personalidad del grupo B', 'Heredabilidad de moderada a alta; un factor genético común explica su covarianza, y un segundo factor, la del TP antisocial y el límite (Krueger et al., 2021).'],
   ['Ambiente, antecedentes, cognición y neurobiología', 'Factores de riesgo ambientales, antecedentes infantiles, alteraciones cognitivas y neurales; unos correlatos son propios de cada espectro y otros comunes a todo el superespectro (Krueger et al., 2021).'],
   ['Tratamiento', 'En menores de 8 años, el síntoma externalizante general fue el que más respondió al tratamiento psicosocial, seguido de la oposición (Krueger et al., 2021).']],
  [['Fiabilidad', 'Fiabilidad metaanalítica de 0,77 para las medidas continuas del dominio externalizante, frente a un kappa de 0,21 del TP antisocial (Krueger et al., 2021).'],
   ['Utilidad', 'Mejor utilidad, fiabilidad, capacidad explicativa y aplicabilidad clínica que las categorías tradicionales (Krueger et al., 2021).']],
  [['Trastorno por consumo de alcohol', 'alcohol'], ['TDAH', 'tdah'], ['TP antisocial / psicopatía', 'tpanti'], ['Trastorno de conducta', 'tcond'], ['Trastorno explosivo intermitente', 'tei'], ['Trastorno negativista desafiante', 'tnd'], ['TP límite', 'tlp'], ['TP histriónico', 'hist'], ['TP narcisista', 'tpnarc'], ['TP paranoide', 'tparano']],
  'Fuente: Krueger et al. (2021). Esquema docente.')
cap4 = ('Superespectro externalizante de HiTOP según Krueger et al. (2021): espectros desinhibido y antagonista, validadores genéticos y clínicos con cifras fechadas, '
        'utilidad frente a las categorías y diagnósticos DSM cuyos síntomas reúne (sustancias y personalidad del grupo B, sobre todo).')
em = ss_body('Superespectro de disfunción emocional: internalizante y somatomorfo',
  [['Internalizante', 'Subfactores de malestar, miedo, patología alimentaria, problemas sexuales y manía (provisional).', 'hitop_anx'],
   ['Somatomorfo (provisional)', 'Malestar general, dolor, síntomas neurológicos (incluida la conversión) y ansiedad somática; el lugar de la ansiedad por la salud está por aclarar (Watson et al., 2022).', 'somat_sint'],
   ['Afecto negativo y neuroticismo', 'Las dimensiones del superespectro se ligan ampliamente a las diferencias individuales en afecto negativo o neuroticismo (Watson et al., 2022).', 'tripartito']],
  [['Genética', 'El dominio internalizante es moderadamente heredable y comparte influencias genéticas; una parte importante de la genética de los síntomas somatomorfos es independiente de la internalizante (Watson et al., 2022).'],
   ['Ambiente, cognición y neurobiología', 'Factores de riesgo ambientales, dificultades cognitivas y afectivas, sustratos neurales y biomarcadores compartidos; unos correlatos son propios de cada espectro y otros comunes (Watson et al., 2022).'],
   ['Antecedentes', 'Antecedentes temperamentales infantiles comunes (Watson et al., 2022).'],
   ['Somatización', 'El afecto negativo se asocia a sobrecomunicación de quejas de salud, síntomas sin explicación médica, ansiedad por la salud y somatización (Watson et al., 2022).'],
   ['Tratamiento', 'La TCC beneficia a varios trastornos internalizantes; la TCC transdiagnóstica de la ansiedad no difirió según el diagnóstico, y el Protocolo Unificado se diseñó para los trastornos internalizantes concurrentes (Watson et al., 2022).']],
  [['Fiabilidad', 'Ensayos de campo del DSM-5: kappa de 0,20 (TAG) y 0,28 (depresión mayor) a 0,61 (síntomas somáticos complejos) y 0,67 (TEPT); la evaluación dimensional mejora la fiabilidad (Watson et al., 2022).'],
   ['Poder explicativo', 'Las dimensiones explicaron el doble de varianza del deterioro funcional y de la prescripción de antidepresivos, seis veces más del deterioro por patología alimentaria y el doble de los resultados a 6–12 meses (Watson et al., 2022).']],
  [['Depresión mayor', 'ddm'], ['Distimia', 'ddp'], ['TAG', 'tag'], ['TEPT', 'ptsd'], ['Pánico', 'panic'], ['Agorafobia', 'agora'], ['Fobia social', 'fobia_soc'], ['Fobia específica', 'fobia_esp'], ['TOC', 'toc_dsm'], ['Anorexia', 'anor'], ['Bulimia', 'bul'], ['Trastorno bipolar I', 'tb1'], ['Trastorno bipolar II', 'tb2'], ['Síntomas somáticos', 'somat_sint'], ['Ansiedad por enfermedad', 'iad'], ['TP límite', 'tlp']],
  'Fuente: Watson et al. (2022). Esquema docente.')
cap5 = ('Superespectro de disfunción emocional de HiTOP según Watson et al. (2022): espectros internalizante y somatomorfo, anclados en el afecto negativo; validadores, '
        'utilidad frente a las categorías con cifras fechadas y diagnósticos DSM cuyos síntomas reúne, incluido el trastorno bipolar a través del subfactor provisional de manía.')
MODS = [
 ('mod_hitop_jerarquia', 'mod', 0, 'HiTOP (1): la jerarquía, del factor p a los síntomas, y dónde caen los diagnósticos DSM', cap1, [K17, K21, K18, K20, KR21, W22], ['p_factor', 'hitop_tp', 'hitop_anx', 'desinhib', 'esqtclin', 'pid5_lpfs', 'rdoc', 'smoller_estructura'], body1),
 ('mat_hitop_evidencia', 'mat', 1, 'HiTOP (2): solidez de la evidencia por clase DSM-5, metaanálisis estructural y fiabilidad', cap2, [K21, RW23, K20, KR21, W22], ['hitop_tp', 'p_factor', 'pleiotropia'], body2),
 ('mat_hitop_psicosis', 'mat', 2, 'HiTOP (3): superespectro de psicosis, trastorno del pensamiento y desapego', cap3, [K20, J24, K24, K21], ['esqtclin', 'hitop_tp', 'meehl', 'cbipesq'], ps),
 ('mat_hitop_externalizante', 'mat', 3, 'HiTOP (4): superespectro externalizante, desinhibido y antagonista', cap4, [KR21, K21], ['desinhib', 'hitop_tp', 'tpb'], ex),
 ('mat_hitop_emocional', 'mat', 4, 'HiTOP (5): superespectro de disfunción emocional, internalizante y somatomorfo', cap5, [W22, K21], ['hitop_anx', 'tripartito', 'prot_unif', 'hitop_tp'], em)]
for key, kind, i, title, cap, refs, nodes, body in MODS:
    open(os.path.join(R, key + '.js'), 'w', encoding='utf8').write(module(key, kind, i, title, cap, refs, nodes, body))
print(' '.join(m[0] for m in MODS))
