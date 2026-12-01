# 영어 지문 수업 슬라이드 시작 키트

연수 「AI로 수업 자료 제작하기」에서 소개한 **HTML 수업 슬라이드**를 직접 만들어 볼 수 있는 시작 키트입니다.
문제지를 Claude에게 주면 이 키트의 틀과 규칙(`CLAUDE.md`)대로 슬라이드를 만들어 줍니다.

**▶ 예시 바로 열어 보기:** [2026학년도 10월 고3 학평 영어 43~45 「Martin과 Tom의 책장」](https://jamesje0ngs00-sketch.github.io/english-slides-starter/decks/bookcase/out/eng_bookcase_43-45_slides.html)
(→·클릭·휠로 넘기기, T 해석, K 끊어 읽기, G 목록, E 편집)

## 받아 가기

**방법 1. Claude에게 맡기기 (계정 필요 없음)**
Claude 데스크톱 앱의 Code 탭에 붙여 넣으세요.
```
https://github.com/jamesje0ngs00-sketch/english-slides-starter 저장소를 바탕화면에 내려받아 줘
```

**방법 2. 내 GitHub 저장소로 복사하기 (GitHub 계정이 있다면)**
이 페이지 위쪽 초록 단추 **Use this template → Create a new repository** → 저장소 이름을 정하고 **Private** 선택.
학교·집 PC를 오가며 쓰려면 이 방법이 좋습니다.

**방법 3. 압축 파일**
초록 **Code** 단추 → **Download ZIP** → 압축 풀기.

## 받은 뒤 할 일

1. Claude 앱 Code 탭에서 받은 폴더를 열고 이렇게 말합니다.
   ```
   README와 CLAUDE.md를 읽고, 스킬까지 쓸 수 있게 준비하고 예시를 열어 줘
   ```
   (필요한 프로그램 설치와 예시 다시 만들기까지 Claude가 합니다.)
2. 문제지 PDF나 사진을 넣고 말합니다.
   ```
   이 문제지 41~42번으로 decks/bookcase 예시처럼 수업 슬라이드를 만들어 줘. 만들기 전에 구성 계획부터 보여 줘
   ```
3. 학습지가 필요하면 이어서 말합니다. 슬라이드와 **같은 문구, 같은 빈칸**의 Word 파일이 나옵니다.
   ```
   이 슬라이드로 학생용 학습지도 만들어 줘
   ```
4. 완성 파일은 **다운로드 폴더**에도 저장됩니다. 수업 중 E를 눌러 고치고 Ctrl+S로 저장하세요.

## 안에 든 것

| 폴더 | 내용 |
|---|---|
| `CLAUDE.md` | Claude가 따르는 작업 규칙(구성·글자 크기·주석 원칙 등). 마음대로 고쳐 쓰세요 |
| `templates/` | 슬라이드 틀 |
| `tools/` | 슬라이드·학습지 만들기, 검수 도구 |
| `decks/bookcase/` | 예시 원본 자료와 완성 파일, 제작 과정 기록(`작업기록.md`) |
| `decks/andy/` | 수능 43~45번 예시(연수에서 본 것) |
| `skills/` | 한 문장으로 만들게 하는 스킬(작업 설명서). `install.ps1`로 설치 |
| `fonts/` | Pretendard 글꼴 (SIL Open Font License) |

## 안내

- 이 저장소는 **원본 보관용**입니다. 받아 간 사본은 선생님 것이니 자유롭게 고쳐 수업에 쓰세요.
- 원본은 고칠 수 없고, 질문·수정 요청은 받지 않습니다. 이후 관리는 각자 해 주세요.
- 예시 지문의 저작권은 출제 기관에 있으며, 수업·연수 목적으로만 실었습니다.
