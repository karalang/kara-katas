// LeetCode #3448 bench -- Go: the star arm
// (divisibility-rule casework on the last digit,
// prefix digit-sum frequencies for 3/6/9, suffix
// rules for 4/8, a 7-state residue DP for 7) on 40
// random cases from the LCG: digit strings of
// 40000..60000 digits, each digit 0..9. The
// checksum folds in each case's answer. Generation
// is inside the timed region.

package main

import "fmt"

func countSubstrings(digits []int64) int64 {
	var ans int64
	freq3 := [3]int64{1, 0, 0}
	freq9 := [9]int64{1, 0, 0, 0, 0, 0, 0, 0, 0}
	var digitSum int64
	var dp7 [7]int64
	var prev, prev2 int64
	for i, d := range digits {
		idx := int64(i)
		digitSum += d
		var next7 [7]int64
		for r := int64(0); r < 7; r++ {
			next7[(r*10+d)%7] += dp7[r]
		}
		next7[d%7]++
		dp7 = next7
		switch {
		case d == 1 || d == 2 || d == 5:
			ans += idx + 1
		case d == 3 || d == 6:
			ans += freq3[digitSum%3]
		case d == 9:
			ans += freq9[digitSum%9]
		case d == 4:
			ans++
			if idx >= 1 && (prev*10+d)%4 == 0 {
				ans += idx
			}
		case d == 8:
			ans++
			if idx >= 1 && (prev*10+d)%8 == 0 {
				ans++
			}
			if idx >= 2 && (prev2*100+prev*10+d)%8 == 0 {
				ans += idx - 1
			}
		case d == 7:
			ans += dp7[0]
		}
		freq3[digitSum%3]++
		freq9[digitSum%9]++
		prev2 = prev
		prev = d
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3448
	var check int64
	for c := 0; c < 40; c++ {
		n := 40000 + nextRandom(&seed)%20001
		digits := make([]int64, 0, n)
		for i := int64(0); i < n; i++ {
			digits = append(digits, nextRandom(&seed)%10)
		}
		check = (check*131 + countSubstrings(digits)) % 1000000007
	}
	fmt.Printf("40 queries: checksum %d\n", check)
}
