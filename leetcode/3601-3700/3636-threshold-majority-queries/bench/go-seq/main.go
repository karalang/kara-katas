// Bench for LeetCode #3636: the star
// arm on one array of n = 4000 values
// uniform in 1..32 and 20000 queries,
// generated in the loop from the LCG
// seeded 3636 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536. The 4000 values
// are drawn first, then each query
// draws l uniform in 0..1999, a length
// offset uniform in 0..999 giving r = l
// + 1000 + offset (so lengths are
// 1001..2000 and r <= 3998), and a
// threshold uniform in 1..64, in that
// order. Generation is inside the timed
// region for every implementation. The
// sink folds every answer as check =
// (check * 131 + got + 1) % 1000000007
// and prints "20000 cases: checksum N".
//

package main

import (
	"fmt"
	"sort"
)

func majorityCompress(nums []int64) ([]int64, []int64) {
	sorted := make([]int64, len(nums))
	copy(sorted, nums)
	sort.Slice(sorted, func(a, b int) bool {
		return sorted[a] < sorted[b]
	})
	var values []int64
	for _, v := range sorted {
		if len(values) == 0 ||
			values[len(values)-1] != v {
			values = append(values, v)
		}
	}
	var ids []int64
	for _, v := range nums {
		var lo int64
		hi := int64(len(values))
		for lo < hi {
			mid := (lo + hi) / 2
			if values[mid] < v {
				lo = mid + 1
			} else {
				hi = mid
			}
		}
		ids = append(ids, lo)
	}
	return values, ids
}

func majorityCount(positions [][]int64,
	id, l, r int64) int64 {
	pos := positions[id]
	var lo int64
	hi := int64(len(pos))
	for lo < hi {
		mid := (lo + hi) / 2
		if pos[mid] < l {
			lo = mid + 1
		} else {
			hi = mid
		}
	}
	first := lo
	lo = first
	hi = int64(len(pos))
	for lo < hi {
		mid := (lo + hi) / 2
		if pos[mid] <= r {
			lo = mid + 1
		} else {
			hi = mid
		}
	}
	return lo - first
}

func majorityConsider(positions [][]int64,
	id, l, r int64,
	bestID, bestFreq *int64) {
	freq := majorityCount(positions, id, l, r)
	if freq > *bestFreq ||
		(freq == *bestFreq && freq > 0 &&
			id < *bestID) {
		*bestID = id
		*bestFreq = freq
	}
}

func subarrayMajority(nums []int64,
	queries [][]int64) []int64 {
	n := int64(len(nums))
	if n == 0 {
		out := make([]int64, len(queries))
		for i := range out {
			out[i] = -1
		}
		return out
	}
	values, ids := majorityCompress(nums)
	m := int64(len(values))
	positions := make([][]int64, m)
	for i := int64(0); i < n; i++ {
		positions[ids[i]] =
			append(positions[ids[i]], i)
	}
	var block int64 = 1
	for (block+1)*(block+1) <= n {
		block++
	}
	nb := (n + block - 1) / block
	blockBest := make([]int64, nb*nb)
	for i := range blockBest {
		blockBest[i] = -1
	}
	for i := int64(0); i < nb; i++ {
		freq := make([]int64, m)
		var cur int64 = -1
		var curFreq int64
		for j := i; j < nb; j++ {
			start := j * block
			end := start + block
			if end > n {
				end = n
			}
			for p := start; p < end; p++ {
				id := ids[p]
				freq[id]++
				if freq[id] > curFreq ||
					(freq[id] == curFreq &&
						id < cur) {
					cur = id
					curFreq = freq[id]
				}
			}
			blockBest[i*nb+j] = cur
		}
	}
	seen := make([]int64, m)
	var mark int64
	var out []int64
	for _, q := range queries {
		l, r, threshold := q[0], q[1], q[2]
		mark++
		var cand []int64
		bl, br := l/block, r/block
		if bl == br {
			for p := l; p < r+1; p++ {
				id := ids[p]
				if seen[id] != mark {
					seen[id] = mark
					cand = append(cand, id)
				}
			}
		} else {
			leftEnd := (bl + 1) * block
			for p := l; p < leftEnd; p++ {
				id := ids[p]
				if seen[id] != mark {
					seen[id] = mark
					cand = append(cand, id)
				}
			}
			for p := br * block; p < r+1; p++ {
				id := ids[p]
				if seen[id] != mark {
					seen[id] = mark
					cand = append(cand, id)
				}
			}
			if br-bl >= 2 {
				mid := blockBest[(bl+1)*nb+(br-1)]
				if seen[mid] != mark {
					seen[mid] = mark
					cand = append(cand, mid)
				}
			}
		}
		var bestID int64 = -1
		var bestFreq int64
		for _, id := range cand {
			majorityConsider(positions, id,
				l, r, &bestID, &bestFreq)
		}
		if bestFreq >= threshold && bestID >= 0 {
			out = append(out, values[bestID])
		} else {
			out = append(out, -1)
		}
	}
	return out
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3636
	var nums []int64
	for i := 0; i < 4000; i++ {
		nums = append(nums,
			1+nextRandom(&state)%32)
	}
	var queries [][]int64
	for q := 0; q < 20000; q++ {
		l := nextRandom(&state) % 2000
		r := l + 1000 + nextRandom(&state)%1000
		t := 1 + nextRandom(&state)%64
		queries = append(queries,
			[]int64{l, r, t})
	}
	ans := subarrayMajority(nums, queries)
	var check int64
	for _, a := range ans {
		check = (check*131 + a + 1) % 1000000007
	}
	fmt.Printf("20000 cases: checksum %d\n", check)
}
