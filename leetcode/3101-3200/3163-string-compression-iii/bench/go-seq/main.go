// Mirror of compress.kara's bench (the ★ arm).
package main

import (
	"fmt"
	"strings"
)

var seed int64 = 3163

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func compressedString(word string) string {
	n := len(word)
	var comp strings.Builder
	i := 0
	for i < n {
		c := word[i]
		run := 1
		for run < 9 && i+run < n && word[i+run] == c {
			run++
		}
		comp.WriteByte(byte('0' + run))
		comp.WriteByte(c)
		i += run
	}
	return comp.String()
}

func main() {
	words := make([]string, 0, 24)
	for w := int64(0); w < 24; w++ {
		letters := 1 + (w*5)%26
		stay := (w * 37) % 96
		var word strings.Builder
		var c int64
		for k := 0; k < 200000; k++ {
			if nextRandom()%100 >= stay {
				c = nextRandom() % letters
			}
			word.WriteByte(byte('a' + c))
		}
		words = append(words, word.String())
	}
	var total, check int64
	for r := 0; r < 3; r++ {
		for _, word := range words {
			comp := compressedString(word)
			n := int64(len(comp))
			total += n
			check = (check*31 + n + int64(comp[0]) + int64(comp[n/2]) + int64(comp[n-1])) % 1000000007
		}
	}
	fmt.Printf("24 words of 200000 letters, 3 rounds: %d characters, checksum %d\n", total, check)
}
