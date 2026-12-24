// LeetCode #3442 bench -- Go: the star arm (fixed
// frequency table plus max-odd/min-even scan) on
// 200000 random strings
// from the LCG, built from per-letter counts over the
// first k letters (k in 2..8): 'a' odd 1..9, 'b' even
// 2..10, later letters 0..9 -- the harness generation
// scaled up, so both parities are always present. The
// checksum folds in each answer (which can be
// negative) as ((check * 131 + got) % 1000000007 +
// 1000000007) % 1000000007.
package main

import "fmt"

func maxDifference(s string) int64 {
	var freq [26]int64
	for i := 0; i < len(s); i++ {
		freq[s[i]-'a']++
	}
	var maxOdd int64
	var minEven int64
	for i := 0; i < 26; i++ {
		if freq[i]%2 == 1 && freq[i] > maxOdd {
			maxOdd = freq[i]
		}
		if freq[i] > 0 && freq[i]%2 == 0 && (minEven == 0 || freq[i] < minEven) {
			minEven = freq[i]
		}
	}
	if maxOdd == 0 || minEven == 0 {
		return 0
	}
	return maxOdd - minEven
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3442
	var check int64
	for c := 0; c < 200000; c++ {
		k := 2 + nextRandom(&seed)%7
		buf := make([]byte, 0, 64)
		for i := int64(0); i < k; i++ {
			r := nextRandom(&seed)
			var count int64
			if i == 0 {
				count = 1 + 2*(r%5)
			} else if i == 1 {
				count = 2 + 2*(r%5)
			} else {
				count = r % 10
			}
			for j := int64(0); j < count; j++ {
				buf = append(buf, byte('a'+i))
			}
		}
		got := maxDifference(string(buf))
		check = ((check*131+got)%1000000007 + 1000000007) % 1000000007
	}
	fmt.Printf("200000 random cases: checksum %d\n", check)
}
