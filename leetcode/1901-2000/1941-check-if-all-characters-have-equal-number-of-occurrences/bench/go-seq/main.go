package main

import "fmt"

func areOccurrencesEqual(s string) bool {
	var counts [26]int64
	for i := 0; i < len(s); i++ {
		counts[s[i]-'a']++
	}
	seen := int64(0)
	for _, c := range counts {
		if c == 0 {
			continue
		}
		if seen != 0 && c != seen {
			return false
		}
		seen = c
	}
	return true
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(1941)
	strings := make([]string, 0, 10)
	for i := 0; i < 5; i++ {
		k := 2 + 5*i
		chars := make([]byte, 0, 1000)
		for m := 0; m < 1000/k; m++ {
			for c := 0; c < k; c++ {
				chars = append(chars, byte('a'+c))
			}
		}
		for j := len(chars) - 1; j >= 1; j-- {
			r := nextRandom(&seed) % int64(j+1)
			chars[j], chars[r] = chars[r], chars[j]
		}
		strings = append(strings, string(chars))
		if chars[0] == 'a' {
			chars[0] = 'b'
		} else {
			chars[0] = 'a'
		}
		strings = append(strings, string(chars))
	}
	check := int64(0)
	for i := 0; i < 100000; i++ {
		got := int64(1)
		if areOccurrencesEqual(strings[check%10]) {
			got = 2
		}
		check = (check*31 + got) % 1000000007
	}
	fmt.Printf("100000 calls: checksum %d\n", check)
}
