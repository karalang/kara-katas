// LeetCode #3039: Apply Operations to Make String Empty -- the bench
// twin of empty.kara: the counts found in one pass, then a second pass
// keeps each letter of the largest count at its last place, in order.
package main

import "fmt"

func lastNonEmptyString(s string) string {
	var count, last [26]int
	for i := 0; i < len(s); i++ {
		count[s[i]-'a']++
		last[s[i]-'a'] = i
	}
	most := 0
	for _, c := range count {
		most = max(most, c)
	}
	answer := make([]byte, 0, 26)
	for i := 0; i < len(s); i++ {
		k := s[i] - 'a'
		if count[k] == most && last[k] == i {
			answer = append(answer, s[i])
		}
	}
	return string(answer)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, size, rounds = 10, 500000, int64(12)
	const alphabet = "abcdefghijklmnopqrstuvwxyz"
	seed := int64(3039)
	cases := make([]string, count)
	for c := range cases {
		b := make([]byte, size)
		for i := range b {
			b[i] = alphabet[nextRandom(&seed)%26]
		}
		cases[c] = string(b)
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, s := range cases {
			answer := lastNonEmptyString(s)
			for i := 0; i < len(answer); i++ {
				check = (check*31 + int64(answer[i])) % 1000000007
			}
			check = (check*31 + int64(len(answer)) + round) % 1000000007
		}
	}
	fmt.Printf("%d strings of %d letters, %d rounds: checksum %d\n", count, size, rounds, check)
}
