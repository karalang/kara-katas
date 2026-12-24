// LeetCode #1999 bench -- Go: the star arm (breadth-first
// search over the candidate values, seeded with the distinct
// nonzero digits in ascending order, children appended in
// ascending digit order within the 2147483647 cap) on 20000
// random cases from the LCG: k in 1..1000, both digits in 0..9.
// The checksum folds in got + 1, so a -1 answer contributes 0.
package main

import "fmt"

func smallestGreaterMultipleTwoDigits(k, digit1, digit2 int64) int64 {
	lo := digit1
	hi := digit2
	if digit2 < digit1 {
		lo, hi = digit2, digit1
	}
	digits := []int64{lo}
	if hi != lo {
		digits = append(digits, hi)
	}
	var queue []int64
	for _, d := range digits {
		if d != 0 {
			queue = append(queue, d)
		}
	}
	for head := 0; head < len(queue); head++ {
		v := queue[head]
		if v > k && v%k == 0 {
			return v
		}
		for _, d := range digits {
			next := v*10 + d
			if next <= 2147483647 {
				queue = append(queue, next)
			}
		}
	}
	return -1
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 1999
	var check int64
	for i := 0; i < 20000; i++ {
		k := 1 + nextRandom(&seed)%1000
		d1 := nextRandom(&seed) % 10
		d2 := nextRandom(&seed) % 10
		got := smallestGreaterMultipleTwoDigits(k, d1, d2)
		check = (check*131 + got + 1) % 1000000007
	}
	fmt.Printf("20000 random cases: checksum %d\n", check)
}
