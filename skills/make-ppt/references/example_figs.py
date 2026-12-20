"""예시: 직업 특강 도식 19장 (example_deck.py가 쓰는 figs/cf-*.jpg). 새 도식을 그릴 때 문법 참고용.

실행: python3 figs_script.py [이름 ...]   (이름이 없으면 전부)
"""
import sys, math
from pathlib import Path
SKILL = Path("<스킬 폴더>")  # make-ppt의 SKILL.md가 있는 폴더 절대 경로로 바꾼다
sys.path.insert(0, str(SKILL / "scripts"))
from figkit import *
WORK = Path(__file__).resolve().parent

F = {}

# 1. 앱 하나 = 식당 세 구역
F["cf-app"] = page(f"""
<div class="row" style="padding:12px 10px;gap:14px;align-items:stretch;height:100%">
 <div class="box fe tint col c" style="width:300px;gap:10px;padding:14px">
  <div class="pen acc" style="font-size:34px">프론트엔드 = 홀 🍽️</div>
  <div class="phone" style="text-align:left">
   <div style="font-weight:800;font-size:15px">오늘 급식 🍱</div>
   <div style="font-size:13px;margin-top:8px;line-height:1.8">현미밥<br>미역국<br>돈가스 <span class="chip hi" style="font-size:11px;padding:1px 6px">⚠️ 우유</span><br>요구르트</div>
  </div>
  <div class="cap">손님이 <b>보고 만지는</b> 화면·버튼</div>
 </div>
 <div class="col c" style="width:80px;gap:30px"><div class="cap">주문(요청)</div><div class="arrow">→</div><div class="arrow">←</div><div class="cap">음식(데이터)</div></div>
 <div class="box be tint col c" style="width:330px;gap:12px;padding:14px">
  <div class="pen acc" style="font-size:34px">백엔드 = 주방 🍳</div>
  <div class="box" style="padding:8px 14px;font-weight:700">🔌 주문 창구 (API)</div><div class="arrow" style="font-size:20px">↓</div>
  <div class="box" style="padding:8px 14px;font-weight:700">📏 규칙: 로그인 · 알레르기 확인</div><div class="arrow" style="font-size:20px">↓</div>
  <div class="box" style="padding:8px 14px;font-weight:700">🗄️ 창고 (데이터베이스)</div>
  <div class="cap">보이지 않는 곳에서 <b>요리하고 보관</b></div>
 </div>
 <div class="box in tint col c" style="flex:1;gap:12px;padding:14px">
  <div class="pen acc" style="font-size:34px">인프라 = 건물·전기 🏢</div>
  <div class="emo">☁️</div><div style="font-size:34px">🖥️🖥️🖥️</div>
  <div class="row" style="gap:10px"><span class="chip in">🔌 전기</span><span class="chip in">🚀 배포</span><span class="chip in">📊 상태판</span></div>
  <div class="cap">가게가 <b>멈추지 않게</b></div>
 </div>
</div>""")

# 2. 업무는 티켓으로 온다 (칸반 보드)
def tk(cls, role, t, who="", st=""):
    return (f'<div class="box {cls}" style="padding:9px 11px;font-size:15px;font-weight:700;line-height:1.35;background:#fff">'
            f'<span class="chip {cls}" style="font-size:12px;padding:1px 7px">{role}</span> {st}<div style="margin-top:5px">{t}</div>'
            f'<div style="font-size:12px;color:#6a706e;margin-top:4px;font-weight:400">{who}</div></div>')
cols = [("📥 할 일", [tk("fe", "프론트", "[개선] 첫 화면 1초로", "마감 다음 주"), tk("in", "인프라", "[비용] 요금 20% 줄이기", "마감 월말"), tk("be", "백엔드", "[작업] 급식 데이터 자동 받기", "마감 수요일")]),
        ("🔨 하는 중", [tk("fe", "프론트", "[기능] 알레르기 화면", "👤 담당 1명 · 3일째"), tk("be", "백엔드", "[기능] 알레르기 API", "👤 담당 1명 · 2일째")]),
        ("🔍 리뷰", [tk("be", "백엔드", "[버그] 로그인 실패 수정", "💬 댓글 3개"), tk("fe", "프론트", "[버그] 아이폰 SE 잘림", "💬 댓글 1개")]),
        ("✅ 완료", [tk("in", "인프라", "[대비] 점심 접속 폭주", "12/16 완료"), tk("in", "인프라", "[장애] 새벽 3시 보고서", "12/15 완료")])]
