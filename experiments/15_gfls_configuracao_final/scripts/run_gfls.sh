#!/usr/bin/env bash
# Fase 15: GLS na configuração calibrada pelo irace (fase 11), com e sem GFLS.
# 94 instâncias de referência x 3 execuções x 0,55 s; cada variante num núcleo.
#
# Execute a partir da raiz do repositório:
#   bash experiments/15_gfls_configuracao_final/scripts/run_gfls.sh
#   python3 experiments/15_gfls_configuracao_final/scripts/analyze.py
set -euo pipefail

OUT="experiments/15_gfls_configuracao_final/results"
mkdir -p "$OUT"
make build/service-selection-optimizer

REF="$(ls data/instances | sed 's/Instance_10_10_//' | sort -n | paste -sd, -)"
TUNED=(SSO_GLS_ALPHA=0.9971 SSO_GLS_ROUNDS=79 SSO_GLS_REPLACEMENT=1
       SSO_GLS_REGRET=1 SSO_GLS_CALIBRATE=0 SSO_GLS_MAX_PENALIZED=3)

for gfls in 1 0; do
    env "${TUNED[@]}" SSO_GLS_GFLS="$gfls" \
        SSO_INSTANCE_DIR=data/instances SSO_LOG_DIR=data/Log SSO_INSTANCES="$REF" \
        SSO_REPETITIONS=3 SSO_TIME_SECONDS=0.55 \
        SSO_CSV="$OUT/ref_0.55s_gfls$gfls.csv" \
        taskset -c "$gfls" ./build/service-selection-optimizer \
        > "$OUT/ref_0.55s_gfls$gfls.log" 2>&1 &
done
wait
head -1 "$OUT"/ref_0.55s_gfls*.log
