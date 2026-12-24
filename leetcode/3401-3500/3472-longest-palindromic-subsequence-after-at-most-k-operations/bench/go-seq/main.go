// LeetCode #3472 bench -- Go: the star arm (minimum
// operations for every length in every interval,
// three rolling flat layers) on 16 random strings of
// n = 200 (the constraint maximum) from the LCG,
// letters in a..z, at k = 100 -- below the
// 13 * 100 = 1300 saturation point, so no call takes
// the whole-string shortcut and every call sweeps
// the full interval-by-length table. The checksum
// folds in each answer.
package main

import "fmt"

func longestPalindromicSubsequence(s []byte, k int64) int64 {
	n := int64(len(s))
	codes := make([]int64, n)
	for i, b := range s {
		codes[i] = int64(b - 'a')
	}
	if n <= 1 {
		return n
	}
	if k >= 13*(n/2) {
		return n
	}
	width := n + 1
	const inf = int64(1000000000)
	prev2 := make([]int64, n*width)
	prev1 := make([]int64, n*width)
	for i := range prev2 {
		prev2[i] = inf
		prev1[i] = inf
	}
	for i := int64(0); i < n; i++ {
		prev2[i*width] = 0
		prev1[i*width] = 0
		prev1[i*width+1] = 0
	}
	for length := int64(2); length <= n; length++ {
		cur := make([]int64, n*width)
		for i := range cur {
			cur[i] = inf
		}
		for i := int64(0); i+length <= n; i++ {
			j := i + length - 1
			d := codes[i] - codes[j]
			if d < 0 {
				d = -d
			}
			pair := d
			if 26-d < pair {
				pair = 26 - d
			}
			row := i * width
			cur[row] = 0
			cur[row+1] = 0
			for l := int64(2); l <= length; l++ {
				best := prev1[row+l]
				if prev1[row+width+l] < best {
					best = prev1[row+width+l]
				}
				if paired := prev2[row+width+l-2] + pair; paired < best {
					best = paired
				}
				cur[row+l] = best
			}
		}
		prev2 = prev1
		prev1 = cur
	}
	var ans int64
	for l := int64(0); l <= n; l++ {
		if prev1[l] <= k {
			ans = l
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3472
	var check int64
	for c := 0; c < 16; c++ {
		s := make([]byte, 0, 200)
		for i := 0; i < 200; i++ {
			s = append(s, byte('a'+nextRandom(&seed)%26))
		}
		check = (check*131 + longestPalindromicSubsequence(s, 100)) % 1000000007
	}
	fmt.Printf("16 random cases: checksum %d\n", check)
}
