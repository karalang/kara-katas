// bench: LeetCode #1935 Maximum Number of Words You Can Type, the ★ arm in
// Go, with a map for the set of broken letters. The same workload as
// can_be_typed_words.kara.
package main

import (
	"fmt"
	"strings"
)

func canBeTypedWords(text, brokenLetters string) int64 {
	broken := make(map[rune]bool)
	for _, c := range brokenLetters {
		broken[c] = true
	}
	var count int64
	for _, w := range strings.Split(text, " ") {
		typed := true
		for _, c := range w {
			if broken[c] {
				typed = false
				break
			}
		}
		if typed {
			count++
		}
	}
	return count
}

var seed int64 = 1935

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomText(most, longest, m int64) string {
	words := []string{}
	var length int64
	for {
		room := most
		if length > 0 {
			room = most - length - 1
		}
		if room < 1 {
			break
		}
		n := 1 + nextRandom()%longest
		if n > room {
			n = room
		}
		w := make([]byte, n)
		for i := range w {
			w[i] = byte('a' + nextRandom()%m)
		}
		if length == 0 {
			length += n
		} else {
			length += n + 1
		}
		words = append(words, string(w))
	}
	return strings.Join(words, " ")
}

func randomBroken(k int64) string {
	letters := make([]byte, 26)
	for i := range letters {
		letters[i] = byte('a' + i)
	}
	for i := 25; i >= 1; i-- {
		j := nextRandom() % int64(i+1)
		letters[i], letters[j] = letters[j], letters[i]
	}
	return string(letters[:k])
}

func main() {
	texts := []string{}
	for i := 0; i < 10; i++ {
		texts = append(texts, randomText(10000, 7, 26))
	}
	var check int64
	for call := 0; call < 5000; call++ {
		broken := randomBroken(check % 9)
		check = (check*31 + canBeTypedWords(texts[check%10], broken) + 1) % 1000000007
	}
	fmt.Printf("5000 calls: checksum %d\n", check)
}
