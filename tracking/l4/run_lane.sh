#!/bin/bash
# usage: run_lane.sh LANE NLANES
cd "c:/Users/PKT/Downloads/Compressed/PLC_LIBRARY/PLC_LIBRARY"
CODEX=$(ls ~/.vscode/extensions/openai.chatgpt-*/bin/windows-x86_64/codex.exe | tail -1)
i=0
for f in tracking/l4/in/slice_*.json; do
  s=$(basename "$f" .json); i=$((i+1))
  [ $(( (i-1) % $2 + 1 )) -eq "$1" ] || continue
  sed "s/@S@/$s/g" tracking/l4/slice_prompt.tpl > tracking/l4/p_$s.md
  for try in 1 2 3; do
    [ -s tracking/l4/out/$s.json ] && break
    "$CODEX" exec -C . -s workspace-write -m chatgpt-web/gpt-6.2-sol -c model_reasoning_effort=high -o tracking/l4/r_$s.md - < tracking/l4/p_$s.md > tracking/l4/l_$s.log 2>&1
  done
done
echo finished > tracking/l4/lane$1.finished
