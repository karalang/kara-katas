// LeetCode #3152 -- the ★ arm in Go: the adjacent pairs that share a
// parity counted by prefix, and a query asks whether the count over its
// pairs is 0.
package main

import "fmt"

func isArraySpecial(nums []int64, queries [][2]int) []bool {
	n := len(nums)
	bad := make([]int64, n)
	for i := 1; i < n; i++ {
		bad[i] = bad[i-1]
		if nums[i]%2 == nums[i-1]%2 {
			bad[i]++
		}
	}
	out := make([]bool, len(queries))
	for k, q := range queries {
		out[k] = bad[q[1]] == bad[q[0]]
	}
	return out
}

var seed int64 = 3152

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw(top int64) int64 {
	a := nextRandom()
	b := nextRandom()
	return (a*32768 + b) % top
}

type testCase struct {
	nums    []int64
	queries [][2]int
}

func main() {
	cases := []testCase{}
	for _, breaks := range []int64{10, 100, 1000, 10000} {
		nums := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			v := 1 + draw(100000)
			if i > 0 && ((v%2 != nums[i-1]%2) != (draw(breaks) != 0)) {
				if v > 1 {
					v--
				} else {
					v = 2
				}
			}
			nums = append(nums, v)
		}
		queries := make([][2]int, 100000)
		for k := range queries {
			from := draw(100000)
			queries[k] = [2]int{int(from), int(min(from+draw(1000), 99999))}
		}
		cases = append(cases, testCase{nums, queries})
	}
	special := int64(0)
	check := int64(0)
	for r := 0; r < 25; r++ {
		for _, c := range cases {
			for i, a := range isArraySpecial(c.nums, c.queries) {
				if a {
					special++
					check = (check*31 + int64(i)) % 1000000007
				}
			}
		}
	}
	fmt.Printf("4 arrays of 100000 values with 100000 queries, 25 rounds: %d special, checksum %d\n", special, check)
}
