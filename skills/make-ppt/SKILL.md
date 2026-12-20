---
name: make-ppt
description: 손글씨 제목 · 점 무늬 종이 · 장별 색 디자인으로, 글보다 도식·그림으로 설명하는 강의 교안을 HTML과 고칠 수 있는 PPT(.pptx)로 함께 만든다. 강의·특강·수업·교안·발표 자료·슬라이드·PPT를 만들어 달라는 요청이면 주제가 무엇이든(직업 특강, 수업 교안, 세미나, 워크숍, 학부모 설명회 등) 이 스킬을 쓴다. "도식화해서", "그림으로 설명", "저번 교안처럼", "직업 특강 PPT처럼" 같은 말이 있으면 반드시 쓴다. 이미 있는 .pptx 파일을 고치는 일에는 쓰지 않는다.
---

# make-ppt: 그림으로 설명하는 교안

이 스킬로 만드는 결과는 두 가지다.
- **HTML 교안**: 브라우저에서 넘기며 수업한다. 쪽마다 의견을 적는 칸이 있다.
- **PPT**: 글자와 표는 PowerPoint에서 바로 고칠 수 있고, 도식은 이미지로 들어간다.

디자인 기준은 실제 수업에서 쓴 「개발자는 무슨 일을 할까」(24쪽)다. 내용 쪽은 모두 같은 틀을 쓴다.

> 머리줄 · **손글씨 제목** · 한 줄 설명 · **쪽 너비 도식 한 장** · 강사가 말할 한 줄

교안을 쓰기 전에 `references/design.md`를 읽는다. 색, 글꼴, 도식 문법, 글 쓰는 규칙과, 이 디자인이 정해진 이유가 들어 있다. 도식을 그릴 때는 `references/example_figs.py`에서 비슷한 그림을 찾아 고쳐 쓰는 것이 가장 빠르다.

## 필요한 것

- macOS: Chrome, python3, node. 처음 실행할 때 `~/.cache/make-ppt`에 pptxgenjs와 sharp를 자동으로 설치한다.
- 글꼴: Nanum Pen Script, Nanum Gothic(맥 기본 제공), Chalkboard SE.
- PPT 렌더 검사(선택): LibreOffice(`soffice`), `pdftoppm`.

## 작업 폴더

결과물을 둘 폴더 아래에 `<이름>-src/`를 만든다. 그 안의 파일은 다음과 같다.

```
<결과 폴더>/
├── <제목>.html                 ← 결과
├── <제목>.pptx                 ← 결과
└── <이름>-src/
    ├── figs_script.py          도식 정의 (example_figs.py를 본떠서)
    ├── deck_script.py          쪽 정의 (example_deck.py를 본떠서)
    ├── figs/*.jpg              찍은 도식
    ├── deck_spec.json, measure.json   PPT용 (자동 생성)
    └── check/*.jpg             검사용 시트 (자동 생성)
```

`<스킬>`은 이 SKILL.md가 있는 폴더다. 두 스크립트 맨 위의 `SKILL = Path(...)`를 실제 위치로 맞춘다.

## 순서

### 1. 구성 짜기

먼저 대상, 시간, 핵심 메시지를 정한다. 사용자가 말하지 않았으면 대화와 메모리에서 찾는다. 그래도 없으면 짧게 묻는다.

그다음 장(Part)을 정한다. 40분이면 3~5개, 20분이면 2~3개. 쪽마다 다음 세 가지를 한 줄씩 적은 표를 사용자에게 먼저 보여 준다.
- 메시지
- 도식 아이디어(design.md의 도식 문법 표에서 고른다)
- note 한 줄

구성이 바뀌면 이후 작업이 모두 바뀌므로, 이 표를 먼저 확인받는 것이 가장 싸다. 사용자가 "바로 만들어"라고 하면 확인 없이 진행한다.

조사가 필요한 주제(직업 현황, 통계 등)는 원문 출처로 숫자를 확인한다. 확인하지 못한 숫자는 교안에 넣지 않거나, 보고할 때 따로 말한다.

### 2. 도식 그리기

```python
# figs_script.py
from figkit import *          # page, panel, ticket, bar, render_all, W=1136, H=392
F = {}
F["f-flow"] = page('<div class="row" style="padding:10px;gap:10px">...</div>')
if __name__ == "__main__":
    render_all(F, WORK / "figs", only=sys.argv[1:])
```

