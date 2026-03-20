import java.io.*;
import java.util.ArrayList;
import java.util.StringTokenizer;

class Main {
	public static void main(String[] args) throws Exception {
		BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
		StringTokenizer st = new StringTokenizer(br.readLine());
		int n = Integer.parseInt(st.nextToken());
		int d = Integer.parseInt(st.nextToken());

		ArrayList<int[]>[] shortcuts = new ArrayList[d + 1];
		for (int i = 0; i <= d; i++) {
			shortcuts[i] = new ArrayList<>();
		}

		for (int i = 0; i < n; i++) {
			st = new StringTokenizer(br.readLine());
			int s = Integer.parseInt(st.nextToken());
			int e = Integer.parseInt(st.nextToken());
			int len = Integer.parseInt(st.nextToken());
			// 도착 지점이 범위를 넘으면 무시
			if (e > d) {
				continue;
			}
			// 지름길이 더 이득이 없으면 무시
			if (len >= e - s) {
				continue;
			}
			shortcuts[s].add(new int[] { e, len });
		}

		int[] dp = new int[d + 1];
		for (int i = 0; i <= d; i++) {
			// 기본 도로로만 가는 경우
			dp[i] = i;
		}

		for (int i = 0; i <= d; i++) {
			// 일반 도로로 한 칸 이동
			if (i > 0) {
				dp[i] = Math.min(dp[i], dp[i - 1] + 1);
			}
			// 지름길 갱신
			for (int[] sc : shortcuts[i]) {
				int end = sc[0];
				int len = sc[1];
				if (dp[end] > dp[i] + len) {
					dp[end] = dp[i] + len;
				}
			}
		}

		System.out.println(dp[d]);
	}
}
