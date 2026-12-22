#!/bin/bash
# Run the unwritten pair readings, 5 headless Opus 5.6 instances at a time.
# Resumable: re-run it and it picks up whatever is missing. Commits and pushes
# every 5 batches; stops if a whole batch fails (e.g. usage limit).
cd "$(dirname "$0")" || exit 1
ROOT=$(cd .. && pwd)
one() {
  local p=$1 a=${1%-*}
  mkdir -p "pairs/$a"
  claude -p "Read BRIEFING.md in this directory and follow it. Your assignment: pair $p." \
    --model claude-opus-5-6 --no-session-persistence \
    --tools "Read,Write,Glob" --permission-mode dontAsk \
    --allowedTools "Read(/$ROOT/dialogues/**)" "Read(/$ROOT/Opus5.6_reads/BRIEFING.md)" \
      "Glob" "Edit(/$ROOT/Opus5.6_reads/pairs/**)" </dev/null 2>&1 | tail -3
  [ -s "pairs/$a/$p.md" ] || echo "FAILED $p"
}
save() {
  git add pairs && git commit -qm "Opus 5.6 reads: pairs ($(python3 next.py 0 | head -1))

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" && git push -q
}
n=0
while :; do
  jobs=$(python3 next.py ${BATCH:-5} | sed -n 2p)
  [ -z "$jobs" ] && break
  for p in $jobs; do one "$p" & done; wait
  left=0; for p in $jobs; do [ -s "pairs/${p%-*}/$p.md" ] || left=$((left+1)); done
  echo "$(date '+%H:%M') $(python3 next.py 0 | head -1) batch_failures=$left"
  if [ $left -eq $(echo $jobs | wc -w) ]; then echo "STOPPING: whole batch failed"; break; fi
  n=$((n+1)); [ $((n % 5)) -eq 0 ] && save
  [ -n "$ONCE" ] && break
done
save
echo "END $(python3 next.py 0 | head -1)"
