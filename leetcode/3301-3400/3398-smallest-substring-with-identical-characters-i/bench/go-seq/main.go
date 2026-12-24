// LeetCode #3398 bench -- Go: the star arm (binary
// search the answer; a run of length L costs L / (k + 1)
// flips for k > 1, and k = 1 costs the smaller alternating
// mismatch count) on 200 random binary strings from the
// LCG: 20000..25000 bits, one eighth of them '1' so runs
// are long, with numOps = n / 20. The checksum folds in
// each answer. Generation is inside the timed region.
package main

import "fmt"

func flipsNeeded(bits []byte, k int64, cap int64) int64 {
	if k == 1 {
		var mismatches int64
		for i, bit := range bits {
			if int64(bit) != int64(i%2) {
				mismatches++
			}
		}
		other := int64(len(bits)) - mismatches
		if mismatches < other {
			return mismatches
		}
		return other
	}
	var total int64
	var run int64
	var prev int64 = -1
	for _, b := range bits {
		bit := int64(b)
		if bit == prev {
			run++
		} else {
			total += run / (k + 1)
			if total > cap {
				return total
			}
			prev = bit
			run = 1
		}
	}
	return total + run/(k+1)
}

func minLength(bits []byte, numOps int64) int64 {
	n := int64(len(bits))
	if n == 0 {
		return 0
	}
	lo, hi := int64(1), n
	for lo < hi {
		mid := lo + (hi-lo)/2
		if flipsNeeded(bits, mid, numOps) <= numOps {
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
	var seed int64 = 3398
	var check int64
	for c := 0; c < 200; c++ {
		n := 20000 + nextRandom(&seed)%5001
		bits := make([]byte, 0, n)
		for i := int64(0); i < n; i++ {
			if nextRandom(&seed)%8 == 0 {
				bits = append(bits, 1)
			} else {
				bits = append(bits, 0)
			}
		}
		check = (check*131 + minLength(bits, n/20)) % 1000000007
	}
	fmt.Printf("200 random cases: checksum %d\n", check)
}
