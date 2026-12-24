// LeetCode #3485 bench -- Go: the star arm (count every
// prefix in a map, keep the best and second-best counts
// and the argmax prefix per depth, answer each removal
// by checking depths from the top down) on 100 random
// instances of n = 1000 words of length 10 over the
// first 4 letters from the LCG (seed 3485), k = 10.
// Generation is inside the timed region. The checksum
// folds in each answer element.
package main

import "fmt"

func longestCommonPrefix(words []string, k int64) []int64 {
	maxLen := 0
	for _, w := range words {
		if len(w) > maxLen {
			maxLen = len(w)
		}
	}
	counts := make(map[string]int64)
	best := make([]int64, maxLen+1)
	second := make([]int64, maxLen+1)
	argmax := make([]string, maxLen+1)
	for _, w := range words {
		for d := 1; d <= len(w); d++ {
			prefix := w[:d]
			c := counts[prefix] + 1
			counts[prefix] = c
			if prefix == argmax[d] {
				best[d] = c
			} else if c > best[d] {
				second[d] = best[d]
				best[d] = c
				argmax[d] = prefix
			} else if c > second[d] {
				second[d] = c
			}
		}
	}
	top := 0
	for d := 1; d <= maxLen; d++ {
		if best[d] >= k {
			top = d
		}
	}
	ans := make([]int64, 0, len(words))
	for _, w := range words {
		var here int64
		for d := top; d >= 1; d-- {
			eff := best[d]
			if d <= len(w) && w[:d] == argmax[d] {
				eff = second[d]
				if best[d]-1 > eff {
					eff = best[d] - 1
				}
			}
			if eff >= k {
				here = int64(d)
				break
			}
		}
		ans = append(ans, here)
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3485
	var check int64
	for c := 0; c < 100; c++ {
		words := make([]string, 0, 1000)
		for i := 0; i < 1000; i++ {
			buf := make([]byte, 10)
			for j := 0; j < 10; j++ {
				buf[j] = byte('a' + nextRandom(&seed)%4)
			}
			words = append(words, string(buf))
		}
		for _, x := range longestCommonPrefix(words, 10) {
			check = (check*131 + x) % 1000000007
		}
	}
	fmt.Printf("100 random cases: checksum %d\n", check)
}