F["cf-board"] = page('<div class="row" style="padding:12px 10px;gap:14px;height:100%">' + "".join(
    f'<div class="col" style="flex:1;background:#eceeedcc;border-radius:10px;padding:10px;gap:9px"><div style="font-weight:800;font-size:18px">{h} <span style="color:#7a807e;font-size:14px">{len(c)}</span></div>{"".join(c)}</div>'
    for h, c in cols) + "</div>")

# 3~5. 역할별 업무 그림
F["cf-fe"] = page('<div class="row" style="padding:10px;gap:20px;height:100%">' + panel("fe", "[기능]", "알레르기 화면", """
<div class="phone" style="text-align:left;width:170px"><div style="background:#fbe4ce;border-radius:8px;padding:6px 8px;font-size:13px;font-weight:700">⚠️ 오늘 중식에 <b>우유</b>가 있어요</div>
<div style="font-size:13px;margin-top:8px;line-height:1.7">현미밥 · 미역국<br>돈가스 · 요구르트</div></div>""", "디자이너 시안 그대로 화면에") + panel("fe", "[버그]", "아이폰 SE에서 잘림", """
<div style="position:relative;width:200px;height:150px"><div class="phone" style="width:110px;height:150px;padding:10px 8px;overflow:visible">
<div style="width:150px;background:#d7eff3;border:2px dashed #c2410c;border-radius:6px;padding:6px;font-size:12px;font-weight:700">급식 카드가 화면 밖으로…</div></div>
<div style="position:absolute;left:118px;top:58px;font-size:28px">✂️</div></div>""", "작은 화면에서 카드가 잘림 → 원인 찾아 고치기") + panel("fe", "[개선]", "첫 화면 1초로", """
<div class="col" style="gap:12px;width:260px;text-align:left"><div class="cap">지금 ⏳</div><div class="bar" style="width:100%;background:#f3b8a3;display:flex;align-items:center;padding-left:8px;font-weight:800">3초</div>
<div class="cap">목표 ⚡</div><div class="bar" style="width:33%;background:#9fd3c0;display:flex;align-items:center;padding-left:8px;font-weight:800">1초</div></div>""", "느린 이유를 찾아 줄이기") + "</div>")

F["cf-be"] = page('<div class="row" style="padding:10px;gap:20px;height:100%">' + panel("be", "[기능]", "알레르기 API", """
<div class="row c" style="gap:8px;font-size:15px;font-weight:700"><span class="emo">📱</span><span class="arrow" style="font-size:22px">→</span><span class="box" style="padding:6px 8px">🔌 API</span><span class="arrow" style="font-size:22px">→</span><span class="emo">🗄️</span></div>
<div class="mono box" style="padding:6px 10px;background:#fff">12번 학생 → 우유, 땅콩</div>""", "학생별 알레르기 정보를 저장하고 꺼내 주기") + panel("be", "[버그]", "로그인 실패", """
<div class="col" style="gap:5px;font-size:15px;font-weight:700;text-align:left">
<div>12:00 로그인 ✅</div><div>12:05 로그인 ✅</div><div style="color:#c2410c">12:10 로그인 ❌</div><div style="color:#c2410c">12:11 로그인 ❌</div><div>12:20 로그인 ✅</div></div><div style="font-size:30px">🔍</div>""", "점심에만 가끔 실패 → 기록을 보고 원인 찾기") + panel("be", "[작업]", "급식 데이터 받아 오기", """
<div class="row c" style="gap:8px;font-size:15px;font-weight:700"><span class="col c"><span class="emo">⏰</span>새벽 3시</span><span class="arrow" style="font-size:22px">→</span><span class="col c"><span class="emo">🏫</span>나이스</span><span class="arrow" style="font-size:22px">→</span><span class="col c"><span class="emo">🗄️</span>저장 ✅</span></div>
<div class="chip be">🔁 매일 자동으로</div>""", "사람이 안 해도 매일 돌아가게") + "</div>")

