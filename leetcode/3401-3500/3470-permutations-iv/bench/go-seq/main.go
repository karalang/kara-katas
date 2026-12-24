// LeetCode #3470 bench -- Go: the star arm
// (lexicographic construction with a capped factorial
// table) on 2000 queries from the LCG, n in 90..100
// and k in 1..10^15, at the top of the constraint
// range so the capped counts are the work. Generation
// is inside the timed region; the checksum folds in
// each result's length and then each element.
package main

import "fmt"

func permute(n int64, k int64) []int64 {
	if n < 1 || k < 1 {
		return nil
	}
	const cap int64 = 1000000000000001
	fact := []int64{1}
	for i := int64(1); i < 51; i++ {
		prev := fact[i-1]
		if prev > cap/i {
			fact = append(fact, cap)
		} else {
			fact = append(fact, prev*i)
		}
	}
	used := make([]bool, n+1)
	odds := (n + 1) / 2
	evens := n / 2
	rank := k
	// The parity the previous pick forbids; 2 forbids
	// nothing, which is the first position.
	var prevParity int64 = 2
	var out []int64
	for pos := int64(0); pos < n; pos++ {
		var picked int64
		for v := int64(1); v < n+1; v++ {
			if used[v] || v%2 == prevParity {
				continue
			}
			restOdds := odds - v%2
			restEvens := evens - (1 - v%2)
			rest := restOdds + restEvens
			var block int64
			if rest == 0 {
				block = 1
			} else {
				// The next position needs the parity
				// opposite v, filling ceil(rest / 2) of
				// the remaining slots.
				need := (rest + 1) / 2
				var feasible bool
				if v%2 == 1 {
					feasible = restEvens == need && restOdds == rest-need
				} else {
					feasible = restOdds == need && restEvens == rest-need
				}
				if !feasible {
					block = 0
				} else if fact[restOdds] > cap/fact[restEvens] {
					block = cap
				} else {
					block = fact[restOdds] * fact[restEvens]
				}
			}
			if rank > block {
				rank -= block
			} else {
				picked = v
				break
			}
		}
		if picked == 0 {
			return nil
		}
		used[picked] = true
		odds -= picked % 2
		evens -= 1 - picked % 2
		prevParity = picked % 2
		out = append(out, picked)
	}
	return out
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3470
	var check int64
	for query := 0; query < 2000; query++ {
		n := 90 + nextRandom(&seed)%11
		a := nextRandom(&seed)
		b := nextRandom(&seed)
		c := nextRandom(&seed)
		d := nextRandom(&seed)
		raw := ((a*32768+b)*32768+c)*32768 + d
		k := 1 + raw%1000000000000000
		result := permute(n, k)
		check = (check*131 + int64(len(result))) % 1000000007
		for _, v := range result {
			check = (check*131 + v) % 1000000007
		}
	}
	fmt.Printf("2000 queries: checksum %d\n", check)
}
