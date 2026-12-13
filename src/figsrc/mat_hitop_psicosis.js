// Serie HiTOP (generado por trabajo/figuras_hitop.py; se edita allí).
const KEY = "mat_hitop_psicosis", TITLE = "HiTOP (3): superespectro de psicosis, trastorno del pensamiento y desapego", CAP = "Superespectro de psicosis de HiTOP (Kotov et al., 2020; Jonas et al., 2024; Kotov et al., 2024): los espectros de trastorno del pensamiento y de desapego, con sus dominios auxiliares; los validadores genéticos, ambientales, de curso, neurobiológicos y terapéuticos; la utilidad frente a las categorías, con cifras fechadas; y los diagnósticos DSM cuyos síntomas reúne.", LIM = "Esquema docente a partir de los artículos citados, fechado a 12 de diciembre de 2026. Los superespectros de disfunción emocional, psicosis y externalizante son hipotéticos y no forman parte formal del modelo según Kotov et al. (2021); el espectro somatomorfo y el subfactor de manía son provisionales. HiTOP no contiene los diagnósticos DSM: modela sus signos y síntomas, y la correspondencia con las categorías es orientativa. No es una guía diagnóstica ni de tratamiento.";
const REFS = ["Kotov R, Jonas KG, Carpenter WT, et al. (2020). Validity and utility of Hierarchical Taxonomy of Psychopathology (HiTOP): I. Psychosis superspectrum. World Psychiatry 19(2):151–172 · doi:10.1002/wps.20730 · PMID 32394571", "Jonas KG, Cannon TD, Docherty AR, et al. (2024). Psychosis superspectrum I: nosology, etiology, and lifespan development. Mol Psychiatry 29(4):1005–1019 · doi:10.1038/s41380-023-02388-2 · PMID 38200290", "Kotov R, Carpenter WT, Cicero DC, et al. (2024). Psychosis superspectrum II: neurobiology, treatment, and implications. Mol Psychiatry 29(5):1293–1309 · doi:10.1038/s41380-024-02410-1 · PMID 38351173", "Kotov R, Krueger RF, Watson D, et al. (2021). The Hierarchical Taxonomy of Psychopathology (HiTOP): a quantitative nosology based on consensus of evidence. Annu Rev Clin Psychol 17:83–108 · PMID 33577350"];
module.exports = {
  key: KEY,
  meta: { title: TITLE, kind: "mat", cap: CAP, refs: REFS, nodes: ["esqtclin", "hitop_tp", "meehl", "cbipesq"], serie: { id: 'hitop', t: "HiTOP: jerarquía y superespectros", i: 2 } },
  draw(Fig) {
    const W = 2300, X = 50, IW = W - 2 * X;
    const F = new Fig({ key: KEY, title: TITLE, w: W, desc: CAP.slice(0, 220) });

    let y = F.band(100, "Superespectro de psicosis: dos espectros y dominios auxiliares", { n: 1 }) + 24;
    const SP = [["Trastorno del pensamiento (psicoticismo)", "Del juicio de realidad normal al rasgo desadaptativo de psicoticismo y a las alucinaciones y los delirios.", "esqtclin"], ["Desapego", "De la introversión al desapego desadaptativo y al afecto aplanado y la abulia.", "tp_esquizoide"], ["Dominios auxiliares", "Déficit cognitivo y deterioro funcional completan el perfil (Jonas et al., 2024; Kotov et al., 2024). Catorce componentes estrechos dentro de los dos espectros.", "esq"]];
    const sw = (IW - 30 * (SP.length - 1)) / SP.length;
    const bs = SP.map((s, i) => F.box('s' + i, { x: X + i * (sw + 30), y, w: sw, type: 'dx', fs: 18, node: s[2], title: s[0], text: s[1] }));
    const bh = Math.max(...bs.map(b => b.h)); bs.forEach(b => b.h = bh); F._grow(y + bh);
    y += bh + 34;
    y = F.band(y, 'Validadores: qué comparten y qué los distingue', { n: 2 }) + 20;
    const t = F.table({ x: X, y, fs: 17, cols: [{ w: 360, label: 'Validador' }, { w: IW - 360, label: 'Hallazgo (con su fuente y año)' }], rows: [["Genética", "El psicoticismo y el desapego medidos directamente son heredables; el superespectro, muy heredable: el 73 % de su varianza es genética (Kotov et al., 2020). La estructura de espectros y componentes reproduce la estructura genética de la psicosis (Jonas et al., 2024)."], ["Ambiente", "Urbanicidad, condición de migrante o minoría étnica, adversidad infantil y consumo de cannabis se asocian de forma distinta al psicoticismo y al desapego (Jonas et al., 2024)."], ["Curso", "Los componentes son relativamente estables; los cambios del psicoticismo predicen el inicio, y los del desapego y la cognición definen el curso posterior (Jonas et al., 2024)."], ["Neurobiología", "Patrones de alteración neural parecidos en la psicopatología del superespectro (Kotov et al., 2024)."], ["Tratamiento", "El espectro del trastorno del pensamiento responde de forma común a los antipsicóticos (Kotov et al., 2020); unos tratamientos actúan sobre el psicoticismo, otros sobre el desapego y otros sobre una subdimensión (Kotov et al., 2024)."], ["Pendiente", "Si la manía y la disociación pertenecen al trastorno del pensamiento (Kotov et al., 2020); estudios con pacientes con psicosis franca sobre la utilidad clínica (Kotov et al., 2024)."]].map(r => [{ t: r[0], bold: true }, r[1]]) });
    y = t.y + 34;
    y = F.band(y, 'Utilidad frente a las categorías', { n: 3 }) + 20;
    const U = [["Fiabilidad", "Más de un 50 % de mejora frente al DSM (Kotov et al., 2020); estabilidad a 2 semanas de 0,81–0,89 y a 17 meses de 0,62–0,74."], ["Fiabilidad, poder explicativo y pronóstico", "Aproximadamente el doble que los sistemas tradicionales (Kotov et al., 2024)."], ["Clínicos", "Lo consideran más útil que los diagnósticos tradicionales (Kotov et al., 2020; 2024)."]];
    const uw = (IW - 30 * (U.length - 1)) / U.length;
    const ub = U.map((u, i) => F.box('u' + i, { x: X + i * (uw + 30), y, w: uw, type: 'act', fs: 18, title: u[0], text: u[1] }));
    const uh = Math.max(...ub.map(b => b.h)); ub.forEach(b => b.h = uh); F._grow(y + uh);
    y += uh + 34;
    y = F.band(y, 'Diagnósticos DSM cuyos síntomas reúne', { n: 4 }) + 20;
    const D = [["Esquizofrenia", "esq"], ["Esquizotipia clínica", "esqtclin"], ["TP esquizotípico", "esqtpersonalidad"], ["TP paranoide", "tparano"], ["TP esquizoide", "tp_esquizoide"], ["TP evitativo", "tpev"], ["TP dependiente", "tpdep"], ["Trastorno esquizoafectivo", "teasqb"], ["Trastorno delirante", "tdelirant"], ["Trastorno bipolar I (con psicosis)", "tb1"]];
    const half = Math.ceil(D.length / 2), cw = (IW - 30) / 2;
    const mk = L => L.map(([a, n]) => [{ t: a, node: n }]);
    const d1 = F.table({ x: X, y, fs: 17, cols: [{ w: cw, label: 'Ficha (enlace)' }], rows: mk(D.slice(0, half)) });
    const d2 = F.table({ x: X + cw + 30, y, fs: 17, cols: [{ w: cw, label: 'Ficha (enlace)' }], rows: mk(D.slice(half)) });
    y = Math.max(d1.y, d2.y) + 30;
    F.box('lim', { x: X, y, w: IW, type: 'lim', fs: 17, align: 'left', title: 'Límites', text: LIM });
    F.footer("Fuentes: Kotov et al. (2020); Jonas et al. (2024); Kotov et al. (2024). Esquema docente.");
    return F;
  }
};
