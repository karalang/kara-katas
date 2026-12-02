// LeetCode #2609: Find the Longest Balanced Substring of a Binary String
// -- the ★ arm in Go, benched: the same one pass over the runs, and the
// same workload as balanced.kara.
package main

import "fmt"

func findTheLongestBalancedSubstring(s string) int64 {
	var zeros, ones, best int64
	previous := byte(' ')
	for i := 0; i < len(s); i++ {
		c := s[i]
		if c == '0' {
			if previous == '1' {
				zeros = 0
				ones = 0
			}
			zeros++
		} else {
			ones++
			piece := 2 * min(zeros, ones)
			if piece > best {
				best = piece
			}
		}
		previous = c
	}
	return best
}

var seed int64 = 2609

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const n = 200000
	digits := make([]byte, 0, n)
	digit := byte('0')
	for len(digits) < n {
		run := nextRandom()%20 + 1
		for r := int64(0); r < run && len(digits) < n; r++ {
			digits = append(digits, digit)
		}
		if digit == '0' {
			digit = '1'
		} else {
			digit = '0'
		}
	}
	var check int64
	for pass := int64(0); pass < 100; pass++ {
		for r := 0; r < 10; r++ {
			hi := nextRandom()
			i := (hi*32768 + nextRandom()) % n
			if digits[i] == '0' {
				digits[i] = '1'
			} else {
				digits[i] = '0'
			}
		}
		s := string(digits)
		check = (check*31 + findTheLongestBalancedSubstring(s) + pass) % 1000000007
	}
	fmt.Printf("100 passes over 200000 digits: checksum %d\n", check)
}
