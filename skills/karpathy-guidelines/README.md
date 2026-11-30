# Karpathy Guidelines

LLM이 코딩할 때 자주 하는 실수를 줄이는 네 가지 행동 지침입니다. 속도보다 신중함 쪽으로 기울어 있으므로, 사소한 작업에는 판단껏 적용합니다.

## 네 가지 지침

| 지침 | 핵심 |
| --- | --- |
| 코딩 전에 생각하기 | 가정을 밝힙니다. 해석이 갈리면 묻고, 더 단순한 방법이 있으면 말합니다 |
| 단순함 우선 | 요청한 문제만 푸는 최소한의 코드를 씁니다. 추측으로 넣는 기능, 추상화, 설정은 넣지 않습니다 |
| 필요한 곳만 수정하기 | 요청과 직접 이어지는 줄만 바꿉니다. 주변 코드를 개선하거나 무관한 정리를 하지 않습니다 |
| 목표 중심으로 실행하기 | 작업을 검증 가능한 목표로 바꾸고, 확인될 때까지 반복합니다 |

## 사용법

코드를 작성, 리뷰, 리팩터링할 때 씁니다.

```text
$karpathy-guidelines              # Codex
/dlukastack:karpathy-guidelines   # Claude Code
```

## 출처

[forrestchang/andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills) v1.0.0(MIT)을 그대로 가져온 파일입니다. 지침은 Andrej Karpathy의 [LLM 코딩 관찰](https://x.com/karpathy/status/2015883857489522876)에서 나왔습니다. 지침 원문은 [SKILL.md](SKILL.md)에 있습니다.
