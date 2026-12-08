#!/usr/bin/env bash
# Uso: bash scripts/tema_existe.sh palabra1 [palabra2 ...]
# Busca palabras clave (sin tildes, sin distinguir mayúsculas) en los nombres de carpetas
# (incluidas las "SUBIDO - "), en docs/registro-decisiones.md y en los títulos de los publicacion.md.
# Si hay coincidencias: NO repetir el tema (solo "parte 2" explícita de videos con >=500 vistas en YouTube).
cd "$(dirname "$0")/.." || exit 1
norm(){ iconv -f utf-8 -t ascii//TRANSLIT 2>/dev/null | tr 'A-Z' 'a-z'; }
hit=0
for k in "$@"; do
  kk=$(printf '%s' "$k" | norm)
  echo "== $k"
  ls DatoPixel | norm | paste -d'|' - <(ls DatoPixel) | grep -F "$kk" | cut -d'|' -f2 | sed 's/^/  carpeta: /' && true
  grep -in -- "$k" docs/registro-decisiones.md | cut -c1-160 | sed 's/^/  registro: /'
done | tee /tmp/tema_existe.out
if grep -qE "carpeta:|registro:" /tmp/tema_existe.out; then echo "-> HAY COINCIDENCIAS: revisar antes de elegir el tema"; else echo "-> sin coincidencias"; fi
