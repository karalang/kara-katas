// LeetCode #3435 bench -- Go: the star arm (doubled
// sets enumerated by increasing size with Gosper's
// hack, Kahn acyclicity check on the singles) on
// 4000 cases from the LCG, each with 12..14 letters
// and 36 random length-2 words. The checksum folds
// in the vector count and every entry of every
// sorted vector. Generation is inside the timed
// region.
package main

import (
	"fmt"
	"sort"
)

func frequenciesOfShortestSupersequences(words []string) [][]int64 {
	var present [26]bool
	for _, w := range words {
		present[w[0]-97] = true
		present[w[1]-97] = true
	}
	var letters []int64
	var indexOf [26]int64
	for c := 0; c < 26; c++ {
		indexOf[c] = -1
		if present[c] {
			indexOf[c] = int64(len(letters))
			letters = append(letters, int64(c))
		}
	}
	d := int64(len(letters))
	indeg := make([]int64, len(letters))
	var forced int64
	for _, w := range words {
		u := indexOf[w[0]-97]
		v := indexOf[w[1]-97]
		if u == v {
			forced |= 1 << u
		} else {
			indeg[v] |= 1 << u
		}
	}
	var opt []int64
	for i := int64(0); i < d; i++ {
		if forced>>i&1 == 0 {
			opt = append(opt, i)
		}
	}
	m := int64(len(opt))
	for k := int64(0); k <= m; k++ {
		var results [][]int64
		mask := (int64(1) << k) - 1
		for mask < int64(1)<<m {
			doubled := forced
			for j := int64(0); j < m; j++ {
				if mask>>j&1 == 1 {
					doubled |= 1 << opt[j]
				}
			}
			var alive int64
			for i := int64(0); i < d; i++ {
				if doubled>>i&1 == 0 {
					alive |= 1 << i
				}
			}
			acyclic := true
			for alive != 0 {
				progressed := false
				for i := int64(0); i < d; i++ {
					if alive>>i&1 == 1 && indeg[i]&alive == 0 {
						alive -= 1 << i
						progressed = true
					}
				}
				if !progressed {
					acyclic = false
					break
				}
			}
			if acyclic {
				vec := make([]int64, 26)
				for i, c := range letters {
					vec[c] = 1 + (doubled>>i)&1
				}
				results = append(results, vec)
			}
			if k == 0 {
				break
			}
			c := mask & -mask
			r := mask + c
			mask = (((r ^ mask) >> 2) / c) | r
		}
		if len(results) > 0 {
			sort.Slice(results, func(a, b int) bool {
				for i := 0; i < 26; i++ {
					if results[a][i] != results[b][i] {
						return results[a][i] < results[b][i]
					}
				}
				return false
			})
			return results
		}
	}
	return nil
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	letters14 := []byte("abcdefghijklmn")
	var seed int64 = 3435
	var check int64
	for q := 0; q < 4000; q++ {
		d := 12 + nextRandom(&seed)%3
		var words []string
		for w := 0; w < 36; w++ {
			word := []byte{letters14[nextRandom(&seed)%d], letters14[nextRandom(&seed)%d]}
			words = append(words, string(word))
		}
		ans := frequenciesOfShortestSupersequences(words)
		check = (check*131 + int64(len(ans))) % 1000000007
		for _, v := range ans {
			for _, x := range v {
				check = (check*131 + x) % 1000000007
			}
		}
	}
	fmt.Printf("4000 queries: checksum %d\n", check)
}
