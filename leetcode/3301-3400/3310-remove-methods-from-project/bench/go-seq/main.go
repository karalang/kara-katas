// LeetCode #3310 -- the bench, in Go, the same as methods.kara:
// breadth-first from k over the invocations marks the suspicious
// methods; a call into them from outside keeps everything, otherwise
// the rest remain.
package main

import "fmt"

func remainingMethods(n, k int64, invocations [][]int64) []int64 {
	calls := make([][]int64, n)
	for _, edge := range invocations {
		calls[edge[0]] = append(calls[edge[0]], edge[1])
	}
	suspicious := make([]bool, n)
	suspicious[k] = true
	queue := []int64{k}
	for head := 0; head < len(queue); head++ {
		m := queue[head]
		for _, next := range calls[m] {
			if !suspicious[next] {
				suspicious[next] = true
				queue = append(queue, next)
			}
		}
	}
	all := make([]int64, 0, n)
	for _, edge := range invocations {
		if !suspicious[edge[0]] && suspicious[edge[1]] {
			for m := int64(0); m < n; m++ {
				all = append(all, m)
			}
			return all
		}
	}
	for m := int64(0); m < n; m++ {
		if !suspicious[m] {
			all = append(all, m)
		}
	}
	return all
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

type project struct {
	invocations [][]int64
	ks          []int64
}

func main() {
	// 6 projects of 100000 methods, the constraints' most, in groups of 8
	// that call only forward within the group, with 100000 distinct
	// invocations, each asked about 8 methods k; all drawn before any is
	// answered
	n := int64(100000)
	seed := int64(3310)
	cases := []project{}
	for p := 0; p < 6; p++ {
		invocations := [][]int64{}
		seen := map[int64]bool{}
		for int64(len(invocations)) < n {
			group := nextRandom(&seed) % (n / 8)
			a := group*8 + nextRandom(&seed)%8
			b := group*8 + nextRandom(&seed)%8
			if a < b && !seen[a*n+b] {
				seen[a*n+b] = true
				invocations = append(invocations, []int64{a, b})
			}
		}
		ks := make([]int64, 8)
		for q := range ks {
			ks[q] = nextRandom(&seed) % n
		}
		cases = append(cases, project{invocations, ks})
	}
	count, check := int64(0), int64(0)
	for _, c := range cases {
		for _, k := range c.ks {
			left := remainingMethods(n, k, c.invocations)
			total := int64(0)
			for _, m := range left {
				total += m
			}
			count += int64(len(left))
			check = (check*31 + int64(len(left)) + total%1000000007) % 1000000007
		}
	}
	fmt.Printf("%d projects of %d methods, 8 questions each: %d methods left, checksum %d\n", len(cases), n, count, check)
}
