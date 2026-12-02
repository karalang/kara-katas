// LeetCode #1994: The Number of Good Subsets -- bench, the ★ arm in Go
package main

import "fmt"

const mod = 1_000_000_007

var primes = [10]int64{2, 3, 5, 7, 11, 13, 17, 19, 23, 29}

func primeMask(v int64) int64 {
	var mask int64
	x := v
	for i := 0; i < 10; i++ {
		p := primes[i]
		if x%p == 0 {
			x /= p
			if x%p == 0 {
				return -1
			}
			mask |= 1 << i
		}
	}
	return mask
}

func numberOfGoodSubsets(nums []int64) int64 {
	count := make([]int64, 31)
	for _, x := range nums {
		count[x]++
	}
	ways := make([]int64, 1024)
	ways[0] = 1
	for v := int64(2); v < 31; v++ {
		m := primeMask(v)
		if count[v] == 0 || m < 0 {
			continue
		}
		for mask := int64(1023); mask >= 0; mask-- {
			if mask&m == 0 {
				ways[mask|m] = (ways[mask|m] + ways[mask]*count[v]) % mod
			}
		}
	}
	var total int64
	for mask := 1; mask < 1024; mask++ {
		total = (total + ways[mask]) % mod
	}
	for k := int64(0); k < count[1]; k++ {
		total = total * 2 % mod
	}
	return total
}

var seed int64 = 1994

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	lists := make([][]int64, 10)
	for t := range lists {
		lists[t] = make([]int64, 20000)
		for i := range lists[t] {
			lists[t][i] = 1 + nextRandom()%30
		}
	}
	var check int64
	for r := 0; r < 2000; r++ {
		check = (check*31 + numberOfGoodSubsets(lists[check%10])) % 1000000007
	}
	fmt.Printf("2000 calls: checksum %d\n", check)
}