hours = [8, 9, 10, 11, 12, 13, 14]; vals = [10, 14, 18, 30, 96, 40, 18]
traffic = "".join(f'<div class="col c" style="gap:4px;justify-content:flex-end"><div style="width:26px;height:{v}px;background:{"#c2410c" if v > 50 else "#9fc9b4"};border-radius:4px 4px 0 0"></div><div style="font-size:11px">{h}시</div></div>' for h, v in zip(hours, vals))
F["cf-infra"] = page('<div class="row" style="padding:10px;gap:20px;height:100%">' + panel("in", "[대비]", "점심 접속 폭주", f"""
<div class="row" style="gap:6px;align-items:flex-end;height:120px">{traffic}</div>
<div class="chip in" style="font-size:15px">서버 2대 → 6대 ⬆️</div>""", "12시 10분에 서버가 자동으로 늘어나게") + panel("in", "[장애]", "새벽 3시 알림", """
<div class="phone" style="width:190px;background:#22262a;color:#fff;padding:10px"><div style="font-size:12px;opacity:.7">03:12</div>
<div style="background:#ffffff22;border-radius:8px;padding:7px;font-size:13px;font-weight:700;margin-top:6px">🔔 [장애] 응답 5초 초과<br><span style="font-weight:400">당번 확인 필요</span></div></div>
<div style="font-size:15px;font-weight:700">😴 → 😳 → 🛠️ 복구 → 📄 보고서</div>""", "당번(온콜)이면 밤에도 출동") + panel("in", "[비용]", "요금 20% 줄이기", """
<div class="col" style="gap:10px;width:260px;text-align:left"><div class="cap">이번 달 💸</div><div class="bar" style="width:100%;background:#f3b8a3"></div>
<div class="cap">다음 달 🧹 안 쓰는 서버 정리</div><div class="bar" style="width:80%;background:#9fc9b4;text-align:right;padding-right:8px;font-weight:800;line-height:26px">−20%</div></div>""", "클라우드 요금도 인프라의 일") + "</div>")

# 6. 세 역할의 하루 (타임라인) — 주황 칸만 코딩
X0, PXH = 112, 106  # 9시 = X0, 한 시간 = PXH
def blk(a, b, t, kind):
    bg = {"m": "#e3e6e4", "c": "#f6b98a", "r": "#e4d6f0", "o": "#ffffff"}[kind]
    return f'<div class="box" style="position:absolute;left:{X0 + (a - 9) * PXH + 2}px;width:{(b - a) * PXH - 4}px;top:4px;bottom:4px;background:{bg};font-size:15px;font-weight:700;display:flex;align-items:center;justify-content:center;text-align:center;padding:2px;box-shadow:none;border-width:1.5px">{t}</div>'
rows = [("fe", "프론트", [(9.5, 10, "💬", "m"), (10, 11, "💬 시안 맞추기", "m"), (11, 12.5, "⌨️ 만들기", "c"), (13.5, 15, "⌨️ 만들기", "c"), (15, 16, "🔍 코드 리뷰", "r"), (16, 17, "📱 기기 확인", "o"), (17, 18, "📝 문서", "o")]),
        ("be", "백엔드", [(9.5, 10, "💬", "m"), (10, 11.5, "📝 데이터 설계", "o"), (11.5, 12.5, "⌨️ 만들기", "c"), (13.5, 14.5, "⌨️ 테스트", "c"), (14.5, 15.5, "💬 API 약속", "m"), (15.5, 16.5, "🔍 리뷰", "r"), (16.5, 18, "🐛 원인 찾기", "o")]),
        ("in", "인프라", [(9.5, 10, "💬", "m"), (10, 10.5, "📊", "o"), (10.5, 12, "🚀 배포 관리", "o"), (12, 12.5, "👀 폭주", "o"), (13.5, 15, "💰 비용 점검", "o"), (15, 16.5, "⌨️ 자동화", "c"), (16.5, 18, "🌙 당번 준비", "o")])]
tl = "".join(f'<div style="position:absolute;left:{X0 + (h - 9) * PXH - 12}px;top:6px;font-size:14px;color:#59605e">{h}시</div>' for h in range(9, 19))
tl += f'<div style="position:absolute;left:{X0 + 3.5 * PXH}px;width:{PXH}px;top:30px;bottom:52px;background:repeating-linear-gradient(45deg,#0000 0 6px,#0001 6px 8px);font-size:13px;color:#59605e;text-align:center;padding-top:4px">🍚 점심</div>'
for i, (cls, name, bl) in enumerate(rows):
    tl += (f'<div class="{cls}" style="position:absolute;left:0;right:0;top:{36 + i * 98}px;height:88px"><div class="chip {cls}" style="position:absolute;left:8px;top:28px;font-size:16px">{name}</div>'
           + "".join(blk(a, b, t, k) for a, b, t, k in bl) + "</div>")
tl += '<div style="position:absolute;left:10px;bottom:6px;font-size:15px;color:#3d4543"><span style="background:#f6b98a;padding:1px 8px;border-radius:4px;font-weight:700">⌨️ 주황 칸</span> 이 코딩. 나머지는 💬 회의 · 📝 쓰기 · 🔍 확인 · 🚀 운영</div>'
F["cf-day"] = page(f'<div style="position:relative;height:100%">{tl}</div>')

