// Bench for LeetCode #3587: the star arm on 20
// cases of n = 100000 (the constraint
// ceiling), generated in the loop from the LCG
// (seed 3587, continuing across cases). Each
// case is a uniformly shuffled balanced parity
// sequence -- exactly 50000 evens and 50000
// odds, so both alternating patterns are
// feasible and the displacement sums are large
// (answers around 10^7) -- built by drawing a
// parity per position and forcing the other
// parity once one side runs out. Values are
// distinct: evens are 2, 4, 6, ... and odds
// 1, 3, 5, ... in order of appearance.
// Generation is inside the timed region for
// every implementation. The sink folds every
// answer as check = (check * 131 + (got + 1) %
// 1000000007) % 1000000007 and prints "20
// cases: checksum N".

package main

import "fmt"

func minSwapsParity(nums []int64) int64 {
	n := int64(len(nums))
	var k int64
	var sumEvenFirst int64
	var sumOddFirst int64
	for i, x := range nums {
		if x%2 == 0 {
			d1 := int64(i) - 2*k
			if d1 < 0 {
				d1 = -d1
			}
			sumEvenFirst += d1
			d2 := int64(i) - (2*k + 1)
			if d2 < 0 {
				d2 = -d2
			}
			sumOddFirst += d2
			k++
		}
	}
	var ans int64 = -1
	if k == (n+1)/2 {
		ans = sumEvenFirst
	}
	if k == n/2 {
		if ans == -1 || sumOddFirst < ans {
			ans = sumOddFirst
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3587
	var check int64
	for c := 0; c < 20; c++ {
		nums := make([]int64, 0, 100000)
		var evensLeft int64 = 50000
		var oddsLeft int64 = 50000
		var ev int64
		var od int64
		for i := 0; i < 100000; i++ {
			r := nextRandom(&seed)
			takeEven := r%2 == 0
			if evensLeft == 0 {
				takeEven = false
			}
			if oddsLeft == 0 {
				takeEven = true
			}
			if takeEven {
				ev++
				nums = append(nums, 2*ev)
				evensLeft--
			} else {
				od++
				nums = append(nums, 2*od-1)
				oddsLeft--
			}
		}
		got := minSwapsParity(nums)
		check = (check*131 + (got+1)%1000000007) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
