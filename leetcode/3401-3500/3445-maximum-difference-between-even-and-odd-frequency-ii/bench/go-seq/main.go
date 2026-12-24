// LeetCode #3445 bench -- Go: the star arm
// (20 ordered digit pairs, one sliding-left-edge
// scan per pair with a four-entry parity table of
// minimum prefix differences) on 12 random cases
// from the LCG: length 18000..22000 over digits
// '0'..'4', k in 100..5099. The checksum folds in
// each case's answer. Generation is inside the
// timed region.
package main

import "fmt"

const inf int64 = 1000000000

func maxDifference(digits []int64, k int64) int64 {
	n := int64(len(digits))
	best := -inf
	for a := int64(0); a < 5; a++ {
		for b := int64(0); b < 5; b++ {
			if a == b {
				continue
			}
			var curA, curB, preA, preB int64
			left := int64(-1)
			table := [4]int64{inf, inf, inf, inf}
			for r := int64(0); r < n; r++ {
				d := digits[r]
				if d == a {
					curA++
				}
				if d == b {
					curB++
				}
				for r-left >= k && curB-preB >= 2 {
					idx := (preA%2)*2 + preB%2
					if preA-preB < table[idx] {
						table[idx] = preA - preB
					}
					left++
					ld := digits[left]
					if ld == a {
						preA++
					}
					if ld == b {
						preB++
					}
				}
				want := ((curA%2)^1)*2 + curB%2
				if table[want] < inf {
					cand := curA - curB - table[want]
					if cand > best {
						best = cand
					}
				}
			}
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3445
	var check int64
	for c := 0; c < 12; c++ {
		n := 18000 + nextRandom(&seed)%4001
		k := 100 + nextRandom(&seed)%5000
		digits := make([]int64, 0, n)
		for i := int64(0); i < n; i++ {
			digits = append(digits, nextRandom(&seed)%5)
		}
		got := maxDifference(digits, k)
		check = ((check*131+got)%1000000007 + 1000000007) % 1000000007
	}
	fmt.Printf("12 queries: checksum %d\n", check)
}
