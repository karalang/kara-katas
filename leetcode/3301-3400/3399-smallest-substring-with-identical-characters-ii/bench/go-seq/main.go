// LeetCode #3399 bench -- Go: the star arm (binary search
// the limit; a run of length L needs L / (m + 1) flips
// for m >= 2, and m == 1 costs the cheaper alternating
// pattern; runs collected in one scan) on 200 binary
// strings of 20000 chars from the LCG, each next char
// flipping with probability 1/3 so runs average 3 long,
// numOps 0..1999. The checksum folds in each answer.
// Generation is inside the timed region.
package main

import "fmt"

func minLength(s []byte, numOps int64) int64 {
	n := int64(len(s))
	if n == 0 {
		return 0
	}
	var runs []int64
	run := int64(1)
	for i := 1; i < len(s); i++ {
		if s[i] == s[i-1] {
			run++
		} else {
			runs = append(runs, run)
			run = 1
		}
	}
	runs = append(runs, run)
	var altFlips int64
	for i := 0; i < len(s); i++ {
		if int64(s[i]-'0') != int64(i%2) {
			altFlips++
		}
	}
	if altFlips > n-altFlips {
		altFlips = n - altFlips
	}
	feasible := func(limit int64) bool {
		if limit == 1 {
			return altFlips <= numOps
		}
		var needed int64
		for _, length := range runs {
			needed += length / (limit + 1)
			if needed > numOps {
				return false
			}
		}
		return true
	}
	lo, hi := int64(1), n
	for lo < hi {
		mid := (lo + hi) / 2
		if feasible(mid) {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	return lo
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3399
	var check int64
	for c := 0; c < 200; c++ {
		numOps := nextRandom(&seed) % 2000
		bit := nextRandom(&seed) % 2
		s := make([]byte, 0, 20000)
		s = append(s, byte('0'+bit))
		for i := 1; i < 20000; i++ {
			if nextRandom(&seed)%3 == 0 {
				bit = 1 - bit
			}
			s = append(s, byte('0'+bit))
		}
		check = (check*131 + minLength(s, numOps)) % 1000000007
	}
	fmt.Printf("200 random cases: checksum %d\n", check)
}
