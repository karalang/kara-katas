// LeetCode #3441 bench -- Go: the star arm (suffix DP
// over position, last letter and run capped at 3,
// then greedy reconstruction) on 60 random captions
// from the LCG, each 3000..5000 letters over the full
// alphabet. The checksum folds in each answer
// character by character. Generation is inside the
// timed region.
package main

import "fmt"

func abs64(x int64) int64 {
	if x < 0 {
		return -x
	}
	return x
}

func minimumCostGoodCaption(caption []byte) []byte {
	n := int64(len(caption))
	if n < 3 {
		return nil
	}
	a := make([]int64, n)
	for i, b := range caption {
		a[i] = int64(b) - 97
	}
	const inf int64 = 1000000000
	dp := make([]int64, (n+1)*78)
	for i := range dp {
		dp[i] = inf
	}
	for c := int64(0); c < 26; c++ {
		dp[n*78+52+c] = 0
	}
	for pos := n - 1; pos >= 0; pos-- {
		av := a[pos]
		best1, best2, argbest := inf*2, inf*2, int64(-1)
		for c := int64(0); c < 26; c++ {
			v := abs64(c-av) + dp[(pos+1)*78+c]
			if v < best1 {
				best2 = best1
				best1 = v
				argbest = c
			} else if v < best2 {
				best2 = v
			}
		}
		for c := int64(0); c < 26; c++ {
			stay := abs64(c - av)
			dp[pos*78+c] = stay + dp[(pos+1)*78+26+c]
			dp[pos*78+26+c] = stay + dp[(pos+1)*78+52+c]
			sw := best1
			if c == argbest {
				sw = best2
			}
			cont := stay + dp[(pos+1)*78+52+c]
			if sw < cont {
				dp[pos*78+52+c] = sw
			} else {
				dp[pos*78+52+c] = cont
			}
		}
	}
	budget := inf * 2
	for c := int64(0); c < 26; c++ {
		if v := abs64(c-a[0]) + dp[78+c]; v < budget {
			budget = v
		}
	}
	out := make([]byte, 0, n)
	prev, run := int64(26), int64(0)
	for pos := int64(0); pos < n; pos++ {
		for c := int64(0); c < 26; c++ {
			if prev != 26 && c != prev && run < 3 {
				continue
			}
			var nextCost int64
			if c == prev {
				kind := int64(52)
				if run == 1 {
					kind = 26
				}
				nextCost = dp[(pos+1)*78+kind+c]
			} else {
				nextCost = dp[(pos+1)*78+c]
			}
			if abs64(c-a[pos])+nextCost == budget {
				out = append(out, byte('a'+c))
				budget = nextCost
				if c == prev {
					run++
					if run > 3 {
						run = 3
					}
				} else {
					run = 1
				}
				prev = c
				break
			}
		}
	}
	return out
}

func foldAnswer(check int64, ans []byte) int64 {
	if len(ans) == 0 {
		return check * 131 % 1000000007
	}
	for _, b := range ans {
		check = (check*131 + int64(b) - 96) % 1000000007
	}
	return check
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3441
	var check int64
	for q := 0; q < 60; q++ {
		n := 3000 + nextRandom(&seed)%2001
		s := make([]byte, n)
		for i := range s {
			s[i] = byte('a' + nextRandom(&seed)%26)
		}
		check = foldAnswer(check, minimumCostGoodCaption(s))
	}
	fmt.Printf("60 queries: checksum %d\n", check)
}
