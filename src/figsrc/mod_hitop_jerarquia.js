// Serie HiTOP (generado por trabajo/figuras_hitop.py; se edita allí).
const KEY = "mod_hitop_jerarquia", TITLE = "HiTOP (1): la jerarquía, del factor p a los síntomas, y dónde caen los diagnósticos DSM", CAP = "Jerarquía del modelo HiTOP según Kotov et al. (2017) y su actualización de 2021: del factor p y los tres superespectros hipotéticos a los seis espectros, los subfactores, los síndromes empíricos, los componentes y los síntomas. Las flechas van de lo general a lo específico; la discontinua marca la doble filiación provisional de la manía. Debajo, dónde caen los síntomas de los diagnósticos DSM, con enlace a sus fichas. HiTOP no contiene los diagnósticos DSM: reorganiza sus signos y síntomas según cómo covarían.", LIM = "Esquema docente a partir de los artículos citados, fechado a 12 de diciembre de 2026. Los superespectros de disfunción emocional, psicosis y externalizante son hipotéticos y no forman parte formal del modelo según Kotov et al. (2021); el espectro somatomorfo y el subfactor de manía son provisionales. HiTOP no contiene los diagnósticos DSM: modela sus signos y síntomas, y la correspondencia con las categorías es orientativa. No es una guía diagnóstica ni de tratamiento.";
const REFS = ["Kotov R, Krueger RF, Watson D, et al. (2017). The Hierarchical Taxonomy of Psychopathology (HiTOP): a dimensional alternative to traditional nosologies. J Abnorm Psychol 126(4):454–477 · doi:10.1037/abn0000258 · PMID 28333488", "Kotov R, Krueger RF, Watson D, et al. (2021). The Hierarchical Taxonomy of Psychopathology (HiTOP): a quantitative nosology based on consensus of evidence. Annu Rev Clin Psychol 17:83–108 · PMID 33577350", "Kotov R, Krueger RF, Watson D (2018). A paradigm shift in psychiatric classification: the Hierarchical Taxonomy Of Psychopathology (HiTOP). World Psychiatry 17(1):24–25 · doi:10.1002/wps.20478 · PMID 29352543", "Kotov R, Jonas KG, Carpenter WT, et al. (2020). Validity and utility of Hierarchical Taxonomy of Psychopathology (HiTOP): I. Psychosis superspectrum. World Psychiatry 19(2):151–172 · doi:10.1002/wps.20730 · PMID 32394571", "Krueger RF, Hobbs KA, Conway CC, et al.; HiTOP Utility Workgroup (2021). Validity and utility of Hierarchical Taxonomy of Psychopathology (HiTOP): II. Externalizing superspectrum. World Psychiatry 20(2):171–193 · doi:10.1002/wps.20844 · PMID 34002506", "Watson D, Levin-Aspenson HF, Waszczuk MA, et al.; HiTOP Utility Workgroup (2022). Validity and utility of Hierarchical Taxonomy of Psychopathology (HiTOP): III. Emotional dysfunction superspectrum. World Psychiatry 21(1):26–54 · doi:10.1002/wps.20943 · PMID 35015357"];
module.exports = {
  key: KEY,
  meta: { title: TITLE, kind: "mod", cap: CAP, refs: REFS, nodes: ["p_factor", "hitop_tp", "hitop_anx", "desinhib", "esqtclin", "pid5_lpfs", "rdoc", "smoller_estructura"], serie: { id: 'hitop', t: "HiTOP: jerarquía y superespectros", i: 0 } },
  draw(Fig) {
    const W = 2300, X = 50, IW = W - 2 * X;
    const F = new Fig({ key: KEY, title: TITLE, w: W, desc: CAP.slice(0, 220) });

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
    F.footer('Fuentes: Kotov et al. (2017; 2021), figura 1 y texto; Kotov, Krueger y Watson (2018). Esquema docente.');
    return F;
  }
};
