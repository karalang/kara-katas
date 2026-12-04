package main

import (
	"fmt"
	"sort"
)

func getStrongest(arr []int32, k int) []int32 {
	sorted := append([]int32(nil), arr...)
	sort.Slice(sorted, func(a, b int) bool { return sorted[a] < sorted[b] })
	m := sorted[(len(sorted)-1)/2]
	lo, hi := 0, len(sorted)-1
	var out []int32
	for len(out) < k {
		if m-sorted[lo] > sorted[hi]-m {
			out = append(out, sorted[lo])
			lo++
		} else {
			out = append(out, sorted[hi])
			hi--
		}
	}
	return out
}

var seed int64 = 1471

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	arrays := make([][]int32, 100)
	for p := range arrays {
		arrays[p] = make([]int32, 10000)
		for i := range arrays[p] {
			arrays[p][i] = int32(nextRandom()%200001 - 100000)
		}
	}
	var check int64
	for pass := int64(0); pass < 20; pass++ {
		for p := 0; p < 100; p++ {
			i := check % 10000
			arrays[p][i] = int32(check/7%200001 - 100000)
			got := getStrongest(arrays[p], 5000)
			var s int64
			for _, x := range got {
				v := int64(x) + 200000
				s += v * v
			}
			check = (check*31 + s%1000000007 + pass) % 1000000007
		}
	}
	fmt.Printf("20 passes over 100 arrays of 10^4 values: checksum %d\n", check)
}
