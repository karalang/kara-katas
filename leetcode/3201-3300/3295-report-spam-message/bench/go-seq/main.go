// LeetCode #3295 -- the bench, in Go, the same as spam.kara: the banned
// words in a set, and the message words counted against it, stopping at
// the second match.
package main

import (
	"fmt"
	"strings"
)

func reportSpam(message, bannedWords []string) bool {
	banned := make(map[string]struct{})
	for _, word := range bannedWords {
		banned[word] = struct{}{}
	}
	matches := 0
	for _, word := range message {
		if _, ok := banned[word]; ok {
			matches++
			if matches == 2 {
				return true
			}
		}
	}
	return false
}

var seed int64

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wordOf(low, high, letters int64) string {
	length := low + nextRandom()%(high-low+1)
	var b strings.Builder
	for i := int64(0); i < length; i++ {
		b.WriteByte(byte(97 + nextRandom()%letters))
	}
	return b.String()
}

type kase struct{ message, banned []string }

func main() {
	// 28 cases of 100000 message words and 100000 banned words, the
	// constraints' most, the message picked from the first half of a pool
	// of 50000 words of 6 to 15 letters and the banned words from the
	// second, then 0, 1 or 2 banned words copied into the message, all
	// drawn before any is answered; each asked both ways round, in 2
	// rounds
	seed = 3295
	pool := make([]string, 50000)
	for i := range pool {
		pool[i] = wordOf(6, 15, 26)
	}
	cases := []kase{}
	for c := 0; c < 28; c++ {
		message := make([]string, 100000)
		for i := range message {
			message[i] = pool[nextRandom()%25000]
		}
		banned := make([]string, 100000)
		for i := range banned {
			banned[i] = pool[25000+nextRandom()%25000]
		}
		copies := nextRandom() % 3
		for k := int64(0); k < copies; k++ {
			at := (nextRandom()*32768 + nextRandom()) % 100000
			message[at] = banned[nextRandom()%100000]
		}
		cases = append(cases, kase{message, banned})
	}
	var spam, check int64
	for round := 0; round < 2; round++ {
		for _, k := range cases {
			for _, verdict := range []bool{reportSpam(k.message, k.banned), reportSpam(k.banned, k.message)} {
				var v int64
				if verdict {
					v = 1
				}
				spam += v
				check = (check*31 + v + 1) % 1000000007
			}
		}
	}
	fmt.Printf("28 cases of 100000 words, both ways, 2 rounds: %d spam, checksum %d\n", spam, check)
}
