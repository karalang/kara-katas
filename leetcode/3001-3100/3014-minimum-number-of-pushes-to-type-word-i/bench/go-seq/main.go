// LeetCode #3014: Minimum Number of Pushes to Type Word I -- the bench
// twin of pushes.kara: the i-th letter, from 0, costs i / 8 + 1 pushes.
package main

import "fmt"

func minimumPushes(word string) int64 {
	var total int64
	for i := int64(0); i < int64(len(word)); i++ {
		total += i/8 + 1
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, rounds = 200000, 20
	alphabet := "abcdefghijklmnopqrstuvwxyz"
	seed := int64(3014)
	words := make([]string, 0, count)
	for c := 0; c < count; c++ {
		start := nextRandom(&seed) % 26
		n := 1 + nextRandom(&seed)%26
		b := make([]byte, n)
		for i := int64(0); i < n; i++ {
			b[i] = alphabet[(start+i)%26]
		}
		words = append(words, string(b))
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, word := range words {
			check = (check*31 + minimumPushes(word) + round) % 1000000007
		}
	}
	fmt.Printf("%d words, %d rounds: checksum %d\n", count, rounds, check)
}
