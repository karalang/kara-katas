// LeetCode #2555 bench, Go: the ★ arm (a sliding window plus the best
// window ending before it) over 40 cases of 10^5 prizes, 10 passes.
package main

import (
	"fmt"
	"slices"
)

var seed int64 = 2555

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	a := nextRandom()
	return a*32768 + nextRandom()
}

func maximizeWin(prizes []int64, k int64) int64 {
	n := len(prizes)
	best := make([]int64, n+1)
	var answer int64
	left := 0
	for right := 0; right < n; right++ {
		for prizes[right]-prizes[left] > k {
			left++
		}
		window := int64(right - left + 1)
		answer = max(answer, window+best[left])
		best[right+1] = max(best[right], window)
	}
	return answer
}

func main() {
	cases := make([][]int64, 40)
	for c := range cases {
		cases[c] = make([]int64, 100000)
		for i := range cases[c] {
			cases[c][i] = wideRandom()%1000000000 + 1
		}
		slices.Sort(cases[c])
	}
	n := int64(len(cases))
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		start := check % n
		k := 5000 + pass*20000
		for i := int64(0); i < n; i++ {
			a := maximizeWin(cases[(start+i)%n], k)
			check = (check*31 + a + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 40 cases of 100000 prizes: checksum %d\n", check)
}
