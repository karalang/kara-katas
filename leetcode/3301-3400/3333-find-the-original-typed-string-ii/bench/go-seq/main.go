// LeetCode #3333 -- the bench in Go, the ★ arm: the word cut into runs of
// one letter; the product of the run lengths, less the choices shorter
// than `k`, counted by a table of the letters past one per run, read
// from prefix sums.
package main

import (
	"fmt"
	"strings"
)

const mod = 1000000007

func possibleStringCount(word string, k int64) int64 {
	runs := []int64{}
	var length int64 = 1
	for i := 1; i < len(word); i++ {
		if word[i] == word[i-1] {
			length++
		} else {
			runs = append(runs, length)
			length = 1
		}
	}
	runs = append(runs, length)
	var total int64 = 1
	for _, r := range runs {
		total = total * r % mod
	}
	m := int64(len(runs))
	if m >= k {
		return total
	}
	room := k - m
	ways := make([]int64, room)
	ways[0] = 1
	for _, r := range runs {
		prefix := make([]int64, room+1)
		for j := int64(0); j < room; j++ {
			prefix[j+1] = (prefix[j] + ways[j]) % mod
		}
		for j := int64(0); j < room; j++ {
			low := max(0, j-r+1)
			ways[j] = (prefix[j+1] - prefix[low] + mod) % mod
		}
	}
	var short int64
	for _, w := range ways {
		short = (short + w) % mod
	}
	return (total - short + mod) % mod
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func randomRuns(seed *int64, runs, longest int64) string {
	letters := "abcdefghijklmnopqrstuvwxyz"
	parts := []string{}
	var last int64
	for i := int64(0); i < runs; i++ {
		at := (last + 1 + nextRandom(seed)%25) % 26
		count := 1 + nextRandom(seed)%longest
		parts = append(parts, strings.Repeat(letters[at:at+1], int(count)))
		last = at
	}
	return strings.Join(parts, "")
}

func main() {
	// 36 words of up to 500000 letters, the constraints' most, with `k`
	// 2000, the most, all drawn before any is answered: 20 to 1999 runs,
	// each of 1 to 500000 / runs letters
	seed := int64(3333)
	words := []string{}
	for w := 0; w < 36; w++ {
		runs := 20 + nextRandom(&seed)%1980
		words = append(words, randomRuns(&seed, runs, 500000/runs))
	}
	var total, check int64
	for _, word := range words {
		count := possibleStringCount(word, 2000)
		total += count
		check = (check*31 + count) % 1000000007
	}
	fmt.Printf("%d words of up to 500000 letters: sum %d, checksum %d\n", len(words), total, check)
}
