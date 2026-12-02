// LeetCode #1959 bench: ten lists of 200 random counts up to 10^6 built
// once, then 400 calls of the ★ arm, each on the list and with the 1 to 25
// resizes the checksum so far picks.

package main

import (
	"fmt"
	"math"
)

// `best[j][i]` is the least waste over the first `i` times in `j`
// stretches, the last stretch grown backward with its largest and sum
func minSpaceWastedKResizing(nums []int64, k int) int64 {
	n := len(nums)
	unreachable := int64(math.MaxInt64)
	best := make([][]int64, k+2)
	for j := range best {
		best[j] = make([]int64, n+1)
		for i := range best[j] {
			best[j][i] = unreachable
		}
	}
	best[0][0] = 0
	for j := 1; j < k+2; j++ {
		for i := 1; i < n+1; i++ {
			largest, sum := int64(0), int64(0)
			l := i
			for l > 0 {
				l--
				largest = max(largest, nums[l])
				sum += nums[l]
				if best[j-1][l] != unreachable {
					best[j][i] = min(best[j][i], best[j-1][l]+largest*int64(i-l)-sum)
				}
			}
		}
	}
	answer := unreachable
	for j := 1; j < k+2; j++ {
		answer = min(answer, best[j][n])
	}
	return answer
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(1959)
	lists := make([][]int64, 0, 10)
	for t := 0; t < 10; t++ {
		nums := make([]int64, 0, 200)
		for i := 0; i < 200; i++ {
			a := nextRandom(&seed)
			b := nextRandom(&seed)
			nums = append(nums, 1+(a*32768+b)%1000000)
		}
		lists = append(lists, nums)
	}
	check := int64(0)
	for c := 0; c < 400; c++ {
		k := int(1 + check%25)
		check = (check*31 + minSpaceWastedKResizing(lists[check%10], k)) % 1000000007
	}
	fmt.Printf("400 calls: checksum %d\n", check)
}
