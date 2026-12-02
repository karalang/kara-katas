// LeetCode #1866: Number of Ways to Rearrange Sticks With K Sticks Visible
// -- the bench in Go: the same ★ algorithm and workload as
// rearrange_sticks.kara.
package main

import "fmt"

const MOD = 1000000007

func rearrangeSticks(n, k int64) int64 {
	ways := make([]int64, k+1)
	ways[0] = 1
	for i := int64(1); i <= n; i++ {
		for j := k; j >= 1; j-- {
			ways[j] = (ways[j-1] + (i-1)*ways[j]) % MOD
		}
		ways[0] = 0
	}
	return ways[k]
}

func main() {
	var check int64
	for call := int64(0); call < 600; call++ {
		r := check*7 + call
		n := 500 + r%501
		k := 1 + r%n
		check = (check*31 + rearrangeSticks(n, k)) % 1000000007
	}
	fmt.Printf("600 calls: checksum %d\n", check)
}
