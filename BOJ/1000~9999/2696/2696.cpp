#include <bits/stdc++.h>
using namespace std;

int main() {
	// freopen("in.txt", "r", stdin);
	int T;
	cin >> T;

	while (T--) {
		int M;
		cin >> M;

		// 수열 전체 읽기
		vector<int> nums;
		for (int i=0; i<M; i++) {
			int x;
			cin >> x;
			nums.push_back(x);
		}

		// cpp priority_queue 에서 min heap 을 사용하려면 comp 함수로 greater 써야함
		priority_queue<int, vector<int>, greater<int>> heap;

		vector<int> result;

		// nums 순회하면서 heap 처리
		for (int i=0; i<M; i++){
			heap.push(nums[i]);

			if (i == 0) {
				// 첫 번째 값은 그대로 중앙값
				result.push_back(nums[i]);
			}
			else if ((i+1) % 2 == 1){ // i 가 0 이상 홀수일때
				vector<int> temp;
				for (int j =0; j < i/2; j++) { // 절반 앞 부분 처리
					// cpp 는 heap 에서 top() 하고 pop() 도 따로해줘야함
					temp.push_back(heap.top()); heap.pop();
				}

				int n = heap.top(); heap.pop(); // 중앙값 heap pop
				result.push_back(n); // 중앙값 저장
				temp.push_back(n); // 임시배열에 중앙값 push
				// 다시 heap에 push
				for (int v: temp)
					heap.push(v);
			}
		}

		// 중앙값 개수 출력
		cout << result.size() << "\n";

		// 중앙값 10개씩 끊어서 출력
		for (int i=0; i<(int) result.size(); i++){
			cout << result[i];
			if (i%10 == 9 || i == (int) result.size() - 1){
				cout << '\n';
			} else {
				cout << ' ';
			}
		}
	}

	return 0;
}