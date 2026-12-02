// LeetCode #1813: Sentence Similarity III -- the bench in Go: the ★ arm
// over 5 * 10^6 calls on 1000 pairs of sentences of up to 20 words, built
// once and drawn from the checksum so far.
package main

import (
	"fmt"
	"strings"
)

func areSentencesSimilar(sentence1, sentence2 string) bool {
	short := strings.Split(sentence1, " ")
	long := strings.Split(sentence2, " ")
	if len(short) > len(long) {
		short, long = long, short
	}
	front := 0
	for front < len(short) && short[front] == long[front] {
		front++
	}
	back := 0
	for back < len(short)-front && short[len(short)-1-back] == long[len(long)-1-back] {
		back++
	}
	return front+back == len(short)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	words := []string{"a", "b", "A"}
	seed := int64(1813)
	pa := make([]string, 0, 1000)
	pb := make([]string, 0, 1000)
	for p := 0; p < 1000; p++ {
		n := 1 + nextRandom(&seed)%20
		long := make([]string, n)
		for k := range long {
			long[k] = words[nextRandom(&seed)%3]
		}
		cut := nextRandom(&seed) % n
		taken := nextRandom(&seed) % (n - cut + 1)
		short := []string{}
		for k := int64(0); k < n; k++ {
			if k < cut || k >= cut+taken {
				short = append(short, long[k])
			}
		}
		if len(short) == 0 {
			short = append(short, long[0])
		}
		if nextRandom(&seed)%2 == 0 {
			at := nextRandom(&seed) % int64(len(short))
			short[at] = words[nextRandom(&seed)%3]
		}
		pa = append(pa, strings.Join(short, " "))
		pb = append(pb, strings.Join(long, " "))
	}
	var check int64
	for call := int64(0); call < 5000000; call++ {
		i := (check + call) % 1000
		var answer bool
		if call%2 == 0 {
			answer = areSentencesSimilar(pa[i], pb[i])
		} else {
			answer = areSentencesSimilar(pb[i], pa[i])
		}
		var v int64 = 2
		if answer {
			v = 1
		}
		check = (check*3 + v) % 1000000007
	}
	fmt.Printf("5000000 calls: checksum %d\n", check)
}
