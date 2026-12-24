// LeetCode #3514 bench -- Go: the star arm
// (distinct values from a boolean present
// table, a boolean pair-XOR table, then
// the marked pairs walked against every
// distinct value, counting new triple
// XORs with an early stop at 2048) on 50
// random cases of 1500 values in 1..=1500
// from the LCG (seed 3514). Each case has
// roughly 940 distinct values, so the
// pair stage runs about 440000 iterations
// and the triple XORs saturate all 2048
// values. Generation is inside the timed
// region. The checksum folds in each
// answer.
package main

import "fmt"

func uniqueXorTriplets(nums []int64) int64 {
	present := make([]bool, 2048)
	for _, x := range nums {
		present[x] = true
	}
	var distinct []int64
	for v := int64(0); v < 2048; v++ {
		if present[v] {
			distinct = append(distinct, v)
		}
	}
	if len(distinct) == 0 {
		return 0
	}
	pair := make([]bool, 2048)
	for i := 0; i < len(distinct); i++ {
		for j := i; j < len(distinct); j++ {
			pair[distinct[i]^distinct[j]] = true
		}
	}
	triple := make([]bool, 2048)
	var count int64
	for p := int64(0); p < 2048; p++ {
		if pair[p] {
			for _, c := range distinct {
				t := p ^ c
				if !triple[t] {
					triple[t] = true
					count++
				}
			}
			if count == 2048 {
				break
			}
		}
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3514
	var check int64
	for c := 0; c < 50; c++ {
		nums := make([]int64, 1500)
		for i := range nums {
			nums[i] = 1 + nextRandom(&seed)%1500
		}
		got := uniqueXorTriplets(nums)
		check = (check*131 + got%1000000007) % 1000000007
	}
	fmt.Printf("50 random cases: checksum %d\n", check)
}