- `python3 figs_script.py`로 전부 찍는다. `python3 figs_script.py f-flow f-day`처럼 이름을 주면 그 도식만 다시 찍는다.
- 도식 확인은 4단계의 `check/figs-N.jpg`(6장씩 모은 시트)로 하는 것이 빠르다. 잘림, 겹침, 깨진 이모지, 작은 글씨, 빈 아랫부분을 본다.
- 도식 하나는 1136×392 크기 안에서 HTML/CSS로 그린다. 상자, 칩, 이모지, 막대를 쓰고, figkit 클래스로 색을 맞춘다.

### 3. 쪽 엮기

```python
# deck_script.py
import deck as D
D.init("교안 제목", WORK / "figs")
K = "강의 이름"                                   # 머리줄 왼쪽
D.chapter("cover", "intro", "특강 · 40분", "제목", "부제", "한 줄 소개", part="열기")
D.chapter("ch-1", "intro", "Part 1　 /　 과거", "장 제목", "장 부제", "장 소개", part="과거")
D.fig("roles", "intro", (K, "과거", "비유"), "쪽 제목", "한 줄 설명", "f-roles", "말할 한 줄", "과거")
D.build(WORK.parent / "교안 제목.html")
```

- `fig(key, theme, (머리 왼쪽, 가운데, 오른쪽), 제목, desc, 도식이름, note, part)`: 내용 쪽의 기본형이다.
- 그 밖의 쪽 모양:
  - `cards(key, theme, hd, title, desc, [(굵은 글, 설명)...], note=, cols=)`
  - `table(key, theme, hd, title, desc, rows, note=, top=)`
  - `two(key, theme, hd, title, desc, [(라벨, 글), (라벨, 글)], note, top, part)`
- note와 desc에는 `<b>`만 쓴다. PPT로 옮길 때 다른 태그는 지워진다.
- `python3 deck_script.py`를 실행하면 HTML과 deck_spec.json이 만들어진다.

### 4. PPT 만들고 검사하기

```bash
<스킬>/scripts/make.sh "<결과 폴더>/<제목>.html" "<결과 폴더>/<이름>-src" "<제목>"
```

이 명령은 다음을 차례로 한다. `--no-check`를 붙이면 검사 시트를 만들지 않는다.
- HTML에서 위치 측정
- PPT 생성
- `check/` 시트 생성
  - `html-N.jpg`: HTML을 인쇄한 쪽, 4쪽씩
  - `ppt-N.jpg`: LibreOffice로 렌더한 PPT, 4쪽씩
  - `figs-N.jpg`: 도식, 6장씩

같은 번호의 html 시트와 ppt 시트를 나란히 비교하면 된다. LibreOffice 렌더에서 문장부호 앞에 생기는 띄어쓰기는 렌더 문제라서 무시한다.

**시트를 반드시 열어 본다.** PPT는 글꼴 폭이 넓어서 HTML에서는 맞던 글자가 넘치는 일이 흔하다. 문제는 쪽 스크립트나 도식 스크립트에서 문구를 줄여 고치고, 다시 빌드한다. 생성된 PPT를 손으로 고치지 않는 이유는, 다음 빌드에서 덮어써지기 때문이다.

### 5. 보고하기

- 결과 파일 두 개의 경로
- 쪽 구성 요약: 장별로 어떤 그림이 있는지 짧은 표
- 확인한 것과 확인하지 못한 것: 수치 출처, LibreOffice로만 렌더한 점, 실제 PowerPoint에서 열어 보지 않은 점
- PPT의 도식은 이미지라서 PPT에서 글자를 고칠 수 없다는 점. 고치려면 도식 스크립트를 수정해 다시 빌드해야 한다.

## 고칠 때

사용자가 HTML의 쪽별 의견 칸에 적고 "의견 모아 복사"로 붙여 넣으면, `N쪽 · 제목` 아래에 의견이 온다.
- 지우라는 쪽은 deck_script.py에서 지운다.
- 쪽 번호는 자동으로 다시 매겨진다.
- 다른 쪽이 지운 쪽을 가리키던 문구("다음 쪽에", "처음 질문의 답" 등)가 있으면 함께 고친다.
