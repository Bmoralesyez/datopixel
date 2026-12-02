#!/usr/bin/env bash
# Restaura el entorno de producción en un contenedor nuevo (tras una pérdida de entorno).
#   bash pipeline/restaurar.sh
# 1) baja el modelo de voz Kokoro desde GitHub a ~/kokoro  2) verifica dependencias  3) prueba rápida de motor y voz.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p ~/kokoro && cd ~/kokoro
export HTTPS_PROXY="${HTTPS_PROXY:-}"
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "$f" ] || curl -sL -o "$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
done
ls -la ~/kokoro
python3 -c "import numpy, onnxruntime, PIL, docx; print('dependencias OK')"
which ffmpeg >/dev/null && echo "ffmpeg OK"
fc-list | grep -qi poppins && echo "Poppins OK" || echo "FALTA fuente Poppins (portadas/subtítulos)"
cd "$HERE/src" && python3 -c "
import kokoro_es as K, engine as E
a=K.synth('Prueba de voz del canal.'); print('voz OK', round(len(a)/24000,2),'s')
R=E.Raster(); im=E.finish(R); print('motor OK', im.shape)"
echo "Listo. Flujo en pipeline/README.md"