# 7. 9단계 흐름 (누가 하나) / 8. 코딩은 ④⑤뿐
STEPS = [("🎯", "① 기획", "기획자 · 개발자", "gr"), ("🎨", "② 디자인", "디자이너", "gr"), ("🗂️", "③ 업무 나누기", "팀 전체", "gr"),
         ("🍳", "④ 백엔드 구현", "백엔드", "be"), ("📱", "⑤ 프론트 구현", "프론트", "fe"), ("🔍", "⑥ 코드 리뷰", "동료", "gr"),
         ("🧪", "⑦ 테스트", "개발자 · QA", "gr"), ("🚀", "⑧ 배포", "인프라", "in"), ("📊", "⑨ 운영", "모두 (당번)", "gr")]
def pipe(dim=False):
    out = '<div class="row" style="position:absolute;left:10px;right:10px;top:%dpx;gap:10px">' % (120 if dim else 70)
    for i, (e, n, who, cls) in enumerate(STEPS):
        code = i in (3, 4)
        op = "1" if (not dim or code) else ".38"
        bg = "#fbe4ce" if code else "#fffefa"
        out += (f'<div class="box col c {cls}" style="flex:1;height:170px;gap:8px;padding:8px 4px;background:{bg};opacity:{op};{"border-color:#9b562d;border-width:3px" if code else ""}">'
                f'<div class="emo">{e}</div><div style="font-weight:800;font-size:17px">{n}</div><div class="chip {cls}" style="font-size:13px;padding:2px 7px">{who}</div></div>')
    return out + "</div>"
F["cf-pipe"] = page(pipe() + '<div style="position:absolute;left:10px;top:12px;font-size:20px;font-weight:800">“급식 앱에 알레르기 알림 넣어 주세요.” <span style="font-weight:400;color:#59605e">→ 출시까지 약 2주</span></div>'
                    + '<div style="position:absolute;left:10px;right:10px;top:262px;height:14px;border:2.5px solid #59605e;border-top:0;border-radius:0 0 10px 10px"></div><div class="pen" style="position:absolute;left:0;right:0;top:282px;text-align:center;font-size:34px;color:#59605e">⏱️ 2주</div>'
                    + '<div class="cap" style="position:absolute;left:10px;bottom:10px">⌨️ 주황 테두리 = 코드를 쓰는 단계</div>')
def brace(a, b, t, top=58):
    st = (W - 20 + 10) / 9; l = 10 + a * st; w = (b - a + 1) * st - 10
    return (f'<div style="position:absolute;left:{l}px;width:{w}px;top:{top}px;height:14px;border:2.5px solid #59605e;border-bottom:0;border-radius:10px 10px 0 0"></div>'
            f'<div style="position:absolute;left:{l}px;width:{w}px;top:{top - 42}px;text-align:center;font-weight:800;font-size:19px">{t}</div>')
F["cf-onlycode"] = page(pipe(True) + brace(0, 2, "💬 정하고 나누기") + brace(3, 4, "⌨️ 코딩") + brace(5, 6, "🔍 확인하기") + brace(7, 8, "🛡️ 지키기")
                        + '<div class="pen" style="position:absolute;left:0;right:0;top:310px;text-align:center;font-size:40px">9단계 중 코딩은 <span style="color:#9b562d">두 칸</span>. 나머지는 말하고, 쓰고, 확인하는 일</div>')

