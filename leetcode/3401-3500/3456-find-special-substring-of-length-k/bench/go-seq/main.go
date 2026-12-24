// LeetCode #3456 bench -- Go: the star arm (a special
// substring is exactly a maximal run of length k, found by
// one run-length scan over the bytes) on 2000 random strings
// from the LCG: 8000..12000 letters over a/b, k in 14..18 --
// long enough that a run of exactly k is uncommon, so most
// cases scan the whole string. The checksum folds in each
// answer.
package main

import "fmt"

func hasSpecialSubstring(s string, k int64) bool {
	run := int64(1)
	for i := 1; i < len(s); i++ {
		if s[i] == s[i-1] {
			run++
		} else {
			if run == k {
				return true
			}
			run = 1
		}
	}
	return len(s) > 0 && run == k
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3456
	var check int64
	for c := 0; c < 2000; c++ {
		n := 8000 + nextRandom(&seed)%4001
		k := 14 + nextRandom(&seed)%5
		buf := make([]byte, 0, n)
		for v := int64(0); v < n; v++ {
			buf = append(buf, byte('a'+nextRandom(&seed)%2))
		}
		got := int64(0)
		if hasSpecialSubstring(string(buf), k) {
			got = 1
		}
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("2000 random cases: checksum %d\n", check)
}
