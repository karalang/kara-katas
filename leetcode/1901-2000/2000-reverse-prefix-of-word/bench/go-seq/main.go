// LeetCode #2000: Reverse Prefix of Word -- bench, the ★ arm in Go
package main

import "fmt"

func reversePrefix(word string, ch rune) string {
	letters := []rune(word)
	found := -1
	for k, c := range letters {
		if c == ch {
			found = k
			break
		}
	}
	for i, j := 0, found; i < j; i, j = i+1, j-1 {
		letters[i], letters[j] = letters[j], letters[i]
	}
	return string(letters)
}

var seed int64 = 2000

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	alphabet := []rune("abcdefghijklmnopqrstuvwxyz")
	words := make([]string, 10)
	for t := range words {
		letters := make([]rune, 250)
		for i := range letters {
			letters[i] = alphabet[nextRandom()%26]
		}
		words[t] = string(letters)
	}
	var check int64
	for k := 0; k < 1000000; k++ {
		got := reversePrefix(words[check%10], alphabet[check%26])
		check = (check*31 + int64(got[check%250])) % 1000000007
	}
	fmt.Printf("1000000 calls: checksum %d\n", check)
}
