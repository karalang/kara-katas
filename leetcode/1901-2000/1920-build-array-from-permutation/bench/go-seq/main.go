// LeetCode #1920: Build Array from Permutation -- bench: the ★ arm over 20
// permutations of 1000 places built once, 500000 calls
package main

import "fmt"

func buildArray(nums []int64) []int64 {
	ans := make([]int64, len(nums))
	for i, x := range nums {
		ans[i] = nums[x]
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func permutation(seed *int64, n int64) []int64 {
	p := make([]int64, n)
	for i := range p {
		p[i] = int64(i)
	}
	for i := n - 1; i >= 1; i-- {
		j := nextRandom(seed) % (i + 1)
		p[i], p[j] = p[j], p[i]
	}
	return p
}

func main() {
	seed := int64(1920)
	perms := make([][]int64, 0, 20)
	for k := 0; k < 20; k++ {
		perms = append(perms, permutation(&seed, 1000))
	}
	check := int64(0)
	for i := int64(0); i < 500000; i++ {
		ans := buildArray(perms[(check+i)%20])
		check = (check*31 + ans[check%1000] + int64(len(ans))) % 1000000007
	}
	fmt.Printf("500000 calls: checksum %d\n", check)
}
