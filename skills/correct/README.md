# Correct

에이전트에게 같은 실수를 여러 번 지적했다면 이 스킬을 직접 호출합니다. 커밋·리뷰·기존 지침에서 반복 사례를 찾고, 잘못된 경로 제거, 타입·검사, 동작 테스트 순서로 재발을 막을 위치를 고릅니다. 결과에는 실제 사례와 선택한 방법, 과거 실수를 다시 넣었을 때의 검사 결과를 담습니다.

## 사용 예

```text
Codex       $dlukastack:correct 반복해서 잘못된 설정 파일을 수정한 사례를 찾아 재발을 막아줘.
Claude Code /dlukastack:correct 반복해서 잘못된 설정 파일을 수정한 사례를 찾아 재발을 막아줘.
```

검토만 원하면 “반복 사례와 예방책만 제안해줘”처럼 요청 범위를 지정합니다. 파일 변경이나 커밋은 해당 작업에 부여된 권한을 따릅니다.

Omni One-Taker에 “에이전트가 같은 실수를 반복하니 재발을 막아줘”라고 맡겨도 [반복 실수 방지 플레이북](../omni-one-taker/playbooks/recurring-mistakes.md)을 통해 이 스킬을 실행합니다.

## 원본과 갱신

Lauren Tan의 pstack에서 가져왔습니다. 도입 기준 커밋은 `398a4386fc824cb5e5aa538b156fccc93c73857a`입니다. [원본 스킬](https://github.com/cursor/plugins/blob/398a4386fc824cb5e5aa538b156fccc93c73857a/pstack/skills/correct/SKILL.md) · [원본 MIT 라이선스](https://github.com/cursor/plugins/blob/398a4386fc824cb5e5aa538b156fccc93c73857a/pstack/LICENSE)

갱신할 때는 원본 변경분을 검토하고 같은 커밋에서 `SKILL.md`와 `LICENSE`를 복사한 뒤 두 파일이 각각 원본과 바이트 단위로 일치하는지 확인합니다. 이 README의 커밋과 링크도 함께 갱신합니다. Codex의 명시 호출 정책은 [agents/openai.yaml](agents/openai.yaml)에 있습니다.
