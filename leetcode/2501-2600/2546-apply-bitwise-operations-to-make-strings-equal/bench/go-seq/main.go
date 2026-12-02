// LeetCode #2546 bench, Go: the ★ arm (possible exactly when both
// strings hold a 1 or neither does) over 1000 pairs of 1000-character
// strings, 1000 passes.
package main

import (
	"fmt"
	"strings"
)

var seed int64 = 2546

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func sparse() string {
	var one int64 = -1
	if nextRandom()%4 != 0 {
		one = nextRandom() % 1000
	}
	var b strings.Builder
	for i := int64(0); i < 1000; i++ {
		if i == one {
			b.WriteByte('1')
		} else {
			b.WriteByte('0')
		}
	}
	return b.String()
}

func makeStringsEqual(s, target string) bool {
	return strings.Contains(s, "1") == strings.Contains(target, "1")
}

func main() {
	const n = 1000
	ss := make([]string, n)
	ts := make([]string, n)
	for i := 0; i < n; i++ {
		ss[i] = sparse()
		ts[i] = sparse()
	}
	var check int64
	for pass := int64(0); pass < 1000; pass++ {
		start := check % n
		for i := int64(0); i < n; i++ {
			k := (start + i) % n
			var a int64
			if makeStringsEqual(ss[k], ts[k]) {
				a = 1
			}
			check = (check*31 + a + 100 + pass) % 1000000007
		}
	}
	fmt.Printf("1000 passes over 1000 pairs: checksum %d\n", check)
}
