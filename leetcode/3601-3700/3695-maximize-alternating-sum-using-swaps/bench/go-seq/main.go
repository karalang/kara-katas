// Bench for LeetCode #3695: the star arm on
// 200 cases generated in the loop. The LCG
// seeded 3695 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case has
// n = 2000 values in 1..1000000000, each from
// two draws as 1 + (hi * 32768 + lo) %
// 1000000000, then 2000 swap pairs with
// endpoints uniform in 0..1999, so the swap
// graph has one giant component plus
// singletons and small components. Each case
// union-finds the components, sorts the
// (root, value) pairs, and scans the segments
// adding each component's largest
// even-position-count values and subtracting
// the rest; generation is inside the timed
// region for every implementation. The sink
// folds each answer as fold(check, answer),
// where fold(check, v) = (check * 131 +
// ((v % 1000000007) + 1000000007) %
// 1000000007) % 1000000007 -- the inner
// normalization keeps negative answers
// folding identically in every mirror -- and
// prints "200 cases: checksum N".
//

package main

import (
	"fmt"
	"sort"
)

type pair struct {
	root  int64
	value int64
}

func findRoot(parent []int64, x int64) int64 {
	for parent[x] != x {
		parent[x] = parent[parent[x]]
		x = parent[x]
	}
	return x
}

func maxAltSum(nums []int64,
	swaps [][2]int64) int64 {
	n := int64(len(nums))
	if n == 0 {
		return 0
	}
	parent := make([]int64, n)
	size := make([]int64, n)
	for i := int64(0); i < n; i++ {
		parent[i] = i
		size[i] = 1
	}
	for _, s := range swaps {
		u, v := s[0], s[1]
		if u >= 0 && u < n && v >= 0 && v < n {
			ru := findRoot(parent, u)
			rv := findRoot(parent, v)
			if ru != rv {
				if size[ru] < size[rv] {
					ru, rv = rv, ru
				}
				parent[rv] = ru
				size[ru] += size[rv]
			}
		}
	}
	evenCnt := make([]int64, n)
	pairs := make([]pair, 0, n)
	for i := int64(0); i < n; i++ {
		r := findRoot(parent, i)
		if i%2 == 0 {
			evenCnt[r]++
		}
		pairs = append(pairs, pair{r, nums[i]})
	}
	sort.Slice(pairs, func(a, b int) bool {
		if pairs[a].root != pairs[b].root {
			return pairs[a].root < pairs[b].root
		}
		return pairs[a].value < pairs[b].value
	})
	var ans int64
	i := int64(0)
	for i < n {
		j := i
		for j < n && pairs[j].root == pairs[i].root {
			j++
		}
		threshold := j - evenCnt[pairs[i].root]
		for k := i; k < j; k++ {
			if k >= threshold {
				ans += pairs[k].value
			} else {
				ans -= pairs[k].value
			}
		}
		i = j
	}
	return ans
}

func fold(check, val int64) int64 {
	return (check*131 +
		((val%1000000007)+1000000007)%1000000007) %
		1000000007
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3695)
	var check int64
	for c := 0; c < 200; c++ {
		nums := make([]int64, 0, 2000)
		for i := 0; i < 2000; i++ {
			hi := nextRandom(&state)
			lo := nextRandom(&state)
			nums = append(nums,
				1+(hi*32768+lo)%1000000000)
		}
		swaps := make([][2]int64, 0, 2000)
		for i := 0; i < 2000; i++ {
			u := nextRandom(&state) % 2000
			v := nextRandom(&state) % 2000
			swaps = append(swaps, [2]int64{u, v})
		}
		check = fold(check, maxAltSum(nums, swaps))
	}
	fmt.Printf("200 cases: checksum %d\n", check)
}
