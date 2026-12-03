// LeetCode #3267 -- the bench, in Go, the same as pairs.kara: sorted
// ascending, each number lists every value up to two swaps of its own
// digits make, itself included, in a fresh map, and counts how many
// earlier numbers hold one of them from a map of counts.
package main

import (
	"fmt"
	"sort"
	"strconv"
)

func valueOf(digits []int64) int64 {
	var v int64
	for _, d := range digits {
		v = v*10 + d
	}
	return v
}

func reachable(x int64) map[int64]struct{} {
	digits := make([]int64, 0)
	for rest := x; rest > 0; rest /= 10 {
		digits = append(digits, rest%10)
	}
	for i, j := 0, len(digits)-1; i < j; i, j = i+1, j-1 {
		digits[i], digits[j] = digits[j], digits[i]
	}
	d := len(digits)
	values := make(map[int64]struct{})
	values[x] = struct{}{}
	for i := 0; i < d; i++ {
		for j := i + 1; j < d; j++ {
			digits[i], digits[j] = digits[j], digits[i]
			values[valueOf(digits)] = struct{}{}
			for p := 0; p < d; p++ {
				for q := p + 1; q < d; q++ {
					digits[p], digits[q] = digits[q], digits[p]
					values[valueOf(digits)] = struct{}{}
					digits[p], digits[q] = digits[q], digits[p]
				}
			}
			digits[i], digits[j] = digits[j], digits[i]
		}
	}
	return values
}

func countPairs(nums []int64) int64 {
	sorted := append([]int64(nil), nums...)
	sort.Slice(sorted, func(a, b int) bool { return sorted[a] < sorted[b] })
	seen := make(map[int64]int64)
	var pairs int64
	for _, x := range sorted {
		for v := range reachable(x) {
			pairs += seen[v]
		}
		seen[x]++
	}
	return pairs
}

var seed int64 = 3267

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func shuffled(value, swaps int64) int64 {
	text := strconv.FormatInt(value, 10)
	digits := make([]int64, len(text))
	for i, c := range text {
		digits[i] = int64(c - '0')
	}
	n := int64(len(digits))
	for s := int64(0); s < swaps; s++ {
		a := nextRandom() % n
		b := nextRandom() % n
		digits[a], digits[b] = digits[b], digits[a]
	}
	result := valueOf(digits)
	if result == 0 {
		return value
	}
	return result
}

func main() {
	// 10 arrays of 2000 numbers below 10^7, each up to four swaps of one
	// of a handful of 7-digit bases, all drawn before any is answered
	bases := []int64{1234567, 1100220, 1002003, 9876543, 5050505}
	cases := make([][]int64, 0, 10)
	for c := 0; c < 10; c++ {
		nums := make([]int64, 0)
		for i := 0; i < 2000; i++ {
			base := bases[nextRandom()%5]
			s := nextRandom() % 5
			nums = append(nums, shuffled(base, s))
		}
		cases = append(cases, nums)
	}
	var total, check int64
	for _, nums := range cases {
		pairs := countPairs(nums)
		total += pairs
		check = (check*31 + pairs) % 1000000007
	}
	fmt.Printf("10 arrays of 2000 numbers: pair sum %d, checksum %d\n", total, check)
}
