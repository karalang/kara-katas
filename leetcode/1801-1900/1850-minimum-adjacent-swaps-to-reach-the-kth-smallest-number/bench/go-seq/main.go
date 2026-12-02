// LeetCode #1850: Minimum Adjacent Swaps to Reach the Kth Smallest Number
// -- the bench in Go: the ★ arm over 5 * 10^4 calls on ten strings of 1000
// random digits, built once, each call's string and k, from 1 to 1000,
// drawn from the checksum so far. Each call is handed the string itself,
// not a copy.
package main

import "fmt"

func nextPermutation(d []byte) {
	n := len(d)
	i := n - 2
	for d[i] >= d[i+1] {
		i--
	}
	j := n - 1
	for d[j] <= d[i] {
		j--
	}
	d[i], d[j] = d[j], d[i]
	for a, b := i+1, n-1; a < b; a, b = a+1, b-1 {
		d[a], d[b] = d[b], d[a]
	}
}

func getMinSwaps(num string, k int64) int64 {
	target := []byte(num)
	current := []byte(num)
	for s := int64(0); s < k; s++ {
		nextPermutation(target)
	}
	swaps := int64(0)
	for i := range current {
		j := i
		for current[j] != target[i] {
			j++
		}
		for j > i {
			current[j], current[j-1] = current[j-1], current[j]
			j--
			swaps++
		}
	}
	return swaps
}

var seed int64 = 1850

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	nums := make([]string, 10)
	for s := range nums {
		b := make([]byte, 1000)
		for i := range b {
			b[i] = byte('0' + nextRandom()%10)
		}
		nums[s] = string(b)
	}
	check := int64(0)
	for call := int64(0); call < 50000; call++ {
		k := 1 + (check+call)%1000
		check = (check*31 + getMinSwaps(nums[(check*7+call)%10], k)) % 1000000007
	}
	fmt.Printf("50000 calls: checksum %d\n", check)
}