# 9. 개발자가 매일 보는 화면 (가상)
F["cf-screens"] = page("""<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;padding:10px;height:100%">
<div class="box" style="padding:12px 16px;background:#fff"><div class="cap">📋 업무 티켓</div>
 <div style="font-weight:800;font-size:18px;margin-top:6px">#231 🐛 아이폰 SE에서 급식 카드 잘림</div>
 <div class="row" style="gap:8px;margin-top:10px"><span class="chip fe">프론트</span><span class="chip hi">하는 중</span><span class="chip gr">마감: 금요일</span></div></div>
<div class="box" style="padding:12px 16px;background:#fff"><div class="cap">💬 코드 리뷰</div>
 <div class="mono" style="margin-top:6px;background:#fdecea;padding:2px 6px">- if (allergy) showAlert()</div><div class="mono" style="background:#e6f4ea;padding:2px 6px">+ if (allergy?.length) showAlert()</div>
 <div style="margin-top:7px;font-size:14px;background:#eef2f6;border-radius:10px;padding:5px 10px;display:inline-block">🙋 알레르기 정보가 없는 학생이면요?</div> <span style="font-size:14px">→ 고쳤어요 👍</span></div>
<div class="box" style="padding:12px 16px;background:#1f2427;color:#d7f5dc"><div class="cap" style="color:#aab">🚀 배포 기록</div>
 <div class="mono" style="font-size:14px;line-height:1.7;margin-top:4px">14:02 테스트 120개 통과 ✅<br>14:04 배포 시작<br>14:05 알레르기 알림 배포 완료 🎉</div></div>
<div class="box" style="padding:12px 16px;background:#fff"><div class="cap">🔔 장애 알림 (메신저)</div>
 <div style="margin-top:6px;border-left:5px solid #c2410c;padding:6px 10px;background:#fff4ef;font-size:15px"><b>[장애] 03:12 응답 5초 초과</b><br>당번 확인 필요 · 영향: 급식 화면</div>
 <div class="row" style="gap:8px;margin-top:8px"><span class="chip in">👀 확인 중</span><span class="chip gr">📄 보고서 쓰기</span></div></div></div>""")

# 10. 숫자로 보는 변화
F["cf-numbers"] = page("""<div class="row" style="padding:10px;gap:20px;height:100%">
<div class="box col c ai" style="flex:1;gap:12px;padding:14px"><div style="width:150px;height:150px;border-radius:50%;background:conic-gradient(#79548c 0 66%,#e6dcef 66% 100%);display:flex;align-items:center;justify-content:center">
 <div style="width:96px;height:96px;border-radius:50%;background:#fffefa;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:800">66%</div></div>
 <div class="ttl">AI 쓰는 개발자 중<br>코딩 에이전트 사용</div><div class="chip ai">그중 73%는 매일</div></div>
<div class="box col ai" style="flex:1;gap:10px;padding:14px 22px"><div class="ttl" style="text-align:center">AI가 먼저 쓴 GitHub 코드 변경</div>
 <div class="row" style="gap:40px;align-items:flex-end;justify-content:center;height:200px">
  <div class="col c" style="gap:6px"><b>17%</b><div style="width:70px;height:58px;background:#cdb9df;border-radius:6px 6px 0 0"></div>2026.3</div>
  <div class="col c" style="gap:6px"><b style="font-size:22px">40%+</b><div style="width:70px;height:136px;background:#79548c;border-radius:6px 6px 0 0"></div>2026.9</div></div>
 <div class="cap" style="text-align:center">반년 만에 두 배 넘게 🤖</div></div>
<div class="box col ai" style="flex:1;gap:14px;padding:14px 22px;justify-content:center"><div class="ttl" style="text-align:center">AI에게 얼마나 맡길까</div>
 <div class="cap">일에 AI를 쓰는 비율</div><div class="bar" style="width:60%;background:#79548c;color:#fff;font-weight:800;padding-left:8px;line-height:26px">60%</div>
 <div class="cap">통째로 맡기는 일</div><div class="bar" style="width:20%;background:#cdb9df;font-weight:800;padding-left:6px;line-height:26px;white-space:nowrap">0~20%</div>
 <div class="cap" style="text-align:center;margin-top:6px">많이 쓰지만, 🧑 <b>사람이 확인</b></div></div></div>
<div style="position:absolute;right:14px;bottom:0;font-size:11px;color:#7a807e">Stack Overflow 2026 · GitHub Octoverse 2026 · Anthropic 2026</div>""")

# 11. 같은 9단계, 지금은 (AI / 사람)
AIH = [("자료 정리", "무엇을 왜 만들지"), ("시안 초안 여러 개", "고르고 다듬기"), ("할 일 목록 초안", "쪼개서 맡기기"), ("코드 초안", "규칙 정하기 (개인정보!)"),
       ("화면 코드 초안", "쓰기 편한지 판단"), ("1차 리뷰", "최종 승인"), ("테스트 코드", "무엇을 시험할지"), ("자동 배포", "내보낼지 결정"), ("원인 후보 요약", "판단 · 복구 · 책임")]
cells = ""
for (e, n, _, cls), (a, h) in zip(STEPS, AIH):
    cells += (f'<div class="col" style="flex:1;gap:6px"><div class="box ai tint col c" style="height:96px;padding:6px 4px;gap:4px"><div style="font-size:24px">🤖</div><div style="font-size:15px;font-weight:700">{a}</div></div>'
              f'<div class="col c" style="height:66px;gap:2px"><div style="font-size:26px">{e}</div><div style="font-size:15px;font-weight:800">{n}</div></div>'
              f'<div class="box hi tint col c" style="height:110px;padding:6px 4px;gap:4px"><div style="font-size:24px">🧑</div><div style="font-size:15px;font-weight:700">{h}</div></div></div>')
