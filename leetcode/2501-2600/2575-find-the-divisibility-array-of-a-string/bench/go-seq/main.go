// LeetCode #2575: Find the Divisibility Array of a String -- the ★ arm's
// running remainder, benched; mirrors divisibility.kara.
package main

import "fmt"

func divisibilityArray(word string, m int64) []int64 {
	var rest int64
	div := make([]int64, 0)
	for i := 0; i < len(word); i++ {
		rest = (rest*10 + int64(word[i]-'0')) % m
		if rest == 0 {
			div = append(div, 1)
		} else {
			div = append(div, 0)
		}
	}
	return div
}

var seed int64 = 2575

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	words := make([]string, 100)
	for a := range words {
		b := make([]byte, 5000)
		for i := range b {
			b[i] = byte('0' + nextRandom()%10)
		}
		words[a] = string(b)
	}
	count := int64(len(words))
	var check int64
	for pass := int64(0); pass < 200; pass++ {
		start := check % count
		for i := int64(0); i < count; i++ {
			m := nextRandom()%1000 + 1
			div := divisibilityArray(words[(start+i)%count], m)
			var sum int64
			for j, d := range div {
				sum += d * int64(j+1)
			}
			check = (check*31 + sum + pass) % 1000000007
		}
	}
	fmt.Printf("200 passes over 100 words of 5000 digits: checksum %d\n", check)
}
