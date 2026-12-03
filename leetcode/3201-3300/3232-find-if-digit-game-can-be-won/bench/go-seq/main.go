// LeetCode #3232 -- Alice takes the side with the larger sum: the
// single-digit numbers or the double-digit ones. She loses only when
// the two sums are equal. O(n)
package main

import "fmt"

func canAliceWin(nums []int64) bool {
	var single, double int64
	for _, x := range nums {
		if x < 10 {
			single += x
		} else {
			double += x
		}
	}
	return single != double
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(3232)
	arrays := make([][]int64, 0, 20000)
	for a := 0; a < 20000; a++ {
		var nums []int64
		if nextRandom(&seed)%2 == 0 {
			for i := 0; i < 100; i++ {
				if nextRandom(&seed)%2 == 0 {
					nums = append(nums, 1+nextRandom(&seed)%9)
				} else {
					nums = append(nums, 10+nextRandom(&seed)%90)
				}
			}
		} else {
			doubles := 1 + nextRandom(&seed)%4
			var owed int64
			for i := int64(0); i < doubles; i++ {
				d := 10 + nextRandom(&seed)%90
				nums = append(nums, d)
				owed += d
			}
			for owed > 0 {
				s := min(5+nextRandom(&seed)%5, owed)
				nums = append(nums, s)
				owed -= s
			}
		}
		arrays = append(arrays, nums)
	}
	var wins, check int64
	for r := 0; r < 50; r++ {
		for _, nums := range arrays {
			won := canAliceWin(nums)
			add := int64(1000)
			if won {
				wins++
				add = int64(len(nums))
			}
			check = (check*31 + add) % 1000000007
		}
	}
	fmt.Printf("20000 arrays, 50 rounds: Alice wins %d, checksum %d\n", wins, check)
}
