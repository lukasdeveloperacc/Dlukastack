# make-ppt

글보다 도식으로 설명하는 강의 교안을 HTML과 PPT(.pptx)로 함께 만듭니다. 디자인은 직업 특강 「개발자는 무슨 일을 할까」와 같습니다: 손글씨 제목, 점 무늬 종이, 장마다 다른 색, 쪽마다 도식 한 장.

```text
/dlukastack:make-ppt 고등학생 대상 20분 '게임 회사 사람들은 무슨 일을 할까' 특강 교안 만들어줘   # Claude Code
$make-ppt …                                                                                          # Codex
```

- 필요한 것: macOS, Chrome, python3, node. 처음 실행할 때 `~/.cache/make-ppt`에 pptxgenjs와 sharp를 설치합니다. PPT 렌더 검사는 LibreOffice와 pdftoppm이 있을 때만 합니다.
- 흐름: 구성표 확인 → 도식(`scripts/figkit.py`) → 쪽(`scripts/deck.py`) → `scripts/make.sh`(PPT 생성과 검사 시트)
- 디자인 규칙: [references/design.md](references/design.md). 예시: 직업 특강 24쪽(`references/example_*.py`)
