# Trabajo en curso

Borradores SIN verificar y encargos de la ampliación en curso. No forman parte del atlas: solo entra en `src/` lo que pasa la verificación independiente (informes en `verificacion/`).

## «El espectro depresivo mayor»

- `catalogo_depresion.py`: reparto página → concepto (`E`, ficha existente; `N`, concepto nuevo) y remisiones que se omiten o se cambian.
- `depresion_datos.json`: textos de las láminas, fuentes con PMID y normas.
- `ampliacion_depresion.py --write`: añade las láminas a las fichas y genera `src/figsrc/mat_dep_sintesis_capNN.js`. Parte siempre de los nodos de `6a8159e` (variable `DEP_BASE`). Después: `node tools/fig.js <clave>` por figura y `node build.js`.
