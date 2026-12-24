// LeetCode #3466 bench -- Go: the star arm (the
// three-state Kadane DP) on 200 random cases of
// n = 100000 from the LCG, values in -1000..1000,
// lane1 drawn before lane2 in each case. The checksum
// folds in each answer, negative-safe.
package main

import "fmt"

func maxCoins(lane1 []int64, lane2 []int64) int64 {
	s0 := int64(-4000000000000000000)
	s1 := int64(-4000000000000000000)
	s2 := int64(-4000000000000000000)
	answer := int64(-4000000000000000000)
	for i := range lane1 {
		next0 := lane1[i] + max(s0, 0)
		next1 := lane2[i] + max(max(s0, s1), 0)
		next2 := lane1[i] + max(s1, s2)
		s0 = next0
		s1 = next1
		s2 = next2
		answer = max(max(answer, s0), max(s1, s2))
	}
	return answer
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3466
	var check int64
	for c := 0; c < 200; c++ {
		lane1 := make([]int64, 100000)
		for i := range lane1 {
			lane1[i] = nextRandom(&seed)%2001 - 1000
		}
		lane2 := make([]int64, 100000)
		for i := range lane2 {
			lane2[i] = nextRandom(&seed)%2001 - 1000
		}
		check = ((check*131+maxCoins(lane1, lane2))%1000000007 + 1000000007) % 1000000007
	}
	fmt.Printf("200 random cases: checksum %d\n", check)
}
