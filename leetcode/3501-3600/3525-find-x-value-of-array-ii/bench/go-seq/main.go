// LeetCode #3525 bench -- Go: the star
// arm (iterative segment tree over
// residues, node = segment product mod k
// plus per-residue prefix counts) on 20
// rounds of n = 50000, k = 5, 20000
// queries (the constraint maximum) with
// values in 1..=1000 from the LCG (seed
// 3525). Per round generation draws the
// array first, then per query index,
// value, start, x; generation is inside
// the timed region. The checksum folds in
// every query answer.
package main

import "fmt"

func mergeNodes(lp int64, lc [5]int64, rp int64, rc [5]int64, k int64) (int64, [5]int64) {
	c := lc
	for r := int64(0); r < k; r++ {
		c[(lp*r)%k] += rc[r]
	}
	return (lp * rp) % k, c
}

func findXValue(nums []int64, k int64, queries []int64) []int64 {
	n := len(nums)
	var ans []int64
	size := 1
	for size < n {
		size *= 2
	}
	prod := make([]int64, 2*size)
	for i := range prod {
		prod[i] = 1 % k
	}
	cnt := make([][5]int64, 2*size)
	for i := 0; i < n; i++ {
		v := nums[i] % k
		prod[size+i] = v
		cnt[size+i][v] = 1
	}
	for node := size - 1; node >= 1; node-- {
		prod[node], cnt[node] = mergeNodes(
			prod[2*node], cnt[2*node],
			prod[2*node+1], cnt[2*node+1], k)
	}
	for qi := 0; qi < len(queries); qi += 4 {
		index := int(queries[qi])
		value := queries[qi+1]
		start := int(queries[qi+2])
		x := queries[qi+3]
		leaf := size + index
		v := value % k
		prod[leaf] = v
		cnt[leaf] = [5]int64{}
		cnt[leaf][v] = 1
		for up := leaf / 2; up >= 1; up /= 2 {
			prod[up], cnt[up] = mergeNodes(
				prod[2*up], cnt[2*up],
				prod[2*up+1], cnt[2*up+1], k)
		}
		leftProd := 1 % k
		var leftCnt [5]int64
		rightProd := 1 % k
		var rightCnt [5]int64
		l := size + start
		r := size + n
		for l < r {
			if l%2 == 1 {
				leftProd, leftCnt = mergeNodes(
					leftProd, leftCnt, prod[l], cnt[l], k)
				l++
			}
			if r%2 == 1 {
				r--
				rightProd, rightCnt = mergeNodes(
					prod[r], cnt[r], rightProd, rightCnt, k)
			}
			l /= 2
			r /= 2
		}
		_, c := mergeNodes(leftProd, leftCnt, rightProd, rightCnt, k)
		ans = append(ans, c[x])
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3525
	var check int64
	for round := 0; round < 20; round++ {
		nums := make([]int64, 0, 50000)
		for i := 0; i < 50000; i++ {
			nums = append(nums, 1+nextRandom(&seed)%1000)
		}
		queries := make([]int64, 0, 80000)
		for i := 0; i < 20000; i++ {
			queries = append(queries, nextRandom(&seed)%50000)
			queries = append(queries, 1+nextRandom(&seed)%1000)
			queries = append(queries, nextRandom(&seed)%50000)
			queries = append(queries, nextRandom(&seed)%5)
		}
		ans := findXValue(nums, 5, queries)
		for _, a := range ans {
			check = (check*131 + a) % 1000000007
		}
	}
	fmt.Printf("20 rounds: checksum %d\n", check)
}
