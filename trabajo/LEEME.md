# Trabajo en curso

Borradores SIN verificar y encargos de la ampliación en curso. No forman parte del atlas: solo entra en `src/` lo que pasa la verificación independiente (informes en `verificacion/`).

## «El espectro depresivo mayor»

- `catalogo_depresion.py`: reparto página → concepto (`E`, ficha existente; `N`, concepto nuevo) y remisiones que se omiten o se cambian.
- `depresion_datos.json`: textos de las láminas, fuentes con PMID y normas.
- `ampliacion_depresion.py --write`: añade las láminas a las fichas y genera `src/figsrc/mat_dep_sintesis_capNN.js`. Parte siempre de los nodos de `6a8159e` (variable `DEP_BASE`). Después: `node tools/fig.js <clave>` por figura y `node build.js`.

## «Atlas clínico-geométrico del espectro afectivo»

- `catalogo_ampliacion.py`: reparto página → concepto; `A`, apartado propio dentro de una ficha; `RUBRO` y `RECUADROS`, encabezados y recuadros que no se leen bien del PDF.
- `ampliacion_ordenada.py <volcado.json> <atlas.pdf> <edición> "<fecha>" --write`: genera los nodos y `src/figsrc/mat_ag_sintesis_capNN.js`. Con `AG_SALIDA=<archivo>` escribe los nodos aparte.
- Para pasar de una edición a otra sin perder lo añadido después: se generan los nodos de las dos ediciones con `AG_SALIDA` (cada una con su catálogo de páginas) y se ejecuta `fusionar_version.py <anterior.jsonl> <nueva.jsonl> --write`. Luego: PDF y rótulo en `src/docs/`, `node tools/fig.js <clave>` por figura y `node build.js`.
