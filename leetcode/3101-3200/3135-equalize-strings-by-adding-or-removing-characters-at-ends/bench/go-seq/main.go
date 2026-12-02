// LeetCode #3135 -- the ★ arm in Go: n + m - 2 L, L the longest common
// substring from the run DP, one row walked right to left.
package main

import "fmt"

func minOperations(initial, target string) int64 {
	a, b := []byte(initial), []byte(target)
	n, m := len(a), len(b)
	run := make([]int64, m+1)
	longest := int64(0)
	for i := 1; i <= n; i++ {
		for j := m; j >= 1; j-- {
			if a[i-1] == b[j-1] {
				run[j] = run[j-1] + 1
			} else {
				run[j] = 0
			}
			if run[j] > longest {
				longest = run[j]
			}
		}
	}
	return int64(n+m) - 2*longest
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func word(n int, letters int64, seed *int64) string {
	out := make([]byte, n)
	for i := range out {
		out[i] = byte(97 + nextRandom(seed)%letters)
	}
	return string(out)
}

func main() {
	seed := int64(3135)
	type pair struct{ initial, target string }
	pairs := make([]pair, 0, 10)
	for p := 0; p < 10; p++ {
		letters := int64(2 + 2*p)
		initial := word(1000, letters, &seed)
		target := word(1000, letters, &seed)
		pairs = append(pairs, pair{initial, target})
	}
	check := int64(0)
	for r := 0; r < 5; r++ {
		for _, p := range pairs {
			check = (check*31 + minOperations(p.initial, p.target)) % 1000000007
		}
	}
	fmt.Printf("10 pairs of 1000 letters, 5 rounds: checksum %d\n", check)
}
