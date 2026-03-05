#include <bits/stdc++.h>
using namespace std;

// 숫자 자릿수 합 헬퍼함수
int get_digitsum(string &str){
	int summ = 0;
	for (char c : str) {
		if ('0' <= c && c <= '9') {
			summ += c - '0';
		}
	}

	return summ;
}

// 커스텀 정렬 함수
bool cmp(string &a, string &b) {
	// 1. 길이 짧은거 먼저
	if (a.size() != b.size())
		return a.size() < b.size();
	
	// 2. 숫자 자릿수 합 작은거 먼저
	int a_sum = get_digitsum(a);
	int b_sum = get_digitsum(b);

	if (a_sum != b_sum)
		return a_sum < b_sum;

	// 3. 사전순으로 작은 순
	return a < b;
}

int main() {
	// freopen("in.txt", "r", stdin);
	int n;
	cin >> n;

	string s;
	vector<string> serials;
	for (int i=0; i<n; i++){
		cin >> s;
		serials.push_back(s);
	}

	sort(serials.begin(), serials.end(), cmp);

	for (auto &s: serials)
		cout << s << "\n";

	return 0;
}
