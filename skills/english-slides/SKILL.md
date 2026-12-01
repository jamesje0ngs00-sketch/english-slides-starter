---
name: english-slides
description: 영어 지문이나 문장으로 수업용 HTML 슬라이드를 english-slides 키트로 만들거나 고칠 때 사용. "43~45번으로 만들어 줘", "이 문장들로 수업 슬라이드 만들어 줘", "학습지도 만들어 줘", "올려줘/받아줘"에도 쓴다. 어느 폴더에서 연 대화든 같다.
---

# 영어 수업 슬라이드

1. **키트 찾기**: 이 스킬 폴더의 `kit_path.txt`에 적힌 폴더가 키트다. 없으면 바탕화면에서 `templates/literature.html`과 `tools/build.py`가 있는 폴더를 찾고, 찾은 경로를 `kit_path.txt`에 적는다.
2. **규칙 읽기**: 키트의 `CLAUDE.md`를 처음부터 끝까지 읽는다. 본보기는 `decks/andy`와 `decks/bookcase`.
3. **계획 먼저**: 무엇을 몇 장으로 만들지 짧게 보여 주고 "좋아"를 받은 뒤에 만든다.
4. **만들기**: 새 폴더 `decks/<영문 이름>`에 만든다.
   - 시험 지문: `decks/andy`와 같은 구성(지문 분석 → 순서 맞추기 → 선지 해설 → 주요 표현). `decks/andy/make_data.py`를 본보기로 쓴다.
   - 문장 몇 개뿐일 때: 표지 → 지문 분석 1~2장 → 순서 맞추기 → 주요 표현 1장. 선지 해설(`slides`)은 비운다. 단락 이름 자리에는 (A)(B)(C)(D)로 문장을 나눠 적는다.
   - 그림이 없으면 `bg`와 표지 그림을 빼고 만든다. 그림은 사용자가 원할 때만 Codex로 그린다.
5. **빌드·검수**: `python tools/book_segs.py decks/<이름>` → `python tools/build.py decks/<이름>` → `node tools/check.js decks/<이름>/out/*.html`. 검수 도구가 설치돼 있지 않으면 브라우저로 직접 열어 확인한다.
6. **학습지(원할 때)**: `python tools/worksheet.py decks/<이름>`. 슬라이드의 주요 표현·어휘와 같은 문구, 같은 빈칸의 학생용 docx가 나온다. 고칠 것은 deck.json에서 고치고 슬라이드와 함께 다시 만든다.
7. **전달**: 다운로드 폴더에 저장된 경로를 알려 주고 브라우저로 연다.
8. "올려줘" = 커밋하고 푸시, "받아줘" = `git pull --ff-only`.

지문에 없는 뜻풀이나 발음은 사전으로 확인하고, 확인 못 한 것은 넣지 않는다. 답변은 한국어로 한다.
