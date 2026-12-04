// LeetCode #3354 -- the bench in Go, the ★ arm: one pass with the sum to
// the left of each place and the total; a 0 gives 2 when its sides are
// equal and 1 when they differ by one.
package main

import "fmt"

func countValidSelections(nums []int64) int64 {
	var total int64
	for _, x := range nums {
		total += x
	}
	var left, count int64
	for _, x := range nums {
		if x == 0 {
			switch left - (total - left) {
			case 0:
				count += 2
			case 1, -1:
				count++
			}
		}
		left += x
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 1000 arrays of 100 values, the constraints' most, from 0 to 2, drawn
	// once; then 900 rounds, each setting one place in every array to a
	// new value and answering every array again
	seed := int64(3354)
	arrays := make([][]int64, 1000)
	for j := range arrays {
		arrays[j] = make([]int64, 100)
		for i := range arrays[j] {
			arrays[j][i] = nextRandom(&seed) % 3
		}
	}
	var total, check int64
	for r := 0; r < 900; r++ {
		for j := range arrays {
			arrays[j][(r*37+j)%100] = int64((r + j) % 3)
			got := countValidSelections(arrays[j])
			total += got
			check = (check*31 + got) % 1000000007
		}
	}
	fmt.Printf("900 rounds over 1000 arrays of 100 values: sum %d, checksum %d\n", total, check)
}
