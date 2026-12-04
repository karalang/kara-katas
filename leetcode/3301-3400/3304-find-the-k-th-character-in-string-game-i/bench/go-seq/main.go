// LeetCode #3304 -- the bench, in Go, the same as character.kara: the
// character at 0-based index k - 1 has been shifted once for every 1 bit
// of k - 1, so the answer is 'a' moved on by that many letters.
package main

import (
	"fmt"
	"math/bits"
)

func kthCharacter(k int64) byte {
	shifts := bits.OnesCount64(uint64(k-1)) % 26
	return byte('a' + shifts)
}

func main() {
	// every k from 1 to 500, the constraints' range, 36000 times over
	var check int64
	for round := 0; round < 36000; round++ {
		for k := int64(1); k <= 500; k++ {
			check = (check*31 + int64(kthCharacter(k))) % 1000000007
		}
	}
	fmt.Printf("36000 rounds of k from 1 to 500: checksum %d\n", check)
}
