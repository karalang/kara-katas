// LeetCode #3265 -- sorted ascending, a number is almost equal to an
// earlier, no larger one exactly when one swap of its own digits (or
// none) gives it: the larger has at least as many digits, and a swap
// that moves a 0 to the front shortens it. So each number lists every
// value its single swaps make, itself included, and counts how many
// earlier numbers hold one of them. O(n log n + n d^2)

package main

import (
	"fmt"
	"sort"
	"strconv"
)

func swaps(x int64) map[int64]struct{} {
	// x and every value one exchange of two of its digits makes
	digits := []byte(strconv.FormatInt(x, 10))
	values := map[int64]struct{}{x: {}}
	for i := 0; i < len(digits); i++ {
		for j := i + 1; j < len(digits); j++ {
			swapped := append([]byte(nil), digits...)
			swapped[i], swapped[j] = swapped[j], swapped[i]
			v, _ := strconv.ParseInt(string(swapped), 10, 64)
			values[v] = struct{}{}
		}
	}
	return values
}

func countPairs(nums []int64) int64 {
	sorted := append([]int64(nil), nums...)
	sort.Slice(sorted, func(a, b int) bool { return sorted[a] < sorted[b] })
	seen := map[int64]int64{}
	pairs := int64(0)
	for _, x := range sorted {
		for v := range swaps(x) {
			pairs += seen[v]
		}
		seen[x]++
	}
	return pairs
}

var seed int64 = 3265

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func shuffled(value, swapsWanted int64) int64 {
	// value with up to swapsWanted random pairs of its digits exchanged,
	// its leading zeros then dropped; never 0
	text := strconv.FormatInt(value, 10)
	digits := make([]int64, 0, len(text))
	for _, c := range text {
		digits = append(digits, int64(c-'0'))
	}
	for s := int64(0); s < swapsWanted; s++ {
		a := nextRandom() % int64(len(digits))
		b := nextRandom() % int64(len(digits))
		digits[a], digits[b] = digits[b], digits[a]
	}
	result := int64(0)
	for _, d := range digits {
		result = result*10 + d
	}
	if result == 0 {
		return value
	}
	return result
}

func main() {
	// 4500 arrays of 100 numbers, the constraints' most, each number 0
	// to 2 random swaps of one of four 7-digit bases, all drawn before any
	// is answered
	bases := []int64{1000000, 1020304, 1234567, 9876500}
	cases := make([][]int64, 0, 4500)
	for c := 0; c < 4500; c++ {
		nums := make([]int64, 0, 100)
		for i := 0; i < 100; i++ {
			b := bases[nextRandom()%4]
			w := nextRandom() % 3
			nums = append(nums, shuffled(b, w))
		}
		cases = append(cases, nums)
	}
	total, check := int64(0), int64(0)
	for _, nums := range cases {
		pairs := countPairs(nums)
		total += pairs
		check = (check*31 + pairs) % 1000000007
	}
	fmt.Printf("4500 arrays of 100 numbers: pair sum %d, checksum %d\n", total, check)
}
