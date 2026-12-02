// LeetCode #1851: Minimum Interval to Include Each Query -- the bench in
// Go: the ★ arm, a binary heap written out as the queue, over 20 calls,
// each on the first 50000 to 99999 of one list of 10^5 intervals, with
// ends up to 10^7 and lengths up to 10^5, and on 5 * 10^4 queries from one
// list of 10^5, both built once, each call's count of intervals and the
// place of its queries drawn from the checksum so far. Each call is handed
// its own copy of its intervals and queries.
package main

import (
	"fmt"
	"sort"
)

type item struct{ size, right int64 }

func less(a, b item) bool { return a.size < b.size || (a.size == b.size && a.right < b.right) }

func minInterval(intervals [][]int64, queries []int64) []int64 {
	byLeft := make([][2]int64, len(intervals))
	for i, v := range intervals {
		byLeft[i] = [2]int64{v[0], v[1]}
	}
	sort.Slice(byLeft, func(i, j int) bool {
		if byLeft[i][0] != byLeft[j][0] {
			return byLeft[i][0] < byLeft[j][0]
		}
		return byLeft[i][1] < byLeft[j][1]
	})
	asked := make([]int, len(queries))
	for i := range asked {
		asked[i] = i
	}
	sort.SliceStable(asked, func(i, j int) bool { return queries[asked[i]] < queries[asked[j]] })
	heap := make([]item, 0, len(intervals))
	answer := make([]int64, len(queries))
	for i := range answer {
		answer[i] = -1
	}
	next := 0
	for _, q := range asked {
		at := queries[q]
		for next < len(byLeft) && byLeft[next][0] <= at {
			heap = append(heap, item{byLeft[next][1] - byLeft[next][0] + 1, byLeft[next][1]})
			for i := len(heap) - 1; i > 0; {
				p := (i - 1) / 2
				if !less(heap[i], heap[p]) {
					break
				}
				heap[i], heap[p] = heap[p], heap[i]
				i = p
			}
			next++
		}
		for len(heap) > 0 && heap[0].right < at {
			heap[0] = heap[len(heap)-1]
			heap = heap[:len(heap)-1]
			for i := 0; ; {
				l, r, m := 2*i+1, 2*i+2, i
				if l < len(heap) && less(heap[l], heap[m]) {
					m = l
				}
				if r < len(heap) && less(heap[r], heap[m]) {
					m = r
				}
				if m == i {
					break
				}
				heap[i], heap[m] = heap[m], heap[i]
				i = m
			}
		}
		if len(heap) > 0 {
			answer[q] = heap[0].size
		}
	}
	return answer
}

var seed int64 = 1851

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	high := nextRandom()
	return high*32768 + nextRandom()
}

func main() {
	intervals := make([][]int64, 100000)
	for i := range intervals {
		left := 1 + wideRandom()%10000000
		right := left + wideRandom()%100000
		if right > 10000000 {
			right = 10000000
		}
		intervals[i] = []int64{left, right}
	}
	queries := make([]int64, 100000)
	for i := range queries {
		queries[i] = 1 + wideRandom()%10000000
	}
	check := int64(0)
	for call := int64(0); call < 20; call++ {
		n := 50000 + (check+call)%50000
		start := (check*7 + call) % 50000
		rows := make([][]int64, n)
		for i := range rows {
			rows[i] = []int64{intervals[i][0], intervals[i][1]}
		}
		q := append([]int64(nil), queries[start:start+50000]...)
		for _, a := range minInterval(rows, q) {
			check = (check*31 + a + 1) % 1000000007
		}
	}
	fmt.Printf("20 calls: checksum %d\n", check)
}
