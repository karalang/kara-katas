// LeetCode #1889: Minimum Space Wasted From Packaging -- the bench in Go: the
// same ★ algorithm and workload as min_wasted_space.kara.
package main

import (
	"fmt"
	"slices"
	"sort"
)

func minWastedSpace(packages []int64, boxes [][]int64) int64 {
	p := slices.Clone(packages)
	slices.Sort(p)
	var total int64
	for _, x := range p {
		total += x
	}
	largest := p[len(p)-1]
	best := int64(-1)
	for _, supplier := range boxes {
		b := slices.Clone(supplier)
		slices.Sort(b)
		if b[len(b)-1] < largest {
			continue
		}
		var space int64
		packed := 0
		for _, size := range b {
			upto := sort.Search(len(p), func(i int) bool { return p[i] > size })
			space += size * int64(upto-packed)
			packed = upto
		}
		if best < 0 || space < best {
			best = space
		}
	}
	if best < 0 {
		return -1
	}
	return (best - total) % 1000000007
}

var seed int64 = 1889

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	type kase struct {
		p []int64
		b [][]int64
	}
	cases := make([]kase, 10)
	for c := range cases {
		p := make([]int64, 100000)
		for i := range p {
			p[i] = 1 + nextRandom()%100000
		}
		b := make([][]int64, 1000)
		for s := range b {
			b[s] = make([]int64, 100)
			for j := range b[s] {
				b[s][j] = 1 + nextRandom()%100000
			}
		}
		cases[c] = kase{p, b}
	}
	var check int64
	for call := int64(0); call < 100; call++ {
		k := cases[(check*7+call)%10]
		check = (check*31 + minWastedSpace(k.p, k.b) + 1) % 1000000007
	}
	fmt.Printf("100 calls: checksum %d\n", check)
}
