# MCP Setup

dlukastack이 제공하는 MCP 서버를 켜고 끕니다. 이 서버들은 기본으로 꺼져 있어서 `/mcp` 목록에 보이지 않는 것이 정상입니다.

## 이럴 때 씁니다

- "notion MCP 켜줘", "어떤 MCP 있어?", "glitchtip MCP 꺼줘"처럼 요청할 때
- 아래 서버의 도구가 필요한데 세션에 없을 때

## 사용법

```text
$mcp-setup notion MCP 켜줘              # Codex
/dlukastack:mcp-setup notion MCP 켜줘   # Claude Code
```

스크립트를 직접 실행해도 됩니다.

```text
skills/mcp-setup/scripts/mcp.sh <claude|codex> list                  # 서버별 on/off 보기
skills/mcp-setup/scripts/mcp.sh <claude|codex> enable <server...>    # 켜기
skills/mcp-setup/scripts/mcp.sh <claude|codex> disable [server...]   # 끄기. 이름을 생략하면 전부 끕니다
```

첫 인자는 설정을 바꿀 도구입니다. 설정은 도구마다 따로 저장되므로, 둘 다 쓰려면 두 번 실행합니다.

켠 뒤에는 세션을 다시 연결해야 도구가 보입니다. Claude는 `/mcp`에서 다시 연결하고, Codex는 새 세션을 엽니다.

## 서버 목록

| 서버 | 용도 |
| --- | --- |
| `chrome-devtools` | Chrome 원격 디버깅, 페이지 확인과 상호작용 |
| `codegraph` | 로컬 코드의 호출·의존 관계와 변경 영향 조회 |
| `context7` | 라이브러리와 프레임워크 공식 문서 검색 |
| `gcloud` | gcloud CLI 명령 실행 (GCP 리소스 조회와 조작) |
| `observability` | GCP Cloud Logging, Monitoring, Trace 조회 |
| `notion` | Notion 공식 MCP |
| `figma` | Figma 데스크톱 앱의 로컬 Dev Mode MCP. 선택한 프레임의 디자인 컨텍스트와 스크린샷 조회 |
| `office` | TaskReporter 사무실. [omni-one-taker](../omni-one-taker/README.md)의 진행 보고와 결재에 씁니다 |
| `glitchtip` | GlitchTip 이슈와 이벤트 조회. [glitchtip-issue](../glitchtip-issue/README.md)가 씁니다 |
| `radar` | Kubernetes 리소스 읽기 전용 조회 (Secret 제외) |
| `rhwp` | 로컬 HWP, HWPX의 본문·표·문서 구조 추출과 페이지 렌더링 |
| `aws-api` | AWS CLI 명령 실행 |
| `aws-docs` | AWS 공식 문서 검색 |
| `aws-eks` | EKS 클러스터 조회와 조작 (쓰기 권한 포함) |
| `terraform` | Terraform Registry의 provider와 module 정보 조회 |

## 켜기 전에 필요한 것

| 서버 | 필요한 것 |
| --- | --- |
| `notion` | 처음 쓸 때 `/mcp`에서 OAuth 인증. 브라우저에 로그인된 Notion 계정으로 연결됩니다 |
| `figma` | Figma 데스크톱 앱을 실행하고 Dev Mode(Shift+D)에서 "Enable desktop MCP server" 켜기 |
| `glitchtip` | 셸에 `GLITCHTIP_MCP_TOKEN`, 클러스터에 접근할 수 있는 kube context |
| `radar` | thegame-cluster에 접근할 수 있는 kube context. 토큰은 필요 없습니다 |
| `rhwp` | PATH에 `rhwp` 바이너리 설치 |
| `aws-api`, `aws-eks` | `AWS_PROFILE`. `aws-eks`는 `AWS_REGION`도 필요합니다 |
| `gcloud`, `observability` | `gcloud auth login`과 `gcloud auth application-default login` |
| `terraform`, `office` | 실행 중인 docker |
| `codegraph` | 없음. CLI 설치와 프로젝트 인덱스 준비를 스킬이 직접 처리합니다 |

서버별 자세한 준비 절차는 [SKILL.md](SKILL.md)에 있습니다.

## 끌 때 알아 둘 것

- `notion`을 끄면 저장된 OAuth 토큰도 사라질 수 있어, 다시 켤 때 인증이 필요합니다.
- `glitchtip`과 `radar`의 port-forward는 Claude와 Codex 양쪽에서 모두 꺼야 내려갑니다.
- `office` 컨테이너도 양쪽에서 모두 꺼야 지워지며, 볼륨의 데이터는 남습니다.

## 왜 기본으로 꺼져 있나

Claude Code는 플러그인 MCP를 "목록에 보이되 꺼진 상태"로 둘 수 없습니다. 그래서 서버 정의를 자동으로 로드되지 않는 카탈로그(`mcp/servers.json`)에 두고, 켠 것만 사용자 설정에 추가합니다.
