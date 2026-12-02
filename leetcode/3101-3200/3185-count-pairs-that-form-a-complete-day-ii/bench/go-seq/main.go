// Mirror of day.kara's bench (the ★ arm).
package main

import "fmt"

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func countCompleteDayPairs(hours []int64) int64 {
	var seen [24]int64
	pairs := int64(0)
	for _, h := range hours {
		r := h % 24
		pairs += seen[(24-r)%24]
		seen[r]++
	}
	return pairs
}

func main() {
	seed := int64(3185)
	arrays := make([][]int64, 0, 3)
	for a := 0; a < 3; a++ {
		hours := make([]int64, 500000)
		for i := range hours {
			r := nextRandom(&seed) * 32768
			r += nextRandom(&seed)
			hours[i] = 1 + r%1000000000
		}
		arrays = append(arrays, hours)
	}
	total := int64(0)
	check := int64(0)
	for round := 0; round < 32; round++ {
		for _, hours := range arrays {
			pairs := countCompleteDayPairs(hours)
			total += pairs
			check = (check*31 + pairs) % 1000000007
		}
	}
	fmt.Printf("3 arrays of 500000 hours, 32 rounds: pair sum %d, checksum %d\n", total, check)
}
