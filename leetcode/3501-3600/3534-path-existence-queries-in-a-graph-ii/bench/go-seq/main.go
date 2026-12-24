// LeetCode #3534 bench -- Go: the star
// arm (sort by value, farthest-reach
// binary lifting) on 10 rounds of
// n = 50000 nodes whose values are the
// even numbers 0..99998 in permuted
// order -- nums[i] = ((start + i *
// 49999) % 50000) * 2, with start drawn
// per round from the LCG (seed 3534);
// 49999 is coprime to 50000, so the
// values are a permutation. With
// max_diff = 7 one edge advances at
// most 3 sorted positions, so distant
// queries need up to ~16666 edges and
// the lifting table does real work.
// Each round then draws 50000 query
// endpoint pairs from the same LCG.
// Generation is inside the timed
// region. The checksum folds in every
// answer.
package main

import (
	"fmt"
	"sort"
)

func pathExistenceQueriesII(n int64, nums []int64, maxDiff int64, queries [][]int64) []int64 {
	pairs := make([][2]int64, 0, n)
	for i := int64(0); i < n; i++ {
		pairs = append(pairs, [2]int64{nums[i], i})
	}
	sort.Slice(pairs, func(a, b int) bool {
		if pairs[a][0] != pairs[b][0] {
			return pairs[a][0] < pairs[b][0]
		}
		return pairs[a][1] < pairs[b][1]
	})
	vals := make([]int64, 0, n)
	pos := make([]int64, n)
	for p := int64(0); p < n; p++ {
		vals = append(vals, pairs[p][0])
		pos[pairs[p][1]] = p
	}
	comp := make([]int64, 0, n)
	reach := make([]int64, 0, n)
	var r int64
	for p := int64(0); p < n; p++ {
		if p == 0 {
			comp = append(comp, 0)
		} else if vals[p]-vals[p-1] > maxDiff {
			comp = append(comp, comp[p-1]+1)
		} else {
			comp = append(comp, comp[p-1])
		}
		if r < p {
			r = p
		}
		for r+1 < n && vals[r+1]-vals[p] <= maxDiff {
			r++
		}
		reach = append(reach, r)
	}
	levels := int64(1)
	power := int64(2)
	for power <= n {
		levels++
		power *= 2
	}
	pow2 := []int64{1}
	for k := int64(1); k < levels; k++ {
		pow2 = append(pow2, pow2[len(pow2)-1]*2)
	}
	up := [][]int64{reach}
	for k := int64(1); k < levels; k++ {
		row := make([]int64, 0, n)
		for p := int64(0); p < n; p++ {
			row = append(row, up[k-1][up[k-1][p]])
		}
		up = append(up, row)
	}
	answers := make([]int64, 0, len(queries))
	for _, q := range queries {
		lo := pos[q[0]]
		hi := pos[q[1]]
		if lo > hi {
			lo, hi = hi, lo
		}
		if lo == hi {
			answers = append(answers, 0)
		} else if comp[lo] != comp[hi] {
			answers = append(answers, -1)
		} else {
			cur := lo
			var steps int64
			for kk := int64(0); kk < levels; kk++ {
				k := levels - 1 - kk
				if up[k][cur] < hi {
					cur = up[k][cur]
					steps += pow2[k]
				}
			}
			answers = append(answers, steps+1)
		}
	}
	return answers
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func foldAnswer(check int64, answer int64) int64 {
	return (check*131 + answer + 2) % 1000000007
}

func main() {
	var seed int64 = 3534
	var check int64
	for round := 0; round < 10; round++ {
		start := nextRandom(&seed) % 50000
		nums := make([]int64, 0, 50000)
		for i := int64(0); i < 50000; i++ {
			nums = append(nums, ((start+i*49999)%50000)*2)
		}
		queries := make([][]int64, 0, 50000)
		for i := 0; i < 50000; i++ {
			queries = append(queries, []int64{
				nextRandom(&seed) % 50000,
				nextRandom(&seed) % 50000,
			})
		}
		answers := pathExistenceQueriesII(50000, nums, 7, queries)
		for _, answer := range answers {
			check = foldAnswer(check, answer)
		}
	}
	fmt.Printf("10 rounds: checksum %d\n", check)
}
