// LeetCode #3153 -- the ★ arm in Go: a count of each digit seen at each
// position gives each value's share directly.
package main

import "fmt"

func sumDigitDifferences(nums []int64) int64 {
	var seen [][10]int64
	var total int64
	for i, x := range nums {
		v := x
		p := 0
		for v > 0 {
			if p == len(seen) {
				seen = append(seen, [10]int64{})
			}
			d := v % 10
			total += int64(i) - seen[p][d]
			seen[p][d]++
			v /= 10
			p++
		}
	}
	return total
}

var seed int64 = 3153

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	cases := make([][]int64, 6)
	for c := 0; c < 6; c++ {
		nums := make([]int64, 100000)
		for i := range nums {
			v := 1 + nextRandom()%9
			for k := 1; k < 9-c; k++ {
				v = v*10 + nextRandom()%10
			}
			nums[i] = v
		}
		cases[c] = nums
	}
	var check int64
	for r := 0; r < 5; r++ {
		for _, nums := range cases {
			check = (check*31 + sumDigitDifferences(nums)) % 1000000007
		}
	}
	fmt.Printf("6 arrays of 100000 values, 5 rounds: checksum %d\n", check)
}
