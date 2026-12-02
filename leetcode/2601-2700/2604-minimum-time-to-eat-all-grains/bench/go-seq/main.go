// LeetCode #2604: Minimum Time to Eat All Grains -- the ★ arm in Go,
// benched: the same binary search and greedy sweep, and the same
// workload as grains.kara.
package main

import (
	"fmt"
	"sort"
)

func everyGrainEaten(hens, grains []int64, t int64) bool {
	j := 0
	for _, h := range hens {
		if j == len(grains) {
			break
		}
		reach := h + t
		if grains[j] < h {
			d := h - grains[j]
			if d > t {
				return false
			}
			reach = max(h+t-2*d, h+(t-d)/2)
		}
		for j < len(grains) && grains[j] <= reach {
			j++
		}
	}
	return j == len(grains)
}

func minimumTime(hens0, grains0 []int64) int64 {
	hens := append([]int64(nil), hens0...)
	grains := append([]int64(nil), grains0...)
	sort.Slice(hens, func(a, b int) bool { return hens[a] < hens[b] })
	sort.Slice(grains, func(a, b int) bool { return grains[a] < grains[b] })
	d0 := hens[0] - grains[0]
	if d0 < 0 {
		d0 = -d0
	}
	lo, hi := int64(0), d0+grains[len(grains)-1]-grains[0]
	for lo < hi {
		mid := (lo + hi) / 2
		if everyGrainEaten(hens, grains, mid) {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	return lo
}

var seed int64 = 2604

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func main() {
	hens := make([]int64, 20000)
	for i := range hens {
		hens[i] = wide() % 1000000001
	}
	grains := make([]int64, 20000)
	for i := range grains {
		grains[i] = wide() % 1000000001
	}
	var check int64
	for pass := int64(0); pass < 60; pass++ {
		for k := 0; k < 10; k++ {
			i := wide() % 20000
			hens[i] = wide() % 1000000001
			j := wide() % 20000
			grains[j] = wide() % 1000000001
		}
		check = (check*31 + minimumTime(hens, grains) + pass) % 1000000007
	}
	fmt.Printf("60 passes over 20000 hens and 20000 grains: checksum %d\n", check)
}
