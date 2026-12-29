// Bench for LeetCode #3624: the star
// arm on 3 cases, each with n = 100000
// elements and q = 100000 queries (both
// constraint ceilings) generated in the
// loop from the LCG seeded 3624 --
// state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536 --
// continuing across cases. Each element
// is pool[draw % 12] for the
// twelve-value pool of depths 0..4 used
// in the harness. Each query draws kind
// = draw % 3: kind 2 is an update [2,
// draw % n, pool[draw % 12]]; otherwise
// a range count [1, l, r, draw % 6]
// with l and r two draws modulo n,
// swapped into order. Generation is
// inside the timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + got)
// % 1000000007 and prints "3 cases:
// checksum 242435102".

package main

import (
	"fmt"
	"math/bits"
)

func depthOf(x int64) int64 {
	if x <= 0 {
		return -1
	}
	var d int64
	for x != 1 {
		x = int64(bits.OnesCount64(
			uint64(x)))
		d++
	}
	return d
}

func bitAdd(bit []int64, n, k, idx,
	delta int64) {
	stride := n + 2
	for i := idx + 1; i <= n; i += i & -i {
		bit[k*stride+i] += delta
	}
}

func bitPrefix(bit []int64, n, k,
	idx int64) int64 {
	if idx < 0 {
		return 0
	}
	stride := n + 2
	var total int64
	for i := idx + 1; i > 0; i -= i & -i {
		total += bit[k*stride+i]
	}
	return total
}

func popcountDepthII(nums []int64,
	queries [][]int64) []int64 {
	n := int64(len(nums))
	stride := n + 2
	depths := make([]int64, n)
	bit := make([]int64, 6*stride)
	for i, x := range nums {
		d := depthOf(x)
		depths[i] = d
		if d >= 0 && d <= 5 {
			bit[d*stride+int64(i)+1]++
		}
	}
	for i := int64(1); i <= n; i++ {
		j := i + (i & -i)
		if j <= n {
			for k := int64(0); k < 6; k++ {
				bit[k*stride+j] +=
					bit[k*stride+i]
			}
		}
	}
	var answers []int64
	for _, q := range queries {
		if len(q) >= 1 && q[0] == 1 {
			if len(q) != 4 {
				continue
			}
			l, r, k := q[1], q[2], q[3]
			if k < 0 || k > 5 || l < 0 ||
				r >= n || l > r {
				answers = append(answers, 0)
			} else {
				answers = append(answers,
					bitPrefix(bit, n, k, r)-
						bitPrefix(bit, n, k,
							l-1))
			}
		} else if len(q) >= 1 && q[0] == 2 {
			if len(q) != 3 {
				continue
			}
			idx := q[1]
			if idx < 0 || idx >= n {
				continue
			}
			old := depths[idx]
			newDepth := depthOf(q[2])
			if old != newDepth {
				if old >= 0 && old <= 5 {
					bitAdd(bit, n, old,
						idx, -1)
				}
				if newDepth >= 0 &&
					newDepth <= 5 {
					bitAdd(bit, n, newDepth,
						idx, 1)
				}
				depths[idx] = newDepth
			}
		}
	}
	return answers
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	vals := []int64{1, 2, 3, 4, 7, 15, 31,
		127, 255, 1024, 1000000000000000,
		562949953421312}
	var state int64 = 3624
	var check int64
	for c := 0; c < 3; c++ {
		nums := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			nums = append(nums,
				vals[nextRandom(&state)%12])
		}
		queries := make([][]int64, 0, 100000)
		for j := 0; j < 100000; j++ {
			if nextRandom(&state)%3 == 2 {
				idx := nextRandom(&state) %
					100000
				val := vals[nextRandom(
					&state)%12]
				queries = append(queries,
					[]int64{2, idx, val})
			} else {
				l := nextRandom(&state) %
					100000
				r := nextRandom(&state) %
					100000
				if l > r {
					l, r = r, l
				}
				k := nextRandom(&state) % 6
				queries = append(queries,
					[]int64{1, l, r, k})
			}
		}
		for _, a := range popcountDepthII(
			nums, queries) {
			check = (check*131 + a) %
				1000000007
		}
	}
	fmt.Printf("3 cases: checksum %d\n", check)
}
