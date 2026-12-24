// LeetCode #3434 bench -- Go: the star arm (one
// sweep, cnt[v] = max(cnt[v], cnt[k]) + 1 at each
// v != k, best gain recorded as cnt[v] - cnt[k])
// on 200 arrays from the LCG, each 25000 values in
// 1..5 with k in 1..5 drawn first, so source
// values compete and copies of k are lost inside
// converting subarrays. The checksum folds in each
// answer. Generation is inside the timed region.
package main

import "fmt"

func maxFrequency(nums []int64, k int64) int64 {
	var cnt [51]int64
	var bestGain int64
	for _, v := range nums {
		if v == k {
			cnt[k]++
		} else {
			cnt[v] = max(cnt[v], cnt[k]) + 1
			bestGain = max(bestGain, cnt[v]-cnt[k])
		}
	}
	return cnt[k] + bestGain
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3434
	var check int64
	for q := 0; q < 200; q++ {
		k := 1 + nextRandom(&seed)%5
		nums := make([]int64, 0, 25000)
		for i := 0; i < 25000; i++ {
			nums = append(nums, 1+nextRandom(&seed)%5)
		}
		got := maxFrequency(nums, k)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200 queries: checksum %d\n", check)
}
