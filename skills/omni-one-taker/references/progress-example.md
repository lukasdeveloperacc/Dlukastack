# Main-owned progress example

## Standalone investigation

This HTML run has one task. Main records what to check and closes the run after verifying the finding and its separate Unpack explanation. Replace the example file path with the actual absolute path.

```json
{
 "tasks": [
  {
   "id": "AUTH",
   "title": "로그인 오류 원인 확인",
   "owner": "leader",
   "status": "진행중",
   "current": "실패 요청과 인증 로그 대조",
   "next": "만료 토큰의 오류 코드 확인",
   "todos": [{"id": "AUTH-EXPLANATION", "text": "완료 설명 파일 생성 및 검증"}]
  }
 ]
}
```

```json
{
 "stage": "완료",
 "summary": "만료된 토큰이 로그인 오류를 유발하는 경로를 확인했습니다",
 "tasks": [
  {
   "id": "AUTH",
   "status": "완료",
   "current": "원인 확인",
   "evidence": "실패 로그와 인증 코드의 토큰 만료 분기가 일치",
   "next": "",
   "todos": [{"id": "AUTH-EXPLANATION", "done": true, "detail": "/tmp/unpack.a1B2c3/로그인 오류.html에서 요청 단계와 로그 근거 전환 확인"}]
  }
 ]
}
```

Use the same task ID and explicit completion in Office. The initial stage can be `구현 로그인 오류 원인 조사` and the task lane `build`. Put the current action and next action in `note` or supported TODOs. At completion include the factual result and file evidence in the supported fields. Publish observed actor settings where available.

## Required verification

In HTML, declare a required case before implementation. This example focuses on the verification fields for one reservation. Add the explanation TODO from the standalone example when recording the full run.

```json
{"tasks":[{"id":"booking","title":"예약 취소 처리","lane":"build","status":"진행중","todos":[{"id":"late-confirm","text":"취소 뒤 확정 응답 수신","verification":{"expected":"화면과 재조회 결과 모두 예약 취소"}}]}]}
```

After executing the case, update the same IDs. Replace the example evidence reference with the real output or artifact for the verified revision.

```json
{"tasks":[{"id":"booking","status":"완료","todos":[{"id":"late-confirm","done":true,"verification":{"outcome":"passed","observed":"늦은 응답 수신 후 화면과 GET /booking 모두 취소","evidence":"CI run 153 / booking-late-confirm / replay.webm 00:05 및 response.json"}}]}],"stage":"완료"}
```

For a failed check, send `outcome: "failed"` with the actual `observed` value. For a check you could not run, send `outcome: "unverified"` with `reason`. Leave the TODO open in both cases. If a review changes the behavior under test, set the task to `진행중`, the TODO to `done: false`, and its outcome to `pending` in one patch. Include `stage: "수정"` when reopening a completed HTML run. Re-run the case on the new revision. On Office, carry the same information in the supported todo detail or task note as described in [reporting](reporting.md#office).

## Legacy compatibility fixture

These older patches still update the same HTML page in order. They also illustrate a real independent review that found a required defect, a follow-up fix, and a separate closeout. For Office, publish observed actor settings and mark APPROVAL aggregate if the schema supports it.

Generic reviewer verdicts live in normal review task notes. Each required defect must be verified before closing APPROVAL. Completed review attempts may carry CHANGES_REQUIRED. Main retains the reviewed revision and patch evidence outside the tracker.

```json
{
 "stage": "구현",
 "summary": "현재 세션이 API 수정 범위와 검사를 정했습니다",
 "tasks": [
  {
   "id": "BE",
   "title": "API 오류 수정",
   "owner": "backend-api",
   "lane": "build",
   "status": "진행중",
   "note": "담당 API 수정과 대상 테스트 진행 중",
   "todos": [
    {
     "id": "BE-1",
     "text": "오류 수정·대상 테스트",
     "phase": "구현"
    }
   ]
  }
 ]
}
```

```json
{
 "stage": "리뷰",
 "tasks": [
  {
   "id": "BE",
   "status": "완료",
   "note": "대상 테스트 통과",
   "todos": [
    {
     "id": "BE-1",
     "done": true
    }
   ]
  },
  {
   "id": "R1",
   "title": "독립 검토",
   "owner": "reviewer-basic",
   "lane": "review",
   "status": "진행중",
   "after": [
    "BE"
   ],
   "note": "owned diff r1 확인 중"
  }
 ]
}
```

```json
{
 "stage": "수정 (1라운드)",
 "tasks": [
  {
   "id": "R1",
   "status": "완료",
   "note": "r1 · CHANGES_REQUIRED · 빈 입력에서 500 재현 · evidence/review.md"
  },
  {
   "id": "APPROVAL",
   "title": "필수 결함 해소",
   "owner": "",
   "lane": "review",
   "status": "대기중",
   "note": "r1 필수 결함 수정 후 변경분 검토 대기",
   "todos": [
    {
     "id": "APPROVAL-1",
     "text": "빈 입력 오류 해소 확인"
    }
   ]
  },
  {
   "id": "FIX",
   "title": "빈 입력 오류 수정",
   "owner": "backend-api",
   "lane": "fix",
   "status": "진행중",
   "after": [
    "BE",
    "R1"
   ],
   "note": "담당 파일 수정 중"
  }
 ]
}
```

```json
{
 "stage": "리뷰",
 "tasks": [
  {
   "id": "FIX",
   "status": "완료",
   "note": "빈 입력 회귀 테스트 통과"
  },
  {
   "id": "R2",
   "title": "수정 변경분 검토",
   "owner": "reviewer-basic",
   "lane": "review",
   "status": "진행중",
   "after": [
    "FIX"
   ],
   "note": "r2 delta 및 연결 위험 확인"
  }
 ]
}
```

```json
{
 "stage": "마무리",
 "tasks": [
  {
   "id": "R2",
   "status": "완료",
   "note": "r2 · PASS · 빈 입력·정상 입력 확인 · evidence/review.md"
  },
  {
   "id": "APPROVAL",
   "status": "완료",
   "note": "r2의 필수 결함 해소 근거 확인",
   "todos": [
    {
     "id": "APPROVAL-1",
     "done": true
    }
   ]
  },
  {
   "id": "DONE",
   "title": "최종 검사·보고",
   "owner": "leader",
   "lane": "finish",
   "status": "진행중",
   "after": [
    "R2",
    "APPROVAL"
   ],
   "note": "최종 diff와 검사 근거 대조 중"
  }
 ]
}
```

```json
{
 "summary": "최종 내용·검증 확인 완료",
 "tasks": [
  {
   "id": "DONE",
   "status": "완료",
   "note": "최종 diff r2와 대상 검사 일치"
  }
 ]
}
```

When Office supports todos use the same merge-by-ID payload. Otherwise publish done/total and the current item in note. Never tick work merely to satisfy closure. User asks/check replies are top-level report arguments, not patch fields; read the advertised schemas and reporting contract.
