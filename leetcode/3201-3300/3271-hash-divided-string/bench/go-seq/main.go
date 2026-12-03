// LeetCode #3271 -- the bench, in Go, the same as hash.kara: over the
// bytes, block by block, each block's letters summed by their place in
// the alphabet, mod 26, and that place's letter appended.
package main

import (
	"fmt"
	"strings"
)

func stringHash(s string, k int) string {
	var result strings.Builder
	for start := 0; start < len(s); start += k {
		var sum int64
		for i := start; i < start+k; i++ {
			sum += int64(s[i] - 'a')
		}
		result.WriteByte(byte('a' + sum%26))
	}
	return result.String()
}

var seed int64 = 3271

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func fold(text string) int64 {
	var h int64
	for _, c := range text {
		h = (h*31 + int64(c)) % 1000000007
	}
	return h
}

func main() {
	// 200 random strings of 1000 letters, the constraints' most, each
	// hashed with every block length that divides 1000, 16 rounds, all
	// drawn before any is answered
	texts := make([]string, 0, 200)
	for c := 0; c < 200; c++ {
		b := make([]byte, 1000)
		for i := range b {
			b[i] = byte('a' + nextRandom()%26)
		}
		texts = append(texts, string(b))
	}
	divisors := make([]int, 0)
	for k := 1; k <= 1000; k++ {
		if 1000%k == 0 {
			divisors = append(divisors, k)
		}
	}
	var total, check int64
	for round := 0; round < 16; round++ {
		for _, s := range texts {
			for _, k := range divisors {
				h := stringHash(s, k)
				total += int64(len(h))
				check = (check*31 + fold(h)) % 1000000007
			}
		}
	}
	fmt.Printf("200 strings of 1000 letters, 16 block lengths, 16 rounds: hash length sum %d, checksum %d\n", total, check)
}
