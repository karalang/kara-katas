// Bench for LeetCode #3618: the star
// arm on 50 queries, each an array of
// 100000 elements generated in the
// loop from the LCG seeded 3618 --
// state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536
// -- continuing across queries. Each
// element is two draws folded as ((r1
// * 32768 + r2) % 2000000001) -
// 1000000000, uniform over [-10^9,
// 10^9]. Generation is inside the
// timed region for every
// implementation. The star arm sieves
// the index range 0..n-1 and folds a
// signed accumulator (+nums[i] at
// prime indices, -nums[i] elsewhere),
// answering its absolute value. The
// sink folds every answer as check =
// (check * 131 + ans % 1000000007) %
// 1000000007 and prints "50 cases:
// checksum N".

package main

import "fmt"

func splitArray(nums []int64) int64 {
	n := len(nums)
	isPrime := make([]bool, n)
	for i := range isPrime {
		isPrime[i] = true
	}
	if n > 0 {
		isPrime[0] = false
	}
	if n > 1 {
		isPrime[1] = false
	}
	for p := 2; p*p < n; p++ {
		if isPrime[p] {
			for j := p * p; j < n; j += p {
				isPrime[j] = false
			}
		}
	}
	var diff int64
	for i := 0; i < n; i++ {
		if isPrime[i] {
			diff += nums[i]
		} else {
			diff -= nums[i]
		}
	}
	if diff < 0 {
		return -diff
	}
	return diff
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3618
	var check int64
	for q := 0; q < 50; q++ {
		nums := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			v := (nextRandom(&state)*32768 +
				nextRandom(&state)) %
				2000000001 - 1000000000
			nums = append(nums, v)
		}
		ans := splitArray(nums)
		check = (check*131 +
			ans%1000000007) % 1000000007
	}
	fmt.Printf("50 cases: checksum %d\n",
		check)
}
