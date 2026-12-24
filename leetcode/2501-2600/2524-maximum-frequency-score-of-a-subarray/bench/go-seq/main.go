// LeetCode #2524 bench -- Go: the star arm (sliding window,
// frequency map, cached incremental powers) on 20 random
// cases from the LCG: 1..32768 elements each, k 1..1024
// (capped at n), values 1..64 so frequencies run high and
// the power cache is exercised.
package main

import "fmt"

const mod = 1000000007

func powCached(cache map[[2]int64]int64, x, f int64) int64 {
	if f == 0 {
		return 1
	}
	key := [2]int64{x, f}
	if v, ok := cache[key]; ok {
		return v
	}
	v := powCached(cache, x, f-1) * (x % mod) % mod
	cache[key] = v
	return v
}

func contribution(cache map[[2]int64]int64, x, f int64) int64 {
	if f == 0 {
		return 0
	}
	return powCached(cache, x, f)
}

func bump(freq map[int64]int64, cache map[[2]int64]int64, score, x, delta int64) int64 {
	old := freq[x]
	newFreq := old + delta
	freq[x] = newFreq
	before := contribution(cache, x, old)
	after := contribution(cache, x, newFreq)
	s := score - before + after
	if s < 0 {
		s += mod
	}
	if s >= mod {
		s -= mod
	}
	return s
}

func maxFrequencyScore(nums []int64, k int64) int64 {
	n := int64(len(nums))
	if k <= 0 || k > n {
		return 0
	}
	freq := make(map[int64]int64)
	cache := make(map[[2]int64]int64)
	var score int64
	for i := int64(0); i < k; i++ {
		score = bump(freq, cache, score, nums[i], 1)
	}
	ans := score
	for i := k; i < n; i++ {
		leaving := nums[i-k]
		entering := nums[i]
		if leaving != entering {
			score = bump(freq, cache, score, leaving, -1)
			score = bump(freq, cache, score, entering, 1)
		}
		if score > ans {
			ans = score
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2524
	var check int64
	for c := 0; c < 20; c++ {
		n := 1 + nextRandom(&seed)%32768
		k := 1 + nextRandom(&seed)%1024
		if k > n {
			k = n
		}
		var nums []int64
		for i := int64(0); i < n; i++ {
			nums = append(nums, 1+nextRandom(&seed)%64)
		}
		got := maxFrequencyScore(nums, k)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("20 random cases: checksum %d\n", check)
}
