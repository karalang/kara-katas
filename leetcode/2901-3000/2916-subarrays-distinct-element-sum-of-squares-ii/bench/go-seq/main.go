// LeetCode #2916: Subarrays Distinct Element Sum of Squares II -- the
// bench's Go mirror (see ../counts.kara).
package main

import "fmt"

const mod = 1000000007

var seed int64 = 2916

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func bump(sum, lazy []int64, node int, lo, hi, l, r int64) int64 {
	if r < lo || hi < l {
		return 0
	}
	if l <= lo && hi <= r {
		old := sum[node]
		sum[node] += hi - lo + 1
		lazy[node]++
		return old
	}
	mid := (lo + hi) / 2
	if pending := lazy[node]; pending != 0 {
		sum[2*node] += pending * (mid - lo + 1)
		lazy[2*node] += pending
		sum[2*node+1] += pending * (hi - mid)
		lazy[2*node+1] += pending
		lazy[node] = 0
	}
	old := bump(sum, lazy, 2*node, lo, mid, l, r) + bump(sum, lazy, 2*node+1, mid+1, hi, l, r)
	sum[node] = sum[2*node] + sum[2*node+1]
	return old
}

func sumCounts(nums []int64) int64 {
	n := int64(len(nums))
	sum := make([]int64, 4*n)
	lazy := make([]int64, 4*n)
	last := make([]int64, 100001)
	for i := range last {
		last[i] = -1
	}
	var squares, total int64
	for r := int64(0); r < n; r++ {
		p := last[nums[r]]
		old := bump(sum, lazy, 1, 0, n-1, p+1, r)
		squares = (squares + 2*old + (r - p)) % mod
		total = (total + squares) % mod
		last[nums[r]] = r
	}
	return total
}

func main() {
	const count, rounds, n = 6, 2, 100000
	bounds := []int64{10, 1000, 100000}
	cases := make([][]int64, count)
	for c := 0; c < count; c++ {
		top := bounds[c%3]
		cases[c] = make([]int64, n)
		for i := range cases[c] {
			cases[c][i] = 1 + nextRandom()%top
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + sumCounts(nums) + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d, %d rounds: checksum %d\n", count, n, rounds, check)
}
