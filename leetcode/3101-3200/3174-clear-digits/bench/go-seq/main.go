// Mirror of digits.kara's bench (the ★ arm).
package main

import "fmt"

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func clearDigits(s string) string {
	kept := make([]byte, 0, len(s))
	for i := 0; i < len(s); i++ {
		c := s[i]
		if c >= '0' && c <= '9' {
			if len(kept) > 0 {
				kept = kept[:len(kept)-1]
			}
		} else {
			kept = append(kept, c)
		}
	}
	return string(kept)
}

func main() {
	seed := int64(3174)
	strings := make([]string, 0, 30000)
	for t := int64(0); t < 30000; t++ {
		letters := 1 + t%26
		digits := t % 50
		s := make([]byte, 0, 100)
		open := 0
		for i := 0; i < 100; i++ {
			if open > 0 && nextRandom(&seed)%100 < digits {
				s = append(s, byte('0'+nextRandom(&seed)%10))
				open--
			} else {
				s = append(s, byte('a'+nextRandom(&seed)%letters))
				open++
			}
		}
		strings = append(strings, string(s))
	}
	total := int64(0)
	check := int64(0)
	for r := 0; r < 12; r++ {
		for _, s := range strings {
			left := clearDigits(s)
			total += int64(len(left))
			for i := 0; i < len(left); i++ {
				check = (check*31 + int64(left[i])) % 1000000007
			}
		}
	}
	fmt.Printf("30000 strings of 100 characters, 12 rounds: %d characters, checksum %d\n", total, check)
}
