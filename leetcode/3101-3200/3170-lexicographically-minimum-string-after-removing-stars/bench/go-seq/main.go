// Mirror of stars.kara's bench (the ★ arm).
package main

import "fmt"

var seed int64 = 3170

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func clearStars(s string) string {
	chars := []rune(s)
	stacks := make([][]int, 26)
	gone := make([]bool, len(chars))
	for i, c := range chars {
		if c == '*' {
			gone[i] = true
			for letter := 0; letter < 26; letter++ {
				if k := len(stacks[letter]); k > 0 {
					gone[stacks[letter][k-1]] = true
					stacks[letter] = stacks[letter][:k-1]
					break
				}
			}
		} else {
			stacks[c-'a'] = append(stacks[c-'a'], i)
		}
	}
	left := make([]rune, 0, len(chars))
	for i, c := range chars {
		if !gone[i] {
			left = append(left, c)
		}
	}
	return string(left)
}

func main() {
	strings := make([]string, 0, 24)
	for t := int64(0); t < 24; t++ {
		letters := 1 + (t*5)%26
		stars := 2 * t
		s := make([]byte, 0, 100000)
		open := 0
		for i := 0; i < 100000; i++ {
			if open > 0 && nextRandom()%100 < stars {
				s = append(s, '*')
				open--
			} else {
				s = append(s, byte('a'+nextRandom()%letters))
				open++
			}
		}
		strings = append(strings, string(s))
	}
	var total, check int64
	for r := 0; r < 8; r++ {
		for _, s := range strings {
			left := clearStars(s)
			total += int64(len(left))
			for i := 0; i < len(left); i++ {
				check = (check*31 + int64(left[i])) % 1000000007
			}
		}
	}
	fmt.Printf("24 strings of 100000 characters, 8 rounds: %d characters left, checksum %d\n", total, check)
}
