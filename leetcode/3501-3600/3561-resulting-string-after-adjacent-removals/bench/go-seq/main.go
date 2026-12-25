// LeetCode #3561 bench -- Go: the star
// arm (one left-to-right stack pass,
// popping on a consecutive pair) on
// 100000 strings generated in the loop
// from the LCG (seed 3561): length
// 48..80, an alphabet size in {3, 5, 26}
// and a base letter, letters drawn as
// base plus an offset modulo the
// alphabet size (mod 26), so
// cancellations and cascades are
// frequent and the circular pair occurs.
// Generation is inside the timed region
// for every implementation. The checksum
// folds in every result as its length,
// then each letter's value 1..26, every
// step folding as check = (check * 131 +
// got % 1000000007 + 1) % 1000000007.

package main

import "fmt"

func resultingString(s string) string {
	stack := make([]byte, 0, len(s))
	for i := 0; i < len(s); i++ {
		c := s[i]
		if len(stack) > 0 {
			d := int(stack[len(stack)-1]) - int(c)
			if d < 0 {
				d = -d
			}
			if d == 1 || d == 25 {
				stack = stack[:len(stack)-1]
				continue
			}
		}
		stack = append(stack, c)
	}
	return string(stack)
}

func foldCheck(check, got int64) int64 {
	return (check*131 + got%1000000007 + 1) %
		1000000007
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3561
	var check int64
	for c := 0; c < 100000; c++ {
		n := 48 + nextRandom(&seed)%33
		alpha := []int64{3, 5, 26}[nextRandom(&seed)%3]
		base := nextRandom(&seed) % 26
		buf := make([]byte, 0, n)
		for i := int64(0); i < n; i++ {
			v := (base + nextRandom(&seed)%alpha) % 26
			buf = append(buf, byte(97+v))
		}
		got := resultingString(string(buf))
		check = foldCheck(check, int64(len(got)))
		for i := 0; i < len(got); i++ {
			check = foldCheck(check, int64(got[i])-96)
		}
	}
	fmt.Printf("100000 cases: checksum %d\n", check)
}
