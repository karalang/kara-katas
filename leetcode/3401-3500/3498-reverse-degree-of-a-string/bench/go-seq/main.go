// LeetCode #3498 bench -- Go: the star arm (one
// pass, each term the 1-based index times the
// reversed-alphabet position 'z' - ch + 1) on
// 5000 random strings of length 1000 (the
// constraint maximum) over the full alphabet
// from the LCG (seed 3498). Generation is inside
// the timed region. The checksum folds in each
// answer.
package main

import "fmt"

func reverseDegree(s []byte) int64 {
	var total int64
	for i, ch := range s {
		total += int64(i+1) * int64('z'-ch+1)
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3498
	var check int64
	for c := 0; c < 5000; c++ {
		s := make([]byte, 1000)
		for i := range s {
			s[i] = byte('a' + nextRandom(&seed)%26)
		}
		check = (check*131 + reverseDegree(s)) % 1000000007
	}
	fmt.Printf("5000 random cases: checksum %d\n", check)
}
