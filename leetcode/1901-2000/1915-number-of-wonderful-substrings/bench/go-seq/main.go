// LeetCode #1915: Number of Wonderful Substrings --
// the bench in Go: the ★ arm over 300 calls, as wonderful_substrings.kara.
package main

import "fmt"

func wonderfulSubstrings(word string) int64 {
	var seen [1024]int64
	seen[0] = 1
	mask := 0
	var total int64
	for i := 0; i < len(word); i++ {
		mask ^= 1 << (word[i] - 'a')
		total += seen[mask]
		for bit := 0; bit < 10; bit++ {
			total += seen[mask^(1<<bit)]
		}
		seen[mask]++
	}
	return total
}

var seed int64 = 1915

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	words := make([]string, 20)
	for w := range words {
		b := make([]byte, 100000)
		for k := range b {
			b[k] = byte('a' + nextRandom()%10)
		}
		words[w] = string(b)
	}
	var check int64
	for i := int64(0); i < 300; i++ {
		count := wonderfulSubstrings(words[(check+i)%20])
		check = (check*31 + count) % 1000000007
	}
	fmt.Printf("300 calls: checksum %d\n", check)
}
