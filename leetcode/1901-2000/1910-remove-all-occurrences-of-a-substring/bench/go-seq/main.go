// LeetCode #1910 bench -- Go: the star arm (stack of bytes, suffix
// compare and truncate) on 200 rounds of 20000 chars over the
// alphabet abc from the LCG, part "abc".
package main

import "fmt"

func removeOccurrences(s []byte, part []byte) []byte {
	stack := make([]byte, 0, len(s))
	for _, c := range s {
		stack = append(stack, c)
		if len(stack) >= len(part) {
			matches := true
			for i := range part {
				if stack[len(stack)-len(part)+i] != part[i] {
					matches = false
					break
				}
			}
			if matches {
				stack = stack[:len(stack)-len(part)]
			}
		}
	}
	return stack
}

func main() {
	var seed int64 = 1910
	var check int64
	part := []byte("abc")
	for round := 0; round < 200; round++ {
		s := make([]byte, 20000)
		for i := range s {
			seed = (seed*1103515245 + 12345) % 2147483648
			s[i] = byte('a' + (seed/65536)%3)
		}
		got := removeOccurrences(s, part)
		check = (check*131 + int64(len(got))) % 1000000007
		for _, c := range got {
			check = (check*131 + int64(c)) % 1000000007
		}
	}
	fmt.Printf("200 rounds of 20000 chars: checksum %d\n", check)
}
