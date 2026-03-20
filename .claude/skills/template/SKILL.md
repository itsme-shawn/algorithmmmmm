---
name: template
description: 알고리즘 문제 풀이용 템플릿 코드 생성. solution 함수 + 인라인 테스트케이스 + 파일입출력(주석) 구조로 Python/Java 템플릿을 만들 때 사용.
---

# template - 풀이 템플릿 생성

알고리즘 문제 풀이를 위한 **표준 템플릿 코드**를 생성합니다.

## 사용법

```
/template [문제식별자] [언어]
```

**예시:**
- `/template 5014 java` - BOJ 5014, Java 템플릿
- `/template 42748 python` - 프로그래머스 42748, Python 템플릿
- `/template 5014` - 언어 미지정 → 언어 질문
- `/template` - 문제/언어 모두 미지정 → 질문

## 플랫폼 / 언어 판별 규칙

| 입력 패턴 | 처리 |
|-----------|------|
| `acmicpc.net` URL | BOJ 확정 |
| `school.programmers.co.kr` URL | 프로그래머스 확정 |
| 숫자만 | 대화 맥락 우선, 없으면 되묻기 |
| 언어 미지정 | 대화 맥락 우선, 없으면 되묻기 |

## 동작 방식

1. **플랫폼·언어 판별** (불명확하면 즉시 되묻기)
2. **문제 본문 페치** (`fetch_problem_content_*`) — 입출력 형식 파악
3. **템플릿 코드 생성** — 아래 구조를 항상 준수
4. **파일 경로 제안** 및 코드 출력

## 템플릿 구조 (반드시 이 구조를 따를 것)

### 공통 원칙
- **`solution` 함수**: 핵심 로직만 담는 함수. 입력 파싱/출력 없이 순수하게 계산만 수행.
- **자동 분기**: `isatty` (Python) / `System.console()` (Java) 로 로컬 실행과 BOJ 제출을 자동 감지. 주석 해제 불필요.
  - 로컬 실행 → `isatty = True` → 인라인 테스트케이스 실행
  - BOJ 제출 → stdin 파이프 연결 → `isatty = False` → 표준 입력 실행
- **인라인 테스트케이스**: `isatty` 분기 안에서 예제 입출력을 배열/리스트로 정의해 바로 실행. PASS/FAIL로 결과 표시.
- **파일 입력**: 표준 입력 블록 위에 주석으로 삽입.

---

### Java 템플릿

```java
import java.util.*;
import java.io.*;

class Main {

    // ─── solution 함수 ────────────────────────────────────────────────
    static <반환타입> solution(<파라미터>) {
        // TODO: 여기에 풀이 작성

    }

    // ─── main ─────────────────────────────────────────────────────────
    public static void main(String[] args) throws IOException {

        if (System.console() != null) {
            // ── 로컬 실행: 인라인 테스트 케이스 ──────────────────────
            // 마지막 원소가 기댓값. 특수 출력은 sentinel(-1 등) 약속 후 got/exp에서 변환.
            <타입>[][] tests = {
                { <예제1_입력>, <예제1_기댓값> },
                { <예제2_입력>, <예제2_기댓값> },
            };

            int pass = 0;
            for (int i = 0; i < tests.length; i++) {
                <타입>[] t = tests[i];
                <입력 추출>;
                <반환타입> result   = solution(<인자>);
                <반환타입> expected = t[t.length - 1];
                boolean ok = result == expected; // String이면 .equals() 로 변경
                String got = String.valueOf(result);   // 특수 출력이면 여기서 변환
                String exp = String.valueOf(expected);
                System.out.printf("[%s] TC%d | expected=%s | got=%s%n",
                    ok ? "PASS" : "FAIL", i + 1, exp, got);
                if (ok) pass++;
            }
            System.out.printf("%n결과: %d/%d 통과%n", pass, tests.length);

        } else {
            // ── BOJ 제출: 표준 입력 (파이프 감지 시 자동 실행) ────────
            // BufferedReader br = new BufferedReader(new FileReader("input.txt")); // 파일 입력
            BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
            StringTokenizer st = new StringTokenizer(br.readLine());
            // <입력 파싱>
            System.out.println(solution(<인자>));
        }
    }
}
```

