// LeetCode #2572: Count the Number of Square-Free Subsets -- the ★ arm's
// subsets counted by prime mask, benched; mirrors square.kara.
package main

import "fmt"

const mod = 1000000007

var primes = [10]int64{2, 3, 5, 7, 11, 13, 17, 19, 23, 29}

func primeMask(x int64) int64 {
	var mask int64
	for i, p := range primes {
		if x%(p*p) == 0 {
			return -1
		}
		if x%p == 0 {
			mask |= 1 << i
		}
	}
	return mask
}

func squareFreeSubsets(nums []int64) int64 {
	ways := make([]int64, 1<<10)
	ways[0] = 1
	for _, x := range nums {
		m := primeMask(x)
		if m >= 0 {
			for mask := int64(1<<10 - 1); mask >= 0; mask-- {
				if mask&m == 0 {
					ways[mask|m] = (ways[mask|m] + ways[mask]) % mod
				}
			}
		}
	}
	var sum int64
	for _, w := range ways {
		sum += w
	}
	return (sum - 1) % mod
}

var seed int64 = 2572

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	arrays := make([][]int64, 100)
	for a := range arrays {
		arrays[a] = make([]int64, 1000)
		for i := range arrays[a] {
			arrays[a][i] = nextRandom()%30 + 1
		}
	}
	count := int64(len(arrays))
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		for a := range arrays {
			at := nextRandom() % 1000
			arrays[a][at] = nextRandom()%30 + 1
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			check = (check*31 + squareFreeSubsets(arrays[(start+i)%count]) + pass) % mod
		}
	}
	fmt.Printf("10 passes over 100 arrays of 1000 numbers: checksum %d\n", check)
}
