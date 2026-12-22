// LeetCode #1794 bench -- Go: the star arm (first/last-occurrence
// [26]int64 tables) on 50 rounds of two 200000-char lowercase
// strings drawn from the LCG. String generation is inside the
// timed program, as in every mirror.
package main

import "fmt"

func countQuadruples(first, second []byte) int64 {
	var firstAt, lastAt [26]int64
	for slot := range firstAt {
		firstAt[slot] = -1
		lastAt[slot] = -1
	}
	for i, b := range first {
		slot := b - 'a'
		if firstAt[slot] < 0 {
			firstAt[slot] = int64(i)
		}
	}
	for i, b := range second {
		lastAt[b-'a'] = int64(i)
	}
	var best, count int64
	for slot := 0; slot < 26; slot++ {
		if firstAt[slot] >= 0 && lastAt[slot] >= 0 {
			diff := firstAt[slot] - lastAt[slot]
			if count == 0 || diff < best {
				best = diff
				count = 1
			} else if diff == best {
				count++
			}
		}
	}
	return count
}

func randomString(length int, seed *int64) []byte {
	s := make([]byte, 0, length)
	for i := 0; i < length; i++ {
		*seed = (*seed*1103515245 + 12345) % 2147483648
		s = append(s, byte('a'+(*seed/65536)%26))
	}
	return s
}

func main() {
	var seed int64 = 1794
	var check int64
	for round := 0; round < 50; round++ {
		first := randomString(200000, &seed)
		second := randomString(200000, &seed)
		check = (check*131 + countQuadruples(first, second) + 2) % 1000000007
	}
	fmt.Printf("50 rounds of 200000 chars each: checksum %d\n", check)
}
