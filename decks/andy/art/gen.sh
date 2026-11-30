#!/usr/bin/env bash
# 그림 생성: bash gen.sh seg1 seg2 ...   (prompts.json 사용, 결과는 이 폴더의 <이름>.png)
# Codex 모델은 gpt-6.1-sol로 고정(astra 금지). stdin을 닫아야 멈추지 않음. 여러 장을 동시에 그림
# 참조: 화풍(「책장」 그림 3장, 그림 기법만) + 인물(먼저 그린 seg1·portrait_martin)
cd "$(dirname "$0")"
style="../../bookcase/img"
for n in "$@"; do
  [ -f "$n.png" ] && { echo "SKIP $n"; continue; }
  refs=(-i "$style/seg1.jpg" -i "$style/seg3.jpg" -i "$style/seg4.jpg")
  extra=""
  for c in seg1 seg2; do
    if [ "$c" != "$n" ] && [ -f "$c.png" ]; then refs+=(-i "$c.png"); extra="$extra $c"; fi
  done
  prompt=$(PYTHONIOENCODING=utf-8 python gen_prompt.py "$n" "$extra")
  ( codex exec -m gpt-6.1-sol -c model_reasoning_effort="low" --skip-git-repo-check --sandbox read-only "$prompt" "${refs[@]}" < /dev/null > "log_$n.txt" 2>&1
    sid=$(grep -m1 -o "session id: [0-9a-f-]*" "log_$n.txt" | cut -d' ' -f3)
    f=$(ls ~/.codex/generated_images/$sid/*.png 2>/dev/null | head -1)
    if [ -n "$f" ]; then cp "$f" "$n.png"; echo "OK $n"; else echo "MISSING $n"; fi ) &
done
wait
