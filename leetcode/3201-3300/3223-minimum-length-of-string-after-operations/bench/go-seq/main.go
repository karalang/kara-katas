// LeetCode #3223 -- count each letter: an operation removes two copies
// of one letter and keeps a third between them, so a letter seen c
// times can be brought down to 1 when c is odd and to 2 when c is even
// and not zero, and no lower. The counts kept in an array of 26. O(n)
package main

import (
	"fmt"
	"strings"
)

func minimumLength(s string) int64 {
	var counts [26]int64
	for _, c := range s {
		counts[c-'a']++
	}
	var total int64
	for _, c := range counts {
		if c == 0 {
			continue
		} else if c%2 == 1 {
			total++
		} else {
			total += 2
		}
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func letters(count, alphabet int64, seed *int64) string {
	var b strings.Builder
	for i := int64(0); i < count; i++ {
		b.WriteByte(byte(97 + nextRandom(seed)%alphabet))
	}
	return b.String()
}

func main() {
	seed := int64(3223)
	strs := make([]string, 0, 20)
	for i := 0; i < 20; i++ {
		alphabet := 1 + nextRandom(&seed)%26
		strs = append(strs, letters(200000, alphabet, &seed))
	}
	var total, check int64
	for r := 0; r < 10; r++ {
		for _, s := range strs {
			length := minimumLength(s)
			total += length
			check = (check*31 + length) % 1000000007
		}
	}
	fmt.Printf("20 strings of 200000 letters, 10 rounds: length sum %d, checksum %d\n", total, check)
}
