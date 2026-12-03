// LeetCode #1859: Sorting the Sentence -- the bench in Go: the ★ arm over
// 1000000 calls on 1000 shuffled sentences of 9 words of 1 to 20 letters,
// built once, each call's sentence drawn from the checksum so far. Each
// call is handed the sentence itself, not a copy.
package main

import (
	"fmt"
	"strconv"
	"strings"
)

func sortSentence(s string) string {
	slots := make([]string, 9)
	count := 0
	for _, word := range strings.Split(s, " ") {
		n := len(word)
		slots[word[n-1]-'1'] = word[:n-1]
		count++
	}
	return strings.Join(slots[:count], " ")
}

var seed int64 = 1859

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	sentences := make([]string, 0, 1000)
	for s := 0; s < 1000; s++ {
		order := []int64{1, 2, 3, 4, 5, 6, 7, 8, 9}
		for k := 8; k > 0; k-- {
			j := nextRandom() % int64(k+1)
			order[k], order[j] = order[j], order[k]
		}
		words := make([]string, 0, 9)
		for _, k := range order {
			var b strings.Builder
			letters := 1 + nextRandom()%20
			for l := int64(0); l < letters; l++ {
				r := nextRandom() % 52
				if r < 26 {
					b.WriteByte(byte(65 + r))
				} else {
					b.WriteByte(byte(71 + r))
				}
			}
			b.WriteString(strconv.FormatInt(k, 10))
			words = append(words, b.String())
		}
		sentences = append(sentences, strings.Join(words, " "))
	}
	var check int64
	for call := int64(0); call < 1000000; call++ {
		out := sortSentence(sentences[(check*7+call)%1000])
		n := len(out)
		check = (check*31 + int64(n) + int64(out[n/2])) % 1000000007
	}
	fmt.Printf("1000000 calls: checksum %d\n", check)
}
