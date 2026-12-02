// LeetCode #1880: Check if Word Equals Summation of Two Words -- the bench
// in Go: the same ★ algorithm and workload as is_sum_equal.kara.
package main

import (
	"fmt"
	"strconv"
)

var seed int64 = 1880

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func value(word string) int64 {
	var v int64
	for i := 0; i < len(word); i++ {
		v = v*10 + int64(word[i]-'a')
	}
	return v
}

func isSumEqual(a, b, t string) bool {
	return value(a)+value(b) == value(t)
}

func main() {
	triples := make([][3]string, 1000)
	for k := range triples {
		for w := 0; w < 3; w++ {
			n := 1 + nextRandom()%8
			b := make([]byte, n)
			for i := range b {
				b[i] = byte('a' + nextRandom()%10)
			}
			triples[k][w] = string(b)
		}
		if nextRandom()%2 == 0 {
			digits := []byte(strconv.FormatInt(value(triples[k][0])+value(triples[k][1]), 10))
			for i := range digits {
				digits[i] = 'a' + (digits[i] - '0')
			}
			triples[k][2] = string(digits)
		}
	}
	var check int64
	for call := int64(0); call < 10000000; call++ {
		w := triples[(check*7+call)%1000]
		add := int64(1)
		if isSumEqual(w[0], w[1], w[2]) {
			add = 2
		}
		check = (check*31 + add) % 1000000007
	}
	fmt.Printf("10000000 calls: checksum %d\n", check)
}
