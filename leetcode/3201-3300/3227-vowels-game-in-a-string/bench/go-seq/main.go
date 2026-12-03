// LeetCode #3227 -- Alice wins exactly when there is a vowel. With none
// she cannot move. With an odd count she takes the whole string; with an
// even count she takes all but the last vowel, and whatever Bob then
// takes leaves a vowel for her to take with everything else. O(n)
package main

import (
	"fmt"
	"strings"
)

func doesAliceWin(s string) bool {
	for _, c := range s {
		if strings.ContainsRune("aeiou", c) {
			return true
		}
	}
	return false
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	consonants := "bcdfghklmnprstxyz"
	vowels := "aeiou"
	seed := int64(3227)
	strs := make([]string, 0, 20)
	for r := 0; r < 20; r++ {
		at := int64(-1)
		if nextRandom(&seed)%2 == 0 {
			a := nextRandom(&seed)
			at = (a*32768 + nextRandom(&seed)) % 100000
		}
		var b strings.Builder
		for i := int64(0); i < 100000; i++ {
			if i == at {
				b.WriteByte(vowels[nextRandom(&seed)%5])
			} else {
				b.WriteByte(consonants[nextRandom(&seed)%17])
			}
		}
		strs = append(strs, b.String())
	}
	var wins, check int64
	for round := 0; round < 100; round++ {
		for i, s := range strs {
			won := doesAliceWin(s)
			add := int64(0)
			if won {
				wins++
				add = int64(i + 1)
			}
			check = (check*31 + add) % 1000000007
		}
	}
	fmt.Printf("20 strings of 100000 letters, 100 rounds: Alice wins %d, checksum %d\n", wins, check)
}
