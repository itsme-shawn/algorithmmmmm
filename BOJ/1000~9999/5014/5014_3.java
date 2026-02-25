import java.util.*;
import java.io.*;

class Main {

    // ─── solution 함수 (프로그래머스 스타일) ───────────────────────────
    static int solution(int F, int S, int G, int U, int D) {
        boolean[] visited = new boolean[F + 1];

        // TODO 1: 큐 생성 및 시작 상태 초기화
        //   - int[] = {현재 층, 버튼 누른 횟수} 형태로 관리
        //   - 시작 층(S) visited 처리
        // 💡 [리뷰] LinkedList는 노드 객체를 매번 할당해 GC 부담이 있음.
        //        BFS 큐는 ArrayDeque가 약 2배 빠름 (배열 기반, 노드 할당 없음)
        //        ✅ 대안: Deque<int[]> queue = new ArrayDeque<>();
        Queue<int[]> queue = new LinkedList<>();
        visited[S] = true;
        queue.offer(new int[]{S, 0});

        while (!queue.isEmpty()) {
            int[] cur = queue.poll();
            int floor = cur[0];
            int dist  = cur[1];

            // TODO 2: 목표 층 도달 시 버튼 횟수 반환
            if (floor == G) {
                return dist;
            }

            // TODO 3: 다음 이동할 층 계산 (위로 +U, 아래로 -D)
            int[] nexts = {floor + U, floor - D};

            for (int next : nexts) {
                // TODO 4: 유효 범위(1 ~ F) & 미방문 체크 후 큐에 추가
                if (1 <= next && next <= F && !visited[next]) {
                    visited[next] = true;
                    queue.offer(new int[]{next, dist+1}); // 💡 [리뷰] dist + 1 (스페이싱 통일 권장)
                }
            }
        }

        return -1; // 도달 불가
    }
    // 💡 [리뷰] 대안 구조: dist[] 배열로 거리 관리 시 큐 원소를 Integer 하나로 줄일 수 있음
    //        → int[] 쌍 할당 오버헤드 제거, 코드도 간결해짐
    //   int[] dist = new int[F + 1]; Arrays.fill(dist, -1); dist[S] = 0;
    //   Queue<Integer> queue = new ArrayDeque<>();
    //   queue.offer(S);
    //   while (!queue.isEmpty()) {
    //       int floor = queue.poll();
    //       if (floor == G) return dist[floor];
    //       for (int next : new int[]{floor + U, floor - D}) {
    //           if (1 <= next && next <= F && dist[next] == -1) {
    //               dist[next] = dist[floor] + 1;
    //               queue.offer(next);
    //           }
    //       }
    //   }
    //   return -1;

    // ─── main: 테스트 케이스 직접 실행 ───────────────────────────────
    public static void main(String[] args) throws IOException {

        // ── 파일 입력 (필요 시 주석 해제) ──
        // BufferedReader br = new BufferedReader(new FileReader("input.txt"));

        // ── 표준 입력 ──────────────────────
        // BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        // StringTokenizer st = new StringTokenizer(br.readLine());
        // int F = Integer.parseInt(st.nextToken());
        // int S = Integer.parseInt(st.nextToken());
        // int G = Integer.parseInt(st.nextToken());
        // int U = Integer.parseInt(st.nextToken());
        // int D = Integer.parseInt(st.nextToken());
        // int result = solution(F, S, G, U, D);
        // System.out.println(result == -1 ? "use the stairs" : result);

        // ── 인라인 테스트 케이스 ─────────────────────────────────────────
        // { F,  S,  G, U, D, expected }  expected=-1 → "use the stairs"
        int[][] tests = {
            { 10,  1, 10, 4, 3,  4 },  // 1→5→9→6→10 (4번)
            {  5,  1,  1, 2, 1,  0 },  // 이미 목표층
            {  5,  1,  5, 2, 1,  2 },  // 1→3→5 (2번)
            { 10,  1, 10, 4, 2, -1 },  // 도달 불가 (차이 9=홀수, +4/-2는 항상 짝수차)
        };

        int pass = 0;
        for (int i = 0; i < tests.length; i++) {
            int[] t = tests[i];
            int F = t[0], S = t[1], G = t[2], U = t[3], D = t[4], expected = t[5];
            int result   = solution(F, S, G, U, D);
            boolean ok   = result == expected;
            String got   = result   == -1 ? "use the stairs" : String.valueOf(result);
            String exp   = expected == -1 ? "use the stairs" : String.valueOf(expected);
            System.out.printf("[%s] TC%d | F=%d S=%d G=%d U=%d D=%d | expected=%s | got=%s%n",
                ok ? "PASS" : "FAIL", i + 1, F, S, G, U, D, exp, got);
            if (ok) pass++;
        }
        System.out.printf("%n결과: %d/%d 통과%n", pass, tests.length);
    }
}
