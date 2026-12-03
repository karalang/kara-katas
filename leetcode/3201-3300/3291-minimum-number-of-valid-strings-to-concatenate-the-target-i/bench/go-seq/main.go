// LeetCode #3291 -- the bench, in Go, the same as valid.kara: the words in
// a trie, walked along the target from every position the fewest pieces
// reach; every node the walk passes ends a piece.
package main

import (
	"fmt"
	"strings"
)

func minValidStrings(words []string, target string) int64 {
	children := make([]int64, 26)
	for i := range children {
		children[i] = -1
	}
	for _, word := range words {
		node := 0
		for i := 0; i < len(word); i++ {
			letter := int(word[i] - 'a')
			if children[node*26+letter] < 0 {
				children[node*26+letter] = int64(len(children) / 26)
				for k := 0; k < 26; k++ {
					children = append(children, -1)
				}
			}
			node = int(children[node*26+letter])
		}
	}
	n := len(target)
	none := int64(n + 1)
	fewest := make([]int64, n+1)
	for i := range fewest {
		fewest[i] = none
	}
	fewest[0] = 0
	for i := 0; i < n; i++ {
		if fewest[i] == none {
			continue
		}
		node := int64(0)
		for j := i; j < n; j++ {
			node = children[node*26+int64(target[j]-'a')]
			if node < 0 {
				break
			}
			fewest[j+1] = min(fewest[j+1], fewest[i]+1)
		}
	}
	if fewest[n] == none {
		return -1
	}
	return fewest[n]
}

var seed int64

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func textOf(length, letters int64) string {
	var b strings.Builder
	for i := int64(0); i < length; i++ {
		b.WriteByte(byte(97 + nextRandom()%letters))
	}
	return b.String()
}

type kase struct {
	words  []string
	target string
}

func main() {
	// 35 cases of 20 words of 1000 letters, 19 a run of 500 to 999 a's
	// and then a's and b's at random and one a b and then the same, and a
	// target of 5000, the constraints' most, of runs of up to 399 a's each
	// ended by a b, so that the walks run long, all drawn before any is
	// answered
	seed = 3291
	cases := []kase{}
	for c := 0; c < 35; c++ {
		words := []string{}
		for w := 0; w < 19; w++ {
			run := 500 + nextRandom()%500
			words = append(words, strings.Repeat("a", int(run))+textOf(1000-run, 2))
		}
		words = append(words, "b"+textOf(999, 2))
		var target strings.Builder
		for target.Len() < 5000 {
			target.WriteString(strings.Repeat("a", int(nextRandom()%400)))
			target.WriteByte('b')
		}
		cases = append(cases, kase{words, target.String()[:5000]})
	}
	var total, check int64
	for _, k := range cases {
		pieces := minValidStrings(k.words, k.target)
		total += pieces
		check = (check*31 + pieces + 1) % 1000000007
	}
	fmt.Printf("35 cases of 20 words and 5000 letters: piece sum %d, checksum %d\n", total, check)
}
