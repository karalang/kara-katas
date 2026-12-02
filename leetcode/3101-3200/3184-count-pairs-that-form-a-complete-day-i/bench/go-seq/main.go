// Mirror of day.kara's bench (the ★ arm).
package main

import "fmt"

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func countCompleteDayPairs(hours []int64) int64 {
	n := len(hours)
	pairs := int64(0)
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			if (hours[i]+hours[j])%24 == 0 {
				pairs++
			}
		}
	}
	return pairs
}

func main() {
	seed := int64(3184)
	arrays := make([][]int64, 0, 15000)
	for a := 0; a < 15000; a++ {
		hours := make([]int64, 100)
		for i := range hours {
			r := nextRandom(&seed) * 32768
			r += nextRandom(&seed)
			hours[i] = 1 + r%1000000000
		}
		arrays = append(arrays, hours)
	}
	total := int64(0)
	check := int64(0)
	for _, hours := range arrays {
		pairs := countCompleteDayPairs(hours)
		total += pairs
		check = (check*31 + pairs) % 1000000007
	}
	fmt.Printf("15000 arrays of 100 hours: pair sum %d, checksum %d\n", total, check)
}
