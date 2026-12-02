// LeetCode #2950: Number of Divisible Substrings -- Go mirror of
// divisible.kara (★): every start, the substring grown one letter at a
// time with its mapped sum kept as it goes.
package main

import "fmt"

func mapped(c byte) int64 {
	groups := [9]int64{2, 3, 3, 3, 3, 3, 3, 3, 3}
	at := int64(c - 'a')
	digit := int64(1)
	for at >= groups[digit-1] {
		at -= groups[digit-1]
		digit++
	}
	return digit
}

func countDivisibleSubstrings(word string) int64 {
	n := len(word)
	values := make([]int64, n)
	for i := 0; i < n; i++ {
		values[i] = mapped(word[i])
	}
	var count int64
	for start := 0; start < n; start++ {
		var sum int64
		for end := start; end < n; end++ {
			sum += values[end]
			if sum%int64(end-start+1) == 0 {
				count++
			}
		}
	}
	return count
}

var seed int64 = 2950

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 20, 2
	alphabet := "abcdefghijklmnopqrstuvwxyz"
	cases := make([]string, count)
	for c := range cases {
		b := make([]byte, 2000)
		for j := range b {
			b[j] = alphabet[nextRandom()%26]
		}
		cases[c] = string(b)
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, w := range cases {
			check = (check*31 + countDivisibleSubstrings(w) + round) % 1000000007
		}
	}
	fmt.Printf("%d words of 2000 letters, %d rounds: checksum %d\n", count, rounds, check)
}
