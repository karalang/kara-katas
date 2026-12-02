// LeetCode #2902: Count of Sub-Multisets With Bounded Sum -- the bench's
// Go mirror (see ../bounded.kara). The distinct values are sorted from a
// map's keys, as the sorted map gives them.
package main

import (
	"fmt"
	"sort"
)

const MOD = 1000000007

var seed int64 = 2902

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func countSubMultisets(nums []int64, l, r int64) int64 {
	var total int64
	times := map[int64]int64{}
	for _, x := range nums {
		total += x
		times[x]++
	}
	values := make([]int64, 0, len(times))
	for v := range times {
		values = append(values, v)
	}
	sort.Slice(values, func(a, b int) bool { return values[a] < values[b] })
	ways := make([]int64, total+1)
	ways[0] = 1
	for _, v := range values {
		c := times[v]
		if v == 0 {
			continue
		}
		next := make([]int64, total+1)
		for s := int64(0); s <= total; s++ {
			running := ways[s]
			if s >= v {
				running += next[s-v]
			}
			if s >= (c+1)*v {
				running -= ways[s-(c+1)*v]
			}
			next[s] = (running%MOD + MOD) % MOD
		}
		ways = next
	}
	var count int64
	for s := l; s <= r && s <= total; s++ {
		count = (count + ways[s]) % MOD
	}
	return count * (times[0] + 1) % MOD
}

func main() {
	const count, rounds, n = 10, 4, 200
	type kase struct {
		nums []int64
		l, r int64
	}
	cases := []kase{}
	for c := 0; c < count; c++ {
		nums := make([]int64, n)
		var sum int64
		for i := range nums {
			nums[i] = nextRandom() % 200
			sum += nums[i]
		}
		l := nextRandom() % (sum / 2)
		r := l + nextRandom()%(sum-l+1)
		cases = append(cases, kase{nums, l, r})
	}
	var total, check int64
	for round := int64(0); round < rounds; round++ {
		for _, k := range cases {
			got := countSubMultisets(k.nums, k.l, k.r)
			total = (total + got) % MOD
			check = (check*31 + got + round) % MOD
		}
	}
	fmt.Printf("%d cases of %d, %d rounds: counts total %d, checksum %d\n", count, n, rounds, total, check)
}
