// LeetCode #3438 bench -- Go: the star arm (frequency
// table plus adjacent-pair scan) on 200000 random strings
// from the LCG: 2..20 digits over '1'..='m' with m in
// 1..5, the harness generation scaled up, so valid pairs
// occur often and the scan often stops early. The
// checksum folds in each answer as its two-digit value,
// or 0 for the empty answer.
package main

import "fmt"

func findValidPair(s string) string {
	var freq [10]int64
	for i := 0; i < len(s); i++ {
		freq[s[i]-'0']++
	}
	for i := 0; i+1 < len(s); i++ {
		a := int64(s[i] - '0')
		b := int64(s[i+1] - '0')
		if a != b && freq[a] == a && freq[b] == b {
			return s[i : i+2]
		}
	}
	return ""
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3438
	var check int64
	for c := 0; c < 200000; c++ {
		n := 2 + nextRandom(&seed)%19
		m := 1 + nextRandom(&seed)%5
		buf := make([]byte, 0, n)
		for v := int64(0); v < n; v++ {
			buf = append(buf, byte('1'+nextRandom(&seed)%m))
		}
		ans := findValidPair(string(buf))
		var got int64
		if ans != "" {
			got = int64(ans[0]-'0')*10 + int64(ans[1]-'0')
		}
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200000 random cases: checksum %d\n", check)
}
