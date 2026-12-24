// LeetCode #1933 bench -- Go: the star arm (run-length index scan)
// on 200 rounds of run-structured strings of at least 50000 chars
// from the LCG. Each round's first run is 2 mod 3 (length 2, 5 or 8)
// when a drawn flag is set and 0 mod 3 (3, 6 or 9) otherwise, and
// every later run is 0 mod 3, with digits cycling 0..9 so runs never
// merge -- so the answer is exactly the flag, and the checksum
// varies from round to round.
package main

import "fmt"

func isDecomposable(s []byte) bool {
	n := len(s)
	var twos int64
	var bad int64
	i := 0
	for i < n {
		j := i + 1
		for j < n && s[j] == s[i] {
			j++
		}
		run := int64(j - i)
		if run%3 == 1 {
			bad = 1
		}
		if run%3 == 2 {
			twos++
		}
		i = j
	}
	return bad == 0 && twos == 1
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func benchString(seed *int64) []byte {
	flag := nextRandom(seed) % 2
	first := [3]int64{3, 6, 9}
	if flag == 1 {
		first = [3]int64{2, 5, 8}
	}
	rest := [3]int64{3, 6, 9}
	var s []byte
	var digit int64
	run := first[nextRandom(seed)%3]
	for k := int64(0); k < run; k++ {
		s = append(s, byte('0'+digit))
	}
	digit = (digit + 1) % 10
	for len(s) < 50000 {
		run = rest[nextRandom(seed)%3]
		for k := int64(0); k < run; k++ {
			s = append(s, byte('0'+digit))
		}
		digit = (digit + 1) % 10
	}
	return s
}

func main() {
	var seed int64 = 1933
	var check int64
	for round := 0; round < 200; round++ {
		s := benchString(&seed)
		var got int64
		if isDecomposable(s) {
			got = 1
		}
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200 rounds of 50000-char strings: checksum %d\n", check)
}
