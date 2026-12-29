// Bench for LeetCode #3630: the star
// arm on 6 queries, each a
// 100000-character lowercase string
// (the constraint ceiling) with a
// nums array whose entries are
// uniform in 1..25 and a t just
// below 10^9 (the constraint
// ceiling), all generated in the
// loop from the LCG seeded 3630 --
// state = (state * 1103515245 +
// 12345) % 2147483648, draw = state
// / 65536 -- continuing across
// queries. Per query the draws are
// the 100000 characters ('a' + draw
// % 26), then the 26 nums entries
// (1 + draw % 25), then t
// (1000000000 - draw % 1000000), so
// every query runs the full binary
// exponentiation at about thirty
// matrix multiplications.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + got) %
// 1000000007 and prints "6 cases:
// checksum N".
//

package main

import "fmt"

func matMul(a, b [26][26]int64) [26][26]int64 {
	var c [26][26]int64
	for i := 0; i < 26; i++ {
		var row [26]int64
		since := 0
		for j := 0; j < 26; j++ {
			aij := a[i][j]
			if aij != 0 {
				for k := 0; k < 26; k++ {
					row[k] += aij * b[j][k]
				}
				since++
				if since == 8 {
					for k := 0; k < 26; k++ {
						row[k] %= 1000000007
					}
					since = 0
				}
			}
		}
		for k := 0; k < 26; k++ {
			row[k] %= 1000000007
		}
		c[i] = row
	}
	return c
}

func lengthAfterTransformations(s string,
	t int64, nums [26]int64) int64 {
	var base, result [26][26]int64
	for c := 0; c < 26; c++ {
		for j := int64(1); j < nums[c]+1; j++ {
			base[c][(int64(c)+j)%26] = 1
		}
		result[c][c] = 1
	}
	e := t
	for e > 0 {
		if e&1 == 1 {
			result = matMul(result, base)
		}
		e >>= 1
		if e > 0 {
			base = matMul(base, base)
		}
	}
	var cnt [26]int64
	for i := 0; i < len(s); i++ {
		cnt[s[i]-'a']++
	}
	var ans int64
	for c := 0; c < 26; c++ {
		if cnt[c] != 0 {
			var rowSum int64
			for d := 0; d < 26; d++ {
				rowSum = (rowSum +
					result[c][d]) % 1000000007
			}
			ans = (ans + cnt[c]*rowSum) %
				1000000007
		}
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3630
	var check int64
	for q := 0; q < 6; q++ {
		cs := make([]byte, 0, 100000)
		for i := 0; i < 100000; i++ {
			r := nextRandom(&state)
			cs = append(cs,
				byte('a'+r%26))
		}
		var nums [26]int64
		for i := 0; i < 26; i++ {
			nums[i] = nextRandom(&state)%25 + 1
		}
		t := 1000000000 -
			nextRandom(&state)%1000000
		check = (check*131 +
			lengthAfterTransformations(
				string(cs), t, nums)) %
			1000000007
	}
	fmt.Printf("6 cases: checksum %d\n", check)
}
