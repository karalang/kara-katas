// LeetCode #2941 bench -- mirror of gcd.kara: for each end, the runs of
// starts sharing a gcd, each with its earliest start.
package main

import "fmt"

func gcd(a, b int64) int64 {
	if b == 0 {
		return a
	}
	return gcd(b, a%b)
}

type run struct{ g, start int64 }

func maxGcdSum(nums []int64, k int64) int64 {
	n := len(nums)
	before := make([]int64, n+1)
	for i := 0; i < n; i++ {
		before[i+1] = before[i] + nums[i]
	}
	var best int64
	var runs []run
	for r := 0; r < n; r++ {
		next := make([]run, 0, len(runs)+1)
		for _, x := range runs {
			h := gcd(x.g, nums[r])
			if len(next) > 0 && next[len(next)-1].g == h {
				continue
			}
			next = append(next, run{h, x.start})
		}
		if len(next) == 0 || next[len(next)-1].g != nums[r] {
			next = append(next, run{nums[r], int64(r)})
		}
		runs = next
		for _, x := range runs {
			if int64(r)-x.start+1 >= k {
				best = max(best, (before[r+1]-before[x.start])*x.g)
			}
		}
	}
	return best
}

var seed int64 = 2941

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 20, 4
	type kase struct {
		nums []int64
		k    int64
	}
	cases := make([]kase, 0, count)
	bases := []int64{1, 2, 6, 12}
	for c := 0; c < count; c++ {
		nums := make([]int64, 100000)
		for i := range nums {
			nums[i] = bases[c%4] * (1 + nextRandom()%30000)
		}
		k := 1 + nextRandom()%1000
		cases = append(cases, kase{nums, k})
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for _, x := range cases {
			check = (check*31 + maxGcdSum(x.nums, x.k)%1000000007 + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d arrays of 100000, %d rounds: checksum %d\n", count, rounds, check)
}
