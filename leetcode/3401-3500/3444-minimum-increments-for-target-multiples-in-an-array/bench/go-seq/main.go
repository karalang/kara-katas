// LeetCode #3444 bench -- Go: the star arm (subset
// lcm costs, bitmask DP over covered-target masks,
// one element at a time, in-place in
// decreasing-popcount mask order) on 40 random
// cases from the LCG: 1500..2500 elements of
// 1..10000 and 4 targets of 1000..10000. The
// checksum folds in each case's answer. Generation
// is inside the timed region.
package main

import "fmt"

const inf int64 = 1000000000

func gcd(a int64, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func popcount(mask int64) int64 {
	var bits int64
	for mask != 0 {
		bits += mask & 1
		mask >>= 1
	}
	return bits
}

func minimumIncrements(nums []int64, target []int64) int64 {
	m := int64(len(target))
	var bound int64
	for _, t := range target {
		bound += t - 1
	}
	var biggest int64
	for _, x := range nums {
		if x > biggest {
			biggest = x
		}
	}
	limit := bound + biggest + 1
	lcms := make([]int64, 1<<m)
	for mask := range lcms {
		lcms[mask] = 1
	}
	for mask := int64(1); mask < 1<<m; mask++ {
		l := int64(1)
		capped := false
		for j := int64(0); j < m; j++ {
			if mask>>j&1 == 1 {
				t := target[j]
				q := l / gcd(l, t)
				if q > limit/t {
					capped = true
				} else {
					l = q * t
				}
			}
		}
		if capped {
			lcms[mask] = limit + 1
		} else {
			lcms[mask] = l
		}
	}
	full := int64(1<<m) - 1
	order := make([]int64, 0, full+1)
	for pc := m; pc >= 0; pc-- {
		for mask := int64(0); mask <= full; mask++ {
			if popcount(mask) == pc {
				order = append(order, mask)
			}
		}
	}
	dp := make([]int64, full+1)
	for mask := range dp {
		dp[mask] = inf
	}
	dp[0] = 0
	for _, x := range nums {
		if dp[full] == 0 {
			break
		}
		costs := make([]int64, full+1)
		for mask := range costs {
			costs[mask] = inf
		}
		for mask := int64(1); mask <= full; mask++ {
			l := lcms[mask]
			if x == 0 {
				costs[mask] = 0
			} else if l <= limit {
				costs[mask] = (l - x%l) % l
			}
		}
		for _, mask := range order {
			base := dp[mask]
			if base < inf {
				rem := full ^ mask
				sub := rem
				for sub != 0 {
					c := costs[sub]
					if c < inf && base+c < dp[mask|sub] {
						dp[mask|sub] = base + c
					}
					sub = (sub - 1) & rem
				}
			}
		}
	}
	return dp[full]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3444
	var check int64
	for c := 0; c < 40; c++ {
		n := 1500 + nextRandom(&seed)%1001
		nums := make([]int64, 0, n)
		for i := int64(0); i < n; i++ {
			nums = append(nums, 1+nextRandom(&seed)%10000)
		}
		target := make([]int64, 0, 4)
		for j := 0; j < 4; j++ {
			target = append(target, 1000+nextRandom(&seed)%9001)
		}
		check = (check*131 + minimumIncrements(nums, target)) % 1000000007
	}
	fmt.Printf("40 queries: checksum %d\n", check)
}