F["cf-pipe-ai"] = page(f'<div class="row" style="padding:10px 10px 0 92px;gap:8px">{cells}</div>'
                       '<div class="chip ai" style="position:absolute;left:8px;top:48px">🤖 AI</div><div class="chip hi" style="position:absolute;left:8px;top:250px">🧑 사람</div>'
                       '<div class="cap" style="position:absolute;left:92px;bottom:6px">AI는 <b>초안·반복</b>을, 사람은 <b>결정·승인·책임</b>을 가져갔습니다.</div>')

# 12. 같은 티켓, 달라진 하루 (전 → 후)
def tr(cls, role, t, before, ai, human):
    return (f'<div class="row" style="align-items:center;gap:12px;height:80px"><div style="width:250px"><span class="chip {cls}">{role}</span><div class="ttl" style="font-size:16px;margin-top:4px">{t}</div></div>'
            f'<div class="box gr tint" style="width:220px;padding:12px 12px;font-size:17px;font-weight:700">🧑‍💻 {before}</div><div class="arrow">→</div>'
            f'<div class="box ai tint" style="width:250px;padding:12px 12px;font-size:17px;font-weight:700">🤖 {ai}</div><div class="arrow" style="font-size:22px">+</div>'
            f'<div class="box hi tint" style="flex:1;padding:12px 12px;font-size:17px;font-weight:700">🧑 {human}</div></div>')
F["cf-tickets-ai"] = page('<div class="col" style="padding:10px 10px;gap:8px"><div class="row" style="gap:12px;font-weight:800;color:#59605e;font-size:16px"><div style="width:250px">티켓</div><div style="width:220px">예전</div><div style="width:30px"></div><div style="width:250px">지금: AI가</div><div style="width:24px"></div><div>지금: 사람이</div></div>'
    + tr("fe", "프론트", "아이폰 SE 잘림", "직접 찾아 고침", "원인 찾고 고친 코드 제안", "여러 기기로 확인")
    + tr("be", "백엔드", "알레르기 API", "직접 짬", "코드 초안", "규칙 정하고 리뷰")
    + tr("in", "인프라", "새벽 3시 장애", "로그를 직접 뒤짐", "원인 후보 요약", "판단 · 복구 · 책임")
    + tr("ai", "새 업무", "AI 사용료(토큰)", "없음", "일할수록 요금 발생", "비용 관리 (21%가 “늘었다”)") + "</div>")

# 13. 셰프 비유
F["cf-chef"] = page("""<div class="row" style="padding:14px;gap:30px;height:100%;align-items:center">
<div class="box gr tint col c" style="width:420px;height:330px;gap:14px"><div class="pen" style="font-size:36px">예전</div><div class="big">🧑‍🍳</div><div style="font-size:40px">🔪🥕🍳</div><div class="cap" style="font-size:19px">셰프가 <b>직접</b> 썰고, 볶고, 담는다</div></div>
<div class="arrow" style="font-size:44px">→</div>
<div class="box hi tint col c" style="flex:1;height:330px;gap:14px"><div class="pen" style="font-size:36px">지금</div>
 <div class="row c" style="gap:24px"><div class="col c"><div class="big">🧑‍🍳</div><div class="chip hi">메뉴 정하기 · 맛보기</div></div>
 <div class="col" style="gap:8px;font-size:17px;font-weight:700"><div>🤖 재료 손질</div><div>🤖 볶기</div><div>🤖 담기</div></div></div>
 <div class="cap" style="font-size:19px">보조 로봇들을 지휘하고, <b>맛은 직접 본다</b> 👅</div></div></div>""")

# 14. AI 엔지니어: 모델을 만들고 운영하는 순환
nodes = [("📚", "① 데이터", "모으고 정리"), ("🧠", "② 학습", "모델 가르치기"), ("📝", "③ 평가", "시험 보기"), ("🚀", "④ 서빙", "서비스에 올리기"), ("📊", "⑤ 운영", "속도 · 비용 · 안전")]
cx, cy, R = 250, 196, 140
cyc = f'<div style="position:absolute;left:{cx - R}px;top:{cy - R}px;width:{2 * R}px;height:{2 * R}px;border:3px dashed #b9a6cc;border-radius:50%"></div>'
cyc += f'<div class="col c" style="position:absolute;left:{cx - 60}px;top:{cy - 50}px;width:120px;height:100px"><div class="big" style="font-size:50px">🤖</div><b>LLM</b></div>'
for i, (e, n, d) in enumerate(nodes):
    a = -math.pi / 2 + i * 2 * math.pi / 5
    x, y = cx + R * math.cos(a), cy + R * math.sin(a)
    cyc += f'<div class="box ai col c" style="position:absolute;left:{x - 62}px;top:{y - 44}px;width:124px;height:88px;background:#fff;gap:2px"><div style="font-size:26px">{e}</div><b style="font-size:14px">{n}</b><div style="font-size:12px">{d}</div></div>'
