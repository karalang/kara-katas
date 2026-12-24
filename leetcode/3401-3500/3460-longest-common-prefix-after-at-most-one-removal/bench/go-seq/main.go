// LeetCode #3460 bench -- Go: the star arm (two
// pointers, one skip: matching letters advance both, the
// first mismatch spends the one removal on s[i], a second
// mismatch ends the prefix) on 500 random cases from the
// LCG: t is 6..10 blocks of 2000..4000 copies of one
// letter drawn from a..d, and s is t with one extra
// letter from a..d inserted at a random position, so the
// scan runs the full length of both strings. The checksum
// folds in each answer.
package main

import (
	"bytes"
	"fmt"
)

func longestCommonPrefix(s string, t string) int64 {
	i, j := 0, 0
	removed := false
	for i < len(s) && j < len(t) {
		if s[i] == t[j] {
			i++
			j++
		} else if removed {
			break
		} else {
			removed = true
			i++
		}
	}
	return int64(j)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3460
	var check int64
	for c := 0; c < 500; c++ {
		blocks := 6 + nextRandom(&seed)%5
		var tBuf []byte
		for b := int64(0); b < blocks; b++ {
			letter := byte('a' + nextRandom(&seed)%4)
			length := int(2000 + nextRandom(&seed)%2001)
			tBuf = append(tBuf, bytes.Repeat([]byte{letter}, length)...)
		}
		pos := int(nextRandom(&seed) % int64(len(tBuf)+1))
		ins := byte('a' + nextRandom(&seed)%4)
		sBuf := make([]byte, 0, len(tBuf)+1)
		sBuf = append(sBuf, tBuf[:pos]...)
		sBuf = append(sBuf, ins)
		sBuf = append(sBuf, tBuf[pos:]...)
		check = (check*131 + longestCommonPrefix(string(sBuf), string(tBuf))) % 1000000007
	}
	fmt.Printf("500 random cases: checksum %d\n", check)
}