---

### Python 템플릿

```python
import sys


# ─── solution 함수 ────────────────────────────────────────────────────
def solution(<파라미터>):
    # TODO: 여기에 풀이 작성
    pass


# ─── main ─────────────────────────────────────────────────────────────
if __name__ == "__main__":

    if sys.stdin.isatty():
        # ── 로컬 실행: 인라인 테스트 케이스 ──────────────────────────
        # (입력 튜플, 기댓값) — 특수 출력은 sentinel 약속 후 got/exp 에서 변환
        tests = [
            ((<예제1_입력>,), <예제1_기댓값>),
            ((<예제2_입력>,), <예제2_기댓값>),
        ]

        pass_count = 0
        for i, (inputs, expected) in enumerate(tests, 1):
            result = solution(*inputs)
            ok     = result == expected
            got    = str(result)    # 특수 출력이면 여기서 변환
            exp    = str(expected)
            print(f"[{'PASS' if ok else 'FAIL'}] TC{i} | expected={exp} | got={got}")
            if ok:
                pass_count += 1
        print(f"\n결과: {pass_count}/{len(tests)} 통과")

    else:
        # ── BOJ 제출: 표준 입력 (파이프 감지 시 자동 실행) ────────────
        # sys.stdin = open("input.txt", "r")  # 파일 입력 시 주석 해제
        input = sys.stdin.readline
        # <입력 파싱>
        print(solution(<인자>))
```

---

## 문제 본문 활용 지침

문제를 페치한 뒤:
- **입력 형식** → `solution` 파라미터 타입 및 `main`의 입력 파싱 코드 결정
- **출력 형식** → `solution` 반환 타입 결정
- **예제 입출력** → `tests` 배열에 직접 삽입 (빈 플레이스홀더 대신 실제 값 사용)

> 예제가 있으면 반드시 실제 값으로 채운다. 플레이스홀더(`<예제1_입력>`)는 실제 값이 없을 때만 남긴다.

## 제출 안내

**BOJ 제출 시:**
- 코드 그대로 제출. 별도 수정 불필요.
- BOJ 채점 환경은 stdin이 파이프로 연결되므로 `isatty = False` → 표준 입력 블록이 자동 실행됨.

**프로그래머스 제출 시:**
- `solution` 함수만 복사하면 됨

## 저장 경로 제안

- BOJ: `BOJ/{번호범위}/{번호}/{번호}.java` 또는 `.py`
- 프로그래머스: `programmers/{번호범위}/{번호}/{번호}.java` 또는 `.py`

## 주의사항

- ✅ 문제 페치 후 예제 입출력을 `tests`에 실제 값으로 채울 것
- ✅ `solution` 함수는 순수 계산만 (입력 파싱·출력 없이)
- ✅ 언어 미지정이면 반드시 확인 후 진행
- ❌ 플레이스홀더를 그대로 남기지 말 것 (예제가 있을 때)
- ❌ 파일 없이 코드만 출력 — 반드시 파일로 저장할지 물어볼 것
- ❌ **알고리즘 태그 언급 금지** — 응답에 알고리즘 분류(예: 그리디, DP, BFS, 우선순위 큐 등)를 절대 언급하지 말 것
- ❌ **풀이 힌트 언급 금지** — 접근 방법, 자료구조 선택 이유, 풀이 전략 등 힌트가 될 수 있는 내용 일체 금지
- ❌ **문제 난이도 언급 금지** — 티어(Gold, Silver 등) 및 레벨 수치 언급 금지

> **핵심 원칙**: `/template` 스킬은 오직 입출력 파싱과 테스트케이스 구조만 제공한다. 어떻게 풀지는 사용자가 스스로 판단하도록 한다.

## 관련 스킬

- `/algo:fetch` - 문제 본문 확인
- `/algo:review` - 풀이 후 복습 템플릿
