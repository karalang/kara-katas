// LeetCode #3045 -- the bench twin of pairs.kara in Go.
package main

import (
	"fmt"
	"strings"
)

type key struct{ front, back byte }

type node struct {
	next map[key]int
	ends int64
}

func countPrefixSuffixPairs(words []string) int64 {
	nodes := []node{{next: make(map[key]int)}}
	count := int64(0)
	for _, w := range words {
		n := len(w)
		at := 0
		for k := 0; k < n; k++ {
			kk := key{w[k], w[n-1-k]}
			child, ok := nodes[at].next[kk]
			if !ok {
				nodes = append(nodes, node{next: make(map[key]int)})
				child = len(nodes) - 1
				nodes[at].next[kk] = child
			}
			at = child
			count += nodes[at].ends
		}
		nodes[at].ends++
	}
	return count
}

var seed int64 = 3045

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size, rounds := 10, 50000, 3
	cases := make([][]string, 0, count)
	for c := 0; c < count; c++ {
		words := make([]string, 0, size)
		for i := 0; i < size; i++ {
			length := 1 + nextRandom()%10
			var b strings.Builder
			for k := int64(0); k < length; k++ {
				if nextRandom()%4 == 0 {
					b.WriteByte('b')
				} else {
					b.WriteByte('a')
				}
			}
			words = append(words, b.String())
		}
		cases = append(cases, words)
	}
	check := int64(0)
	for round := 0; round < rounds; round++ {
		for _, words := range cases {
			check = (check*31 + countPrefixSuffixPairs(words) + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d lists of %d words, %d rounds: checksum %d\n", count, size, rounds, check)
}
