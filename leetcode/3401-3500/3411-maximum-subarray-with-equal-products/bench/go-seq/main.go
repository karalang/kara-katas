// LeetCode #3411 bench -- Go: the star arm (sliding
// window over pairwise-coprime subarrays, prime-factor
// counts for 2, 3, 5, 7, answer floored at min(n, 2))
// on 400 queries from the LCG, each of length 10000
// with values in 1..10. The checksum folds in each
// answer.
package main

import "fmt"

func maxLength(nums []int64) int64 {
	n := int64(len(nums))
	var counts [8]int64
	var bad int64
	var left int64
	var ans int64
	primes := [4]int64{2, 3, 5, 7}
	for right := int64(0); right < n; right++ {
		for _, p := range primes {
			if nums[right]%p == 0 {
				counts[p]++
				if counts[p] == 2 {
					bad++
				}
			}
		}
		for bad > 0 {
			for _, p := range primes {
				if nums[left]%p == 0 {
					if counts[p] == 2 {
						bad--
					}
					counts[p]--
				}
			}
			left++
		}
		if right-left+1 > ans {
			ans = right - left + 1
		}
	}
	floor := n
	if floor > 2 {
		floor = 2
	}
	if ans < floor {
		ans = floor
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3411
	var check int64
	for q := 0; q < 400; q++ {
		nums := make([]int64, 10000)
		for i := range nums {
			nums[i] = 1 + nextRandom(&seed)%10
		}
		check = (check*131 + maxLength(nums)) % 1000000007
	}
	fmt.Printf("400 queries: checksum %d\n", check)
}
