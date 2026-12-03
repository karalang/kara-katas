// LeetCode #3292 -- the bench, in Go, the same as valid.kara: an
// Aho-Corasick automaton over the words gives the longest valid string
// ending at each position of the target, and from the end the longest
// last piece is taken each time.
package main

import (
	"fmt"
	"strings"
)

func minValidStrings(words []string, target string) int64 {
	next := make([]int64, 26)
	for i := range next {
		next[i] = -1
	}
	depth := []int64{0}
	for _, word := range words {
		node := 0
		for i := 0; i < len(word); i++ {
			letter := int(word[i] - 'a')
			if next[node*26+letter] < 0 {
				next[node*26+letter] = int64(len(depth))
				depth = append(depth, depth[node]+1)
				for k := 0; k < 26; k++ {
					next = append(next, -1)
				}
			}
			node = int(next[node*26+letter])
		}
	}
	link := make([]int64, len(depth))
	queue := []int64{}
	for letter := 0; letter < 26; letter++ {
		if next[letter] < 0 {
			next[letter] = 0
		} else {
			queue = append(queue, next[letter])
		}
	}
	for head := 0; head < len(queue); head++ {
		node := queue[head]
		for letter := int64(0); letter < 26; letter++ {
			child := next[node*26+letter]
			if child < 0 {
				next[node*26+letter] = next[link[node]*26+letter]
			} else {
				link[child] = next[link[node]*26+letter]
				queue = append(queue, child)
			}
		}
	}
	n := len(target)
	ending := make([]int64, n)
	state := int64(0)
	for j := 0; j < n; j++ {
		state = next[state*26+int64(target[j]-'a')]
		ending[j] = depth[state]
	}
	var pieces int64
	at := n
	for at > 0 {
		if ending[at-1] == 0 {
			return -1
		}
		at -= int(ending[at-1])
		pieces++
	}
	return pieces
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
	// 12 cases of 20 words of 5000 letters over a and b, the
	// constraints' most, and a target of 50000 made of prefixes of 100 to
	// 4999 letters of the words, all drawn before any is answered
	seed = 3292
	cases := []kase{}
	for c := 0; c < 12; c++ {
		words := []string{}
		for w := 0; w < 20; w++ {
			words = append(words, textOf(5000, 2))
		}
		var target strings.Builder
		for target.Len() < 50000 {
			word := words[nextRandom()%20]
			length := 100 + nextRandom()%4900
			target.WriteString(word[:length])
		}
		cases = append(cases, kase{words, target.String()[:50000]})
	}
	var total, check int64
	for _, k := range cases {
		pieces := minValidStrings(k.words, k.target)
		total += pieces
		check = (check*31 + pieces + 1) % 1000000007
	}
	fmt.Printf("12 cases of 20 words and 50000 letters: piece sum %d, checksum %d\n", total, check)
}
