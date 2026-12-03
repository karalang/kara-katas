// LeetCode #2697: Lexicographically Smallest Palindrome -- the ★ arm in
// Go, benched: two indices walk in from the ends and each mirrored pair
// becomes the smaller letter, the same workload as palindrome.kara.
package main

import "fmt"

func makeSmallestPalindrome(s string) string {
	letters := []rune(s)
	i, j := 0, len(letters)-1
	for i < j {
		m := letters[i]
		if letters[j] < m {
			m = letters[j]
		}
		letters[i] = m
		letters[j] = m
		i++
		j--
	}
	return string(letters)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func place(seed *int64, n int64) int64 {
	a := nextRandom(seed)
	b := nextRandom(seed)
	return (a*32768 + b) % n
}

func main() {
	n := int64(100000)
	alphabet := []rune("abcdefghijklmnopqrstuvwxyz")
	seed := int64(2697)
	letters := make([]rune, n)
	for i := range letters {
		letters[i] = alphabet[place(&seed, 26)]
	}
	check := int64(0)
	for p := int64(0); p < 1000; p++ {
		for k := 0; k < 1000; k++ {
			at := place(&seed, n)
			letters[at] = alphabet[place(&seed, 26)]
		}
		answer := []byte(makeSmallestPalindrome(string(letters)))
		for k := 0; k < 100; k++ {
			check = (check*31 + int64(answer[place(&seed, n)])) % 1000000007
		}
		check = (check + p) % 1000000007
	}
	fmt.Printf("1000 passes over %d letters: checksum %d\n", n, check)
}
