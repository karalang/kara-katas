// LeetCode #2552 bench, Go: the ★ arm (a count of triples ending at each
// j, closed by each new index above it in value) over 3 permutations of
// 4000 values, 3 passes.
package main

import "fmt"

var seed int64 = 2552

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func permutation(n int64) []int64 {
	p := make([]int64, n)
	for i := range p {
		p[i] = int64(i) + 1
	}
	for i := n - 1; i >= 1; i-- {
		j := nextRandom() % (i + 1)
		p[i], p[j] = p[j], p[i]
	}
	return p
}

func countQuadruplets(nums []int64) int64 {
	n := len(nums)
	ways := make([]int64, n)
	var total int64
	for k := 0; k < n; k++ {
		var smaller int64
		for j := 0; j < k; j++ {
			if nums[j] < nums[k] {
				smaller++
				total += ways[j]
			} else {
				ways[j] += smaller
			}
		}
	}
	return total
}

func main() {
	perms := make([][]int64, 3)
	for a := range perms {
		perms[a] = permutation(4000)
	}
	n := int64(len(perms))
	var check int64
	for pass := int64(0); pass < 3; pass++ {
		start := check % n
		for i := int64(0); i < n; i++ {
			a := countQuadruplets(perms[(start+i)%n])
			check = (check*31 + a%1000000007 + pass) % 1000000007
		}
	}
	fmt.Printf("3 passes over 3 permutations of 4000 values: checksum %d\n", check)
}
