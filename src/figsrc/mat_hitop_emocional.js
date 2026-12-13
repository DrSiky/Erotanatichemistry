// Serie HiTOP (generado por trabajo/figuras_hitop.py; se edita allí).
const KEY = "mat_hitop_emocional", TITLE = "HiTOP (5): superespectro de disfunción emocional, internalizante y somatomorfo", CAP = "Superespectro de disfunción emocional de HiTOP según Watson et al. (2022): espectros internalizante y somatomorfo, anclados en el afecto negativo; validadores, utilidad frente a las categorías con cifras fechadas y diagnósticos DSM cuyos síntomas reúne, incluido el trastorno bipolar a través del subfactor provisional de manía.", LIM = "Esquema docente a partir de los artículos citados, fechado a 12 de diciembre de 2026. Los superespectros de disfunción emocional, psicosis y externalizante son hipotéticos y no forman parte formal del modelo según Kotov et al. (2021); el espectro somatomorfo y el subfactor de manía son provisionales. HiTOP no contiene los diagnósticos DSM: modela sus signos y síntomas, y la correspondencia con las categorías es orientativa. No es una guía diagnóstica ni de tratamiento.";
const REFS = ["Watson D, Levin-Aspenson HF, Waszczuk MA, et al.; HiTOP Utility Workgroup (2022). Validity and utility of Hierarchical Taxonomy of Psychopathology (HiTOP): III. Emotional dysfunction superspectrum. World Psychiatry 21(1):26–54 · doi:10.1002/wps.20943 · PMID 35015357", "Kotov R, Krueger RF, Watson D, et al. (2021). The Hierarchical Taxonomy of Psychopathology (HiTOP): a quantitative nosology based on consensus of evidence. Annu Rev Clin Psychol 17:83–108 · PMID 33577350"];
module.exports = {
  key: KEY,
  meta: { title: TITLE, kind: "mat", cap: CAP, refs: REFS, nodes: ["hitop_anx", "tripartito", "prot_unif", "hitop_tp"], serie: { id: 'hitop', t: "HiTOP: jerarquía y superespectros", i: 4 } },
  draw(Fig) {
    const W = 2300, X = 50, IW = W - 2 * X;
    const F = new Fig({ key: KEY, title: TITLE, w: W, desc: CAP.slice(0, 220) });

    let y = F.band(100, "Superespectro de disfunción emocional: internalizante y somatomorfo", { n: 1 }) + 24;
    const SP = [["Internalizante", "Subfactores de malestar, miedo, patología alimentaria, problemas sexuales y manía (provisional).", "hitop_anx"], ["Somatomorfo (provisional)", "Malestar general, dolor, síntomas neurológicos (incluida la conversión) y ansiedad somática; el lugar de la ansiedad por la salud está por aclarar (Watson et al., 2022).", "somat_sint"], ["Afecto negativo y neuroticismo", "Las dimensiones del superespectro se ligan ampliamente a las diferencias individuales en afecto negativo o neuroticismo (Watson et al., 2022).", "tripartito"]];
    const sw = (IW - 30 * (SP.length - 1)) / SP.length;
    const bs = SP.map((s, i) => F.box('s' + i, { x: X + i * (sw + 30), y, w: sw, type: 'dx', fs: 18, node: s[2], title: s[0], text: s[1] }));
    const bh = Math.max(...bs.map(b => b.h)); bs.forEach(b => b.h = bh); F._grow(y + bh);
    y += bh + 34;
    y = F.band(y, 'Validadores: qué comparten y qué los distingue', { n: 2 }) + 20;
    const t = F.table({ x: X, y, fs: 17, cols: [{ w: 360, label: 'Validador' }, { w: IW - 360, label: 'Hallazgo (con su fuente y año)' }], rows: [["Genética", "El dominio internalizante es moderadamente heredable y comparte influencias genéticas; una parte importante de la genética de los síntomas somatomorfos es independiente de la internalizante (Watson et al., 2022)."], ["Ambiente, cognición y neurobiología", "Factores de riesgo ambientales, dificultades cognitivas y afectivas, sustratos neurales y biomarcadores compartidos; unos correlatos son propios de cada espectro y otros comunes (Watson et al., 2022)."], ["Antecedentes", "Antecedentes temperamentales infantiles comunes (Watson et al., 2022)."], ["Somatización", "El afecto negativo se asocia a sobrecomunicación de quejas de salud, síntomas sin explicación médica, ansiedad por la salud y somatización (Watson et al., 2022)."], ["Tratamiento", "La TCC beneficia a varios trastornos internalizantes; la TCC transdiagnóstica de la ansiedad no difirió según el diagnóstico, y el Protocolo Unificado se diseñó para los trastornos internalizantes concurrentes (Watson et al., 2022)."]].map(r => [{ t: r[0], bold: true }, r[1]]) });
    y = t.y + 34;
    y = F.band(y, 'Utilidad frente a las categorías', { n: 3 }) + 20;
    const U = [["Fiabilidad", "Ensayos de campo del DSM-5: kappa de 0,20 (TAG) y 0,28 (depresión mayor) a 0,61 (síntomas somáticos complejos) y 0,67 (TEPT); la evaluación dimensional mejora la fiabilidad (Watson et al., 2022)."], ["Poder explicativo", "Las dimensiones explicaron el doble de varianza del deterioro funcional y de la prescripción de antidepresivos, seis veces más del deterioro por patología alimentaria y el doble de los resultados a 6–12 meses (Watson et al., 2022)."]];
    const uw = (IW - 30 * (U.length - 1)) / U.length;
    const ub = U.map((u, i) => F.box('u' + i, { x: X + i * (uw + 30), y, w: uw, type: 'act', fs: 18, title: u[0], text: u[1] }));
    const uh = Math.max(...ub.map(b => b.h)); ub.forEach(b => b.h = uh); F._grow(y + uh);
    y += uh + 34;
    y = F.band(y, 'Diagnósticos DSM cuyos síntomas reúne', { n: 4 }) + 20;
    const D = [["Depresión mayor", "ddm"], ["Distimia", "ddp"], ["TAG", "tag"], ["TEPT", "ptsd"], ["Pánico", "panic"], ["Agorafobia", "agora"], ["Fobia social", "fobia_soc"], ["Fobia específica", "fobia_esp"], ["TOC", "toc_dsm"], ["Anorexia", "anor"], ["Bulimia", "bul"], ["Trastorno bipolar I", "tb1"], ["Trastorno bipolar II", "tb2"], ["Síntomas somáticos", "somat_sint"], ["Ansiedad por enfermedad", "iad"], ["TP límite", "tlp"]];
    const half = Math.ceil(D.length / 2), cw = (IW - 30) / 2;
    const mk = L => L.map(([a, n]) => [{ t: a, node: n }]);
    const d1 = F.table({ x: X, y, fs: 17, cols: [{ w: cw, label: 'Ficha (enlace)' }], rows: mk(D.slice(0, half)) });
    const d2 = F.table({ x: X + cw + 30, y, fs: 17, cols: [{ w: cw, label: 'Ficha (enlace)' }], rows: mk(D.slice(half)) });
    y = Math.max(d1.y, d2.y) + 30;
    F.box('lim', { x: X, y, w: IW, type: 'lim', fs: 17, align: 'left', title: 'Límites', text: LIM });
    F.footer("Fuente: Watson et al. (2022). Esquema docente.");
    return F;
  }
};
