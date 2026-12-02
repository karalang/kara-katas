// LeetCode #1977 bench: ten strings of 1500 digits from 1 to 3 drawn once;
// then 20 calls of the ★ arm, each on the string the checksum so far picks.
package main

import "fmt"

const mod = 1000000007

// `lcp[i][j]`, the longest common prefix of the suffixes at `i` and `j`,
// compares two pieces of one length in one step; `upto[j][len]` counts the
// splits of the first `j` digits whose last piece has `len` digits or
// fewer. A piece of `len` digits ending at `j` follows any shorter piece,
// and one of the same length that is no larger
func numberOfCombinations(s string) int64 {
	n := len(s)
	lcp := make([][]int32, n+1)
	upto := make([][]int64, n+1)
	for i := range lcp {
		lcp[i] = make([]int32, n+1)
		upto[i] = make([]int64, n+1)
	}
	for i := n - 1; i >= 0; i-- {
		for j := n - 1; j > i; j-- {
			if s[i] == s[j] {
				lcp[i][j] = lcp[i+1][j+1] + 1
			}
		}
	}
	for j := 1; j <= n; j++ {
		for ln := 1; ln <= j; ln++ {
			i := j - ln
			var ways int64
			if s[i] != '0' {
				if i == 0 {
					ways = 1
				} else {
					ways = upto[i][min(ln-1, i)]
					if ln <= i {
						k := i - ln
						same := int(lcp[k][i])
						if same >= ln || s[k+same] < s[i+same] {
							ways = (ways + upto[i][ln] - upto[i][ln-1] + mod) % mod
						}
					}
				}
			}
			upto[j][ln] = (upto[j][ln-1] + ways) % mod
		}
	}
	return upto[n][n]
}

var seed int64 = 1977

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	nums := make([]string, 10)
	for k := range nums {
		b := make([]byte, 1500)
		for i := range b {
			b[i] = byte('1' + nextRandom()%3)
		}
		nums[k] = string(b)
	}
	var check int64
	for c := 0; c < 20; c++ {
		check = (check*31 + numberOfCombinations(nums[check%10])) % mod
	}
	fmt.Printf("20 calls: checksum %d\n", check)
}
