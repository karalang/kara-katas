// LeetCode #3272 -- the bench, in Go, the same as good.kara: every
// palindrome of n digits from its first half as text, those k divides
// gathered by their sorted digits in a map, each multiset counting its
// arrangements with no leading zero.
package main

import (
	"fmt"
	"sort"
	"strconv"
)

func factorial(n int64) int64 {
	result := int64(1)
	for i := int64(1); i <= n; i++ {
		result *= i
	}
	return result
}

func countGoodIntegers(n, k int64) int64 {
	half := (n + 1) / 2
	low := int64(1)
	for i := int64(1); i < half; i++ {
		low *= 10
	}
	seen := make(map[string]struct{})
	for first := low; first < low*10; first++ {
		text := strconv.FormatInt(first, 10)
		runes := []rune(text)
		tail := make([]rune, 0, len(runes))
		for i := len(runes) - 1 - int(n%2); i >= 0; i-- {
			tail = append(tail, runes[i])
		}
		palindrome := text + string(tail)
		value, _ := strconv.ParseInt(palindrome, 10, 64)
		if value%k == 0 {
			digits := []rune(palindrome)
			sort.Slice(digits, func(a, b int) bool { return digits[a] < digits[b] })
			seen[string(digits)] = struct{}{}
		}
	}
	var total int64
	for key := range seen {
		var counts [10]int64
		for _, c := range key {
			counts[c-'0']++
		}
		arrangements := factorial(n)
		for _, c := range counts {
			arrangements /= factorial(c)
		}
		if counts[0] > 0 {
			leading := factorial(n-1) / factorial(counts[0]-1)
			for d := 1; d < 10; d++ {
				leading /= factorial(counts[d])
			}
			arrangements -= leading
		}
		total += arrangements
	}
	return total
}

func main() {
	// every n from 1 to 10 and k from 1 to 9, the constraints' whole
	// range, 3 rounds
	var total, check int64
	for round := 0; round < 3; round++ {
		for n := int64(1); n <= 10; n++ {
			for k := int64(1); k <= 9; k++ {
				count := countGoodIntegers(n, k)
				total += count
				check = (check*31 + count) % 1000000007
			}
		}
	}
	fmt.Printf("90 cases, 3 rounds: count sum %d, checksum %d\n", total, check)
}
