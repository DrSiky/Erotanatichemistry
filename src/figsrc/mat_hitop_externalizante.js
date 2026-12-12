// Serie HiTOP (generado por trabajo/figuras_hitop.py; se edita allí).
const KEY = "mat_hitop_externalizante", TITLE = "HiTOP (4): superespectro externalizante, desinhibido y antagonista", CAP = "Superespectro externalizante de HiTOP según Krueger et al. (2021): espectros desinhibido y antagonista, validadores genéticos y clínicos con cifras fechadas, utilidad frente a las categorías y diagnósticos DSM cuyos síntomas reúne (sustancias y personalidad del grupo B, sobre todo).", LIM = "Esquema docente a partir de los artículos citados, fechado a 12 de diciembre de 2026. Los superespectros de disfunción emocional, psicosis y externalizante son hipotéticos y no forman parte formal del modelo según Kotov et al. (2021); el espectro somatomorfo y el subfactor de manía son provisionales. HiTOP no contiene los diagnósticos DSM: modela sus signos y síntomas, y la correspondencia con las categorías es orientativa. No es una guía diagnóstica ni de tratamiento.";
const REFS = ["Krueger RF, Hobbs KA, Conway CC, et al.; HiTOP Utility Workgroup (2021). Validity and utility of Hierarchical Taxonomy of Psychopathology (HiTOP): II. Externalizing superspectrum. World Psychiatry 20(2):171–193 · doi:10.1002/wps.20844 · PMID 34002506", "Kotov R, Krueger RF, Watson D, et al. (2021). The Hierarchical Taxonomy of Psychopathology (HiTOP): a quantitative nosology based on consensus of evidence. Annu Rev Clin Psychol 17:83–108 · PMID 33577350"];
module.exports = {
  key: KEY,
  meta: { title: TITLE, kind: "mat", cap: CAP, refs: REFS, nodes: ["desinhib", "hitop_tp", "tpb"], serie: { id: 'hitop', t: "HiTOP: jerarquía y superespectros", i: 3 } },
  draw(Fig) {
    const W = 2300, X = 50, IW = W - 2 * X;
    const F = new Fig({ key: KEY, title: TITLE, w: W, desc: CAP.slice(0, 220) });

    let y = F.band(100, "Superespectro externalizante: desinhibido y antagonista", { n: 1 }) + 24;
    const SP = [["Externalizante desinhibido", "Del control normal de impulsos a la desinhibición desadaptativa y al policonsumo; incluye el abuso de sustancias y, compartida, la conducta antisocial.", "desinhib"], ["Externalizante antagonista", "De la autoafirmación normal al antagonismo desadaptativo y a la patología de la personalidad del grupo B.", "tpnarc"]];
    const sw = (IW - 30 * (SP.length - 1)) / SP.length;
    const bs = SP.map((s, i) => F.box('s' + i, { x: X + i * (sw + 30), y, w: sw, type: 'dx', fs: 18, node: s[2], title: s[0], text: s[1] }));
    const bh = Math.max(...bs.map(b => b.h)); bs.forEach(b => b.h = bh); F._grow(y + bh);
    y += bh + 34;
    y = F.band(y, 'Validadores: qué comparten y qué los distingue', { n: 2 }) + 20;
    const t = F.table({ x: X, y, fs: 17, cols: [{ w: 360, label: 'Validador' }, { w: IW - 360, label: 'Hallazgo (con su fuente y año)' }], rows: [["Genética", "Un factor genético común, muy heredable (alrededor del 80 %), recoge problemas de conducta infantiles, conducta antisocial adulta, descontrol e impulsividad (Krueger et al., 2021). Trastorno de conducta: heredabilidad moderada (en torno al 50 %)."], ["Genética molecular", "Las puntuaciones poligénicas explican poco: un GWAS de alrededor de un millón de participantes explicó cerca del 2,5 % de la varianza del consumo de alcohol (Krueger et al., 2021)."], ["Personalidad del grupo B", "Heredabilidad de moderada a alta; un factor genético común explica su covarianza, y un segundo factor, la del TP antisocial y el límite (Krueger et al., 2021)."], ["Ambiente, antecedentes, cognición y neurobiología", "Factores de riesgo ambientales, antecedentes infantiles, alteraciones cognitivas y neurales; unos correlatos son propios de cada espectro y otros comunes a todo el superespectro (Krueger et al., 2021)."], ["Tratamiento", "En menores de 8 años, el síntoma externalizante general fue el que más respondió al tratamiento psicosocial, seguido de la oposición (Krueger et al., 2021)."]].map(r => [{ t: r[0], bold: true }, r[1]]) });
    y = t.y + 34;
    y = F.band(y, 'Utilidad frente a las categorías', { n: 3 }) + 20;
    const U = [["Fiabilidad", "Fiabilidad metaanalítica de 0,77 para las medidas continuas del dominio externalizante, frente a un kappa de 0,21 del TP antisocial (Krueger et al., 2021)."], ["Utilidad", "Mejor utilidad, fiabilidad, capacidad explicativa y aplicabilidad clínica que las categorías tradicionales (Krueger et al., 2021)."]];
    const uw = (IW - 30 * (U.length - 1)) / U.length;
    const ub = U.map((u, i) => F.box('u' + i, { x: X + i * (uw + 30), y, w: uw, type: 'act', fs: 18, title: u[0], text: u[1] }));
    const uh = Math.max(...ub.map(b => b.h)); ub.forEach(b => b.h = uh); F._grow(y + uh);
    y += uh + 34;
    y = F.band(y, 'Diagnósticos DSM cuyos síntomas reúne', { n: 4 }) + 20;
    const D = [["Trastorno por consumo de alcohol", "alcohol"], ["TDAH", "tdah"], ["TP antisocial / psicopatía", "tpanti"], ["Trastorno de conducta", "tcond"], ["Trastorno explosivo intermitente", "tei"], ["Trastorno negativista desafiante", "tnd"], ["TP límite", "tlp"], ["TP histriónico", "hist"], ["TP narcisista", "tpnarc"], ["TP paranoide", "tparano"]];
    const half = Math.ceil(D.length / 2), cw = (IW - 30) / 2;
    const mk = L => L.map(([a, n]) => [{ t: a, node: n }]);
    const d1 = F.table({ x: X, y, fs: 17, cols: [{ w: cw, label: 'Ficha (enlace)' }], rows: mk(D.slice(0, half)) });
    const d2 = F.table({ x: X + cw + 30, y, fs: 17, cols: [{ w: cw, label: 'Ficha (enlace)' }], rows: mk(D.slice(half)) });
    y = Math.max(d1.y, d2.y) + 30;
    F.box('lim', { x: X, y, w: IW, type: 'lim', fs: 17, align: 'left', title: 'Límites', text: LIM });
    F.footer("Fuente: Krueger et al. (2021). Esquema docente.");
    return F;
  }
};
