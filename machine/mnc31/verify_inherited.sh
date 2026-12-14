#!/bin/bash
# Checks that the inherited blocks inside the MNC31 files are byte-identical to MNC30 (1ca86f3c rules, fc7fe3d8 checklist). usage: ./verify_inherited.sh [dir]
set -euo pipefail; cd "${1:-$(dirname "$0")}"
n=$(grep -n '^--- MNC30 text (inherited, byte-identical' MNC31-RULES.md | cut -d: -f1)
r=$(tail -n +$((n+1)) MNC31-RULES.md | sha1sum | cut -c1-40)
s=$(grep -n '^--- MNC30 checklist (inherited' ENCODER-CHECKLIST-MNC31.md|cut -d: -f1); e=$(grep -n '^--- end of the inherited MNC30 checklist' ENCODER-CHECKLIST-MNC31.md|cut -d: -f1)
c=$(sed -n "$((s+1)),$((e-1))p" ENCODER-CHECKLIST-MNC31.md | sha1sum | cut -c1-40)
[ "$r" = 1ca86f3c43ae4b9ddf3d024ef2760b2885bcdd0a ] && [ "$c" = fc7fe3d8c800ab908f3b593567452e070cc178bc ] || { echo "INHERITED BLOCK CHANGED: rules $r checklist $c" >&2; exit 3; }
grep -c '\[NEW IN MNC31\]' MNC31-RULES.md ENCODER-CHECKLIST-MNC31.md | tr '\n' ' '; echo "inherited MNC30 blocks byte-identical (rules 1ca86f3c, checklist fc7fe3d8)"