maps = [("📚 데이터", "재료 모으기"), ("🧠 학습", "레시피 연습"), ("📝 평가", "시식 테스트"), ("🚀 서빙", "메뉴판에 올리기"), ("📊 운영", "매일 같은 맛 지키기")]
side = "".join(f'<div class="row" style="gap:12px;align-items:center;font-size:17px"><span class="chip ai" style="width:110px;text-align:center">{a}</span><span class="arrow" style="font-size:18px">=</span><b>{b}</b></div>' for a, b in maps)
F["cf-aieng"] = page(cyc + f'<div class="box ai tint col" style="position:absolute;left:530px;top:30px;right:12px;bottom:30px;padding:16px 22px;gap:12px"><div class="pen acc" style="font-size:34px">식당으로 치면: 레시피 연구소 👩‍🔬</div>{side}</div>')

# 15. AI 엔지니어의 업무 티켓
F["cf-aiwork"] = page('<div class="row" style="padding:10px;gap:20px;height:100%">' + panel("ai", "[학습]", "미세조정", """
<div class="row c" style="gap:8px;font-weight:700;font-size:14px"><span class="col c"><span class="emo">🧠</span>똑똑한 모델</span><span style="font-size:24px">+</span><span class="col c"><span class="emo">📚</span>급식 질문 1만 개</span></div>
<div class="arrow" style="font-size:22px">↓</div><div class="chip ai" style="font-size:15px">🧠🍱 급식 전문 모델</div>""", "이미 똑똑한 모델을 우리 일에 맞게 더 가르치기") + panel("ai", "[평가]", "새 모델 채점", """
<div class="row c" style="gap:14px"><div class="box col c" style="width:110px;height:120px;background:#fff;gap:4px"><div style="font-size:13px">이전 모델</div><div style="font-size:34px;font-weight:800;color:#59605e">72</div></div>
<div class="box col c" style="width:110px;height:120px;background:#fff;gap:4px;border-color:#79548c;border-width:3px"><div style="font-size:13px">새 모델</div><div style="font-size:34px;font-weight:800;color:#79548c">85</div><div>✅</div></div></div>
<div class="chip gr">📝 시험 문제 500개로</div>""", "점수가 올라야 바꿔 끼운다") + panel("ai", "[운영]", "응답 2초로", """
<div class="col" style="gap:10px;width:260px;text-align:left"><div class="cap">지금 🐢</div><div class="bar" style="width:100%;background:#f3b8a3;font-weight:800;padding-left:8px;line-height:26px">5초</div>
<div class="cap">목표 🐇</div><div class="bar" style="width:40%;background:#cdb9df;font-weight:800;padding-left:8px;line-height:26px">2초</div>
<div style="font-size:15px;font-weight:700">🖥️ GPU 늘리기 또는 🪶 모델 가볍게</div></div>""", "속도 · 비용 · 틀린 답 감시도 매일") + "</div>")

# 16. AI 엔지니어도 AI와 일한다
loop = [("🧑", "정하기", "무엇을 가르칠지 · 시험 문제", "hi"), ("🤖", "맡기기", "학습·평가 코드 초안 · 데이터 정리", "ai"), ("🧑", "검사하기", "결과 요약을 읽고 틀린 사례 확인", "hi"), ("🧑", "책임지기", "배포할지 결정 · 안전", "hi")]
F["cf-aicollab"] = page('<div class="row" style="padding:30px 10px;gap:8px;align-items:center;height:100%">' + '<div class="arrow">→</div>'.join(
    f'<div class="box {c} tint col c" style="flex:1;height:250px;gap:10px;padding:12px"><div class="big">{e}</div><div class="pen acc" style="font-size:36px">{n}</div><div class="cap" style="font-size:16px">{d}</div></div>' for e, n, d, c in loop)
    + '</div><div class="pen" style="position:absolute;left:0;right:0;bottom:8px;text-align:center;font-size:30px;color:#59605e">↺ 다시 정하기로 — AI를 만드는 사람도 같은 순서로 일합니다</div>')

