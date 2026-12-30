// Bench for LeetCode #3670: the star arm on
// 200 cases generated in the loop. The LCG
// seeded 3670 -- state = (state * 1103515245
// + 12345) % 2147483648 -- continues across
// cases, and each case is 10000 elements,
// each element state % 4095 + 1 after one
// LCG step, so values span 1..4095 and the
// SOS table is 4096 wide: about 25000 DP
// steps against 10000 seeded and queried
// elements per case. Each answer folds into
// the sink as check = (check * 131 + ans) %
// 1000000007. Generation is inside the timed
// region for every implementation. Prints
// "200 cases: checksum N".
//

package main

import "fmt"

func maxProductNoCommonBits(nums []int64) int64 {
	var maxVal int64
	for _, x := range nums {
		if x > maxVal {
			maxVal = x
		}
	}
	var width int64
	for rest := maxVal; rest > 0; rest >>= 1 {
		width++
	}
	size := int64(1) << width
	dp := make([]int64, size)
	for _, x := range nums {
		dp[x] = x
	}
	for bit := int64(0); bit < width; bit++ {
		step := int64(1) << bit
		for base := int64(0); base < size;
			base += 2 * step {
			for mask := base + step;
				mask < base+2*step; mask++ {
				if dp[mask-step] > dp[mask] {
					dp[mask] = dp[mask-step]
				}
			}
		}
	}
	full := size - 1
	var best int64
	for _, x := range nums {
		cand := x * dp[full^x]
		if cand > best {
			best = cand
		}
	}
	return best
}

func main() {
	state := int64(3670)
	var check int64
	for c := 0; c < 200; c++ {
		nums := make([]int64, 0, 10000)
		for i := 0; i < 10000; i++ {
			state = (state*1103515245 +
				12345) % 2147483648
			nums = append(nums,
				state%4095+1)
		}
		ans := maxProductNoCommonBits(nums)
		check = (check*131 + ans) %
			1000000007
	}
	fmt.Printf("200 cases: checksum %d\n",
		check)
}
