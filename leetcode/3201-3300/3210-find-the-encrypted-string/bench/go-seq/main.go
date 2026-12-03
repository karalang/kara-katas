// Mirror of encrypted.kara (the ★ arm) and its bench.
package main

import (
	"fmt"
	"strings"
)

func getEncryptedString(s string, k int64) string {
	chars := []rune(s)
	n := int64(len(chars))
	var out strings.Builder
	for i := int64(0); i < n; i++ {
		out.WriteRune(chars[(i+k)%n])
	}
	return out.String()
}

var seed int64 = 3210

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	alphabet := []rune("abcdefghijklmnopqrstuvwxyz")
	var strs []string
	var ks []int64
	for t := 0; t < 1000; t++ {
		letters := make([]rune, 100)
		for i := range letters {
			letters[i] = alphabet[nextRandom()%26]
		}
		strs = append(strs, string(letters))
		ks = append(ks, 1+nextRandom()%10000)
	}
	var total, check int64
	for round := 0; round < 500; round++ {
		for t, s := range strs {
			out := getEncryptedString(s, ks[t])
			d := int64(out[t%100])
			total += d
			check = (check*31 + d) % 1000000007
		}
	}
	fmt.Printf("1000 strings of 100 letters, 500 rounds: letter sum %d, checksum %d\n", total, check)
}
