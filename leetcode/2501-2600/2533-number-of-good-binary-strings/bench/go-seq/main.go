// LeetCode #2533 bench -- Go: the star arm (rolling ring
// of counts) on 30 random cases from the LCG: max_length
// 50000..82767, min_length half of that plus up to 1023,
// both group sizes 1..64.
package main

import "fmt"

const mod = 1000000007

func goodBinaryStrings(minLength, maxLength, oneGroup, zeroGroup int64) int64 {
	if minLength < 1 || maxLength < minLength || oneGroup < 1 || zeroGroup < 1 {
		return 0
	}
	w := oneGroup
	if zeroGroup > w {
		w = zeroGroup
	}
	w++
	dp := make([]int64, w)
	var ans int64
	for i := int64(0); i <= maxLength; i++ {
		var ways int64
		if i == 0 {
			ways = 1
		} else {
			if i >= oneGroup {
				ways += dp[(i-oneGroup)%w]
			}
			if i >= zeroGroup {
				ways += dp[(i-zeroGroup)%w]
			}
			ways %= mod
		}
		dp[i%w] = ways
		if i >= minLength {
			ans = (ans + ways) % mod
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2533
	var check int64
	for c := 0; c < 30; c++ {
		maxLength := 50000 + nextRandom(&seed)%32768
		minLength := maxLength/2 + nextRandom(&seed)%1024
		oneGroup := 1 + nextRandom(&seed)%64
		zeroGroup := 1 + nextRandom(&seed)%64
		got := goodBinaryStrings(minLength, maxLength, oneGroup, zeroGroup)
		check = (check*131 + got) % mod
	}
	fmt.Printf("30 random cases: checksum %d\n", check)
}
