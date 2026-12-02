// LeetCode #2957: Remove Adjacent Almost-Equal Characters -- Go mirror
// of almost.kara (★): greedy, the right letter of each almost-equal pair
// changed and the scan jumping past it.
package main

import "fmt"

func removeAlmostEqualCharacters(s []byte) int64 {
	var changes int64
	i := 1
	for i < len(s) {
		d := int64(s[i]) - int64(s[i-1])
		if d >= -1 && d <= 1 {
			changes++
			i += 2
		} else {
			i++
		}
	}
	return changes
}

var seed int64 = 2957

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 200000, 3
	words := make([][]byte, count)
	for c := range words {
		words[c] = make([]byte, 100)
		for p := range words[c] {
			words[c][p] = "abcde"[nextRandom()%5]
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, w := range words {
			check = (check*31 + removeAlmostEqualCharacters(w) + round) % 1000000007
		}
	}
	fmt.Printf("%d words of 100 letters, %d rounds: checksum %d\n", count, rounds, check)
}
