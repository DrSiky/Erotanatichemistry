// Serie HiTOP (generado por trabajo/figuras_hitop.py; se edita allí).
const KEY = "mat_hitop_evidencia", TITLE = "HiTOP (2): solidez de la evidencia por clase DSM-5, metaanálisis estructural y fiabilidad", CAP = "Cuánto respalda la evidencia cada pieza del modelo: la tabla 1 de Kotov et al. (2021) gradúa, por clase diagnóstica del DSM-5, la evidencia estructural y la de validación; el metaanálisis de Ringwald, Forbes y Wright (2021) comprueba la estructura con 120.596 participantes; y la última tabla compara la fiabilidad de las categorías DSM con la de las dimensiones, con las cifras fechadas de los tres artículos de validez y utilidad.", LIM = "Esquema docente a partir de los artículos citados, fechado a 12 de diciembre de 2026. Los superespectros de disfunción emocional, psicosis y externalizante son hipotéticos y no forman parte formal del modelo según Kotov et al. (2021); el espectro somatomorfo y el subfactor de manía son provisionales. HiTOP no contiene los diagnósticos DSM: modela sus signos y síntomas, y la correspondencia con las categorías es orientativa. No es una guía diagnóstica ni de tratamiento.";
const REFS = ["Kotov R, Krueger RF, Watson D, et al. (2021). The Hierarchical Taxonomy of Psychopathology (HiTOP): a quantitative nosology based on consensus of evidence. Annu Rev Clin Psychol 17:83–108 · PMID 33577350", "Ringwald WR, Forbes MK, Wright AGC (2023; en línea 2021). Meta-analysis of structural evidence for the Hierarchical Taxonomy of Psychopathology (HiTOP) model. Psychol Med 53(2):533–546 · doi:10.1017/S0033291721001902 · PMID 33988108", "Kotov R, Jonas KG, Carpenter WT, et al. (2020). Validity and utility of Hierarchical Taxonomy of Psychopathology (HiTOP): I. Psychosis superspectrum. World Psychiatry 19(2):151–172 · doi:10.1002/wps.20730 · PMID 32394571", "Krueger RF, Hobbs KA, Conway CC, et al.; HiTOP Utility Workgroup (2021). Validity and utility of Hierarchical Taxonomy of Psychopathology (HiTOP): II. Externalizing superspectrum. World Psychiatry 20(2):171–193 · doi:10.1002/wps.20844 · PMID 34002506", "Watson D, Levin-Aspenson HF, Waszczuk MA, et al.; HiTOP Utility Workgroup (2022). Validity and utility of Hierarchical Taxonomy of Psychopathology (HiTOP): III. Emotional dysfunction superspectrum. World Psychiatry 21(1):26–54 · doi:10.1002/wps.20943 · PMID 35015357"];
module.exports = {
  key: KEY,
  meta: { title: TITLE, kind: "mat", cap: CAP, refs: REFS, nodes: ["hitop_tp", "p_factor", "pleiotropia"], serie: { id: 'hitop', t: "HiTOP: jerarquía y superespectros", i: 1 } },
  draw(Fig) {
    const W = 2300, X = 50, IW = W - 2 * X;
    const F = new Fig({ key: KEY, title: TITLE, w: W, desc: CAP.slice(0, 220) });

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
    F.footer('Fuentes: Kotov et al. (2021), tabla 1; Ringwald, Forbes y Wright (2021); Kotov et al. (2020); Krueger et al. (2021); Watson et al. (2022). Esquema docente.');
    return F;
  }
};
