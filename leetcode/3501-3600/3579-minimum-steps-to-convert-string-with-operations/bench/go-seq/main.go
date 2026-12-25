// Bench for LeetCode #3579: the star
// arm on 40 cases of n = 100 (the
// constraint ceiling), generated in
// the loop from the LCG (seed 3579,
// continuing across cases): each word
// is 100 letters drawn uniform over
// a-z, word1 first, then word2.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + got %
// 1000000007) % 1000000007 and prints
// "40 cases: checksum N".

package main

import "fmt"

func minOperations(word1 string,
	word2 string) int64 {
	a := make([]int64, 0, len(word1))
	for _, c := range word1 {
		a = append(a, int64(c)-97)
	}
	b := make([]int64, 0, len(word2))
	for _, c := range word2 {
		b = append(b, int64(c)-97)
	}
	n := len(a)
	dp := make([]int64, n+1)
	for i := range dp {
		dp[i] = 1000000
	}
	dp[0] = 0
	wait := make([]int64, 676)
	touched := make([]int64, 0, 128)
	rwait := make([]int64, 676)
	rtouched := make([]int64, 0, 128)
	for l := 0; l < n; l++ {
		var mism int64
		var pairs int64
		for r := l + 1; r <= n; r++ {
			i := r - 1
			if a[i] != b[i] {
				mism++
				rev := b[i]*26 + a[i]
				if wait[rev] > 0 {
					wait[rev]--
					pairs++
				} else {
					cell := a[i]*26 + b[i]
					if wait[cell] == 0 {
						touched = append(
							touched, cell)
					}
					wait[cell]++
				}
			}
			best := mism - pairs
			if best > 1 {
				var rmism int64
				var rpairs int64
				for t := l; t < r; t++ {
					x := a[l+r-1-t]
					y := b[t]
					if x != y {
						rmism++
						rev := y*26 + x
						if rwait[rev] > 0 {
							rwait[rev]--
							rpairs++
						} else {
							cell := x*26 + y
							if rwait[cell] == 0 {
								rtouched = append(
									rtouched,
									cell)
							}
							rwait[cell]++
						}
						if 1+rmism-rpairs >=
							best {
							break
						}
					}
				}
				rcost := 1 + rmism - rpairs
				if rcost < best {
					best = rcost
				}
				for _, cell := range rtouched {
					rwait[cell] = 0
				}
				rtouched = rtouched[:0]
			}
			cand := dp[l] + best
			if cand < dp[r] {
				dp[r] = cand
			}
		}
		for _, cell := range touched {
			wait[cell] = 0
		}
		touched = touched[:0]
	}
	return dp[n]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	seed := int64(3579)
	var check int64
	for c := 0; c < 40; c++ {
		word1 := make([]byte, 0, 100)
		for i := 0; i < 100; i++ {
			word1 = append(word1,
				byte(97+nextRandom(&seed)%26))
		}
		word2 := make([]byte, 0, 100)
		for i := 0; i < 100; i++ {
			word2 = append(word2,
				byte(97+nextRandom(&seed)%26))
		}
		got := minOperations(string(word1),
			string(word2))
		check = (check*131 +
			got%1000000007) % 1000000007
	}
	fmt.Printf("40 cases: checksum %d\n",
		check)
}
