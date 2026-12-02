// LeetCode #1974 bench: 100 words of 100 random letters drawn once; then
// 1.5 * 10^6 calls of the ★ arm, each on the word the checksum so far picks.

package main

import "fmt"

func minTimeToType(word string) int64 {
	// the pointer turned the shorter way round the circle from each letter
	// to the next, starting at `a`, and one second to type each letter
	at := 'a'
	var seconds int64
	for _, c := range word {
		d := int64(c - at)
		if d < 0 {
			d = -d
		}
		seconds += min(d, 26-d) + 1
		at = c
	}
	return seconds
}

var seed int64 = 1974

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	words := make([]string, 100)
	for k := range words {
		w := make([]byte, 100)
		for i := range w {
			w[i] = byte('a' + nextRandom()%26)
		}
		words[k] = string(w)
	}
	var check int64
	for r := 0; r < 1500000; r++ {
		check = (check*31 + minTimeToType(words[check%100])) % 1000000007
	}
	fmt.Printf("1500000 calls: checksum %d\n", check)
}
