// Bench for LeetCode #3659: the star
// arm on 120 cases generated in the
// loop. Each case has n = 25000 values
// drawn from the LCG seeded 3659 --
// state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536 --
// continuing across cases. The first
// draw of a case sets k to 500 or 1000
// by its parity, so the group count is
// 50 or 25; each value is then
// 1 + draw % 1000, so a thousand values
// occur about 25 times each and the
// largest frequency lands near 40:
// at k = 500 the answer is true, at
// k = 1000 false, 57 of the 120 true,
// and either way every element is
// counted before the largest frequency
// is compared, so no case exits early.
// The work is the per-element hash-map
// count, on top of the same generation
// loop every implementation runs.
// Generation is inside the timed region
// for every implementation. The sink
// folds every answer's bit as check =
// (check * 131 + bit) % 1000000007 and
// prints "120 cases: checksum N".

package main

import "fmt"

func partitionArray(nums []int64, k int64) bool {
	n := int64(len(nums))
	if k < 1 || n == 0 || n%k != 0 {
		return false
	}
	counts := make(map[int64]int64)
	for _, x := range nums {
		counts[x]++
	}
	var mx int64
	for _, c := range counts {
		if c > mx {
			mx = c
		}
	}
	return mx <= n/k
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3659)
	var check int64
	for c := 0; c < 120; c++ {
		k := int64(1000)
		if nextRandom(&state)%2 == 0 {
			k = 500
		}
		nums := make([]int64, 0, 25000)
		for i := 0; i < 25000; i++ {
			nums = append(nums,
				1+nextRandom(&state)%1000)
		}
		var bit int64
		if partitionArray(nums, k) {
			bit = 1
		}
		check = (check*131 + bit) % 1000000007
	}
	fmt.Printf("120 cases: checksum %d\n", check)
}