# 17. 그 밖의 새 직무, 채용
docs = "".join(f'<div class="box col c" style="width:56px;height:72px;background:#fff;font-size:12px;gap:2px;{"border-color:#79548c;border-width:3px" if i < 2 else ""}">📄{"<b style=color:#79548c>AI</b>" if i < 2 else ""}</div>' for i in range(3))
F["cf-jobs"] = page('<div class="row" style="padding:10px;gap:20px;height:100%">'
    + f'<div class="box ai col c" style="flex:1;gap:10px;padding:14px"><div class="ttl acc">포워드 디플로이드 엔지니어 (FDE)</div><div class="row c" style="gap:10px"><span class="big">🧑‍💼</span><span class="arrow">→</span><span class="big">🏢</span></div>'
      '<div style="font-size:15px;font-weight:700">고객 회사 업무 📑 ↔ 🤖 AI 연결</div><div class="chip ai">2026년 공고 급증 📈</div></div>'
    + '<div class="box ai col c" style="flex:1;gap:10px;padding:14px"><div class="ttl acc">AI 에이전트 개발자</div><div class="row c" style="gap:6px;font-size:15px;font-weight:700"><span>🧑</span>→<span class="col c">🤖<small>조사</small></span>→<span class="col c">🤖<small>작성</small></span>→<span class="col c">🤖<small>검사</small></span>→<span>✅</span></div>'
      '<div class="cap">여러 AI가 일을 나눠 하는<br><b>흐름을 설계</b></div></div>'
    + f'<div class="box ai col c" style="flex:1;gap:10px;padding:14px"><div class="ttl acc">채용이 보는 것</div><div class="row c" style="gap:10px">{docs}</div><div style="font-size:15px;font-weight:700">공고 3건 중 2건에 AI (원티드)</div>'
      '<div class="row c" style="gap:8px;font-size:15px;font-weight:700"><s>코딩테스트</s> → AI 활용 평가 (넥슨)</div></div></div>')

# 18. 남은 일에 필요한 힘 (단계 → 힘 → 학교)
sk = [("① 기획", "🎯 문제를 정의하는 힘", "불편 하나를 한 문장으로"), ("③ 나누기 · 맡기기", "✍️ 쪼개고 설명하는 글", "국어: 설명하는 글"),
      ("⑥ 리뷰 · ⑦ 테스트", "🔍 의심하고 확인하는 습관", "수학: 검산 · 반례 찾기"), ("⑧ 배포 · ⑨ 운영", "🤝 책임감과 소통", "조별 과제를 끝까지"), ("AI 결과 판단", "📚 기초 지식", "영어 자료 · 컴퓨터 원리")]
F["cf-skills"] = page('<div class="col" style="padding:6px 10px;gap:8px"><div class="row" style="gap:10px;font-weight:800;color:#59605e;font-size:15px"><div style="width:230px">사람에게 남은 단계</div><div style="width:40px"></div><div style="width:360px">필요한 힘</div><div style="width:40px"></div><div>지금 학교에서</div></div>'
    + "".join(f'<div class="row" style="gap:10px;align-items:center;height:60px"><div class="box hi tint" style="width:230px;padding:10px;font-weight:800">🧑 {a}</div><div class="arrow">→</div>'
              f'<div class="box" style="width:360px;padding:10px;font-weight:800;font-size:18px;background:#fff">{b}</div><div class="arrow">→</div><div class="box skill" style="flex:1;padding:10px;font-weight:700;background:#e0ebff">🏫 {c}</div></div>' for a, b, c in sk) + "</div>")

# 19. 마무리: 지금 개발자는
F["cf-end"] = page('<div class="row" style="padding:30px 10px;gap:18px;height:100%">' + "".join(
    f'<div class="box {c} tint col c" style="flex:1;gap:14px"><div class="big" style="font-size:80px">{e}</div><div class="pen acc" style="font-size:52px">{t}</div><div class="cap" style="font-size:17px">{d}</div></div>'
    for e, t, d, c in [("🎯", "정하고", "무엇을 왜 만들지", "hi"), ("🤖", "맡기고", "AI와 동료에게 나눠", "ai"), ("🔍", "검사하고", "맞는지 의심하고 확인", "be"), ("🛡️", "책임진다", "내보내고 지킨다", "in")]) + "</div>")


if __name__ == "__main__":
    render_all(F, WORK / "figs", only=sys.argv[1:])
