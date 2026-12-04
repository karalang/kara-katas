// LeetCode #1759: Count Number of Homogenous Substrings -- the bench in Go,
// mirroring count_homogenous.kara: one pass keeping the length of the run
// so far.
package main

import (
	"fmt"
	"strings"
)

const mod = 1000000007

func countHomogenous(s string) int32 {
	count, run := int64(0), int64(0)
	for i := 0; i < len(s); i++ {
		if i > 0 && s[i] == s[i-1] {
			run++
		} else {
			run = 1
		}
		count = (count + run) % mod
	}
	return int32(count)
}

func main() {
	seed := int64(1759)
	list := make([]string, 0, 1000)
	for j := 0; j < 1000; j++ {
		seed = (seed*1103515245 + 12345) % 2147483648
		n := 1 + (seed/65536*32768+seed/65536)%100000
		seed = (seed*1103515245 + 12345) % 2147483648
		stay := seed / 65536 % 101
		var b strings.Builder
		last := byte('a')
		for i := int64(0); i < n; i++ {
			seed = (seed*1103515245 + 12345) % 2147483648
			if i == 0 || seed/65536%100 >= stay {
				seed = (seed*1103515245 + 12345) % 2147483648
				last = byte(97 + seed/65536%26)
			}
			b.WriteByte(last)
		}
		list = append(list, b.String())
	}
	check := int64(0)
	for call := int64(0); call < 6000; call++ {
		s := list[(check+call*7919)%1000]
		check = (check*31 + int64(countHomogenous(s))) % 1000000007
	}
	fmt.Printf("6000 calls over 1000 strings: checksum %d\n", check)
}
