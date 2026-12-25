// Bench for LeetCode #3599: the star arm on
// 8 cases generated in the loop. Each case
// is an array of n = 250 (the constraint
// ceiling) partitioned into k = 75 parts,
// values uniform in 1..1000000000 from the
// LCG seeded 3599 -- state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536 -- two draws combined as
// 1 + (d1 * 32768 + d2) % 1000000000 so the
// values reach the ceiling range a single
// 15-bit draw cannot. Generation is inside
// the timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + ans + 2)
// % 1000000007 and prints "8 cases:
// checksum N".

package main

import "fmt"

func minXor(nums []int64, k int64) int64 {
	n := int64(len(nums))
	if k < 1 || k > n {
		return -1
	}
	pref := make([]int64, n+1)
	for i := int64(0); i < n; i++ {
		pref[i+1] = pref[i] ^ nums[i]
	}
	const inf int64 = 2000000000
	prev := make([]int64, n+1)
	for i := range prev {
		prev[i] = inf
	}
	prev[0] = 0
	for part := int64(1); part <= k; part++ {
		cur := make([]int64, n+1)
		for i := range cur {
			cur[i] = inf
		}
		for i := part; i <= n; i++ {
			best := inf
			for j := part - 1; j < i; j++ {
				cand := prev[j]
				if seg := pref[i] ^ pref[j]; seg > cand {
					cand = seg
				}
				if cand < best {
					best = cand
				}
			}
			cur[i] = best
		}
		prev = cur
	}
	return prev[n]
}

func main() {
	var state int64 = 3599
	var check int64
	for c := 0; c < 8; c++ {
		nums := make([]int64, 0, 250)
		for i := 0; i < 250; i++ {
			state = (state*1103515245 + 12345) % 2147483648
			d1 := state / 65536
			state = (state*1103515245 + 12345) % 2147483648
			d2 := state / 65536
			nums = append(nums, 1+(d1*32768+d2)%1000000000)
		}
		ans := minXor(nums, 75)
		check = (check*131 + ans + 2) % 1000000007
	}
	fmt.Printf("8 cases: checksum %d\n", check)
}
