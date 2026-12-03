// LeetCode #3290 -- the bench, in Go, the same as score.kara: best[j] is
// the largest score with the first j values of a matched to indices of b
// seen so far; each b[i] extends every stage by one, the stages taken
// from the last down so that b[i] is used at most once.
package main

import (
	"fmt"
	"math"
)

func maxScore(a, b []int64) int64 {
	none := int64(math.MinInt64 / 2)
	best := [5]int64{0, none, none, none, none}
	for _, x := range b {
		for j := 3; j >= 0; j-- {
			best[j+1] = max(best[j+1], best[j]+a[j]*x)
		}
	}
	return best[4]
}

var seed int64

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func valueOf(limit int64) int64 {
	return (nextRandom()*32768+nextRandom())%(2*limit+1) - limit
}

type kase struct{ a, b []int64 }

func main() {
	// 45 cases of b with 100000 values, the constraints' most, and a,
	// everything from -10^5 to 10^5, all drawn before any is answered
	seed = 3290
	cases := []kase{}
	for c := 0; c < 45; c++ {
		a := make([]int64, 4)
		for j := range a {
			a[j] = valueOf(100000)
		}
		b := make([]int64, 100000)
		for i := range b {
			b[i] = valueOf(100000)
		}
		cases = append(cases, kase{a, b})
	}
	var total, check int64
	for _, k := range cases {
		score := maxScore(k.a, k.b)
		total += score
		check = (check*31 + score%1000000007 + 1000000007) % 1000000007
	}
	fmt.Printf("45 cases of 100000 values: score sum %d, checksum %d\n", total, check)
}
