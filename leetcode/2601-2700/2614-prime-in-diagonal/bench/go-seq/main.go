// LeetCode #2614: Prime In Diagonal -- the ★ arm in Go, benched: trial
// division up to the square root for each diagonal number, and the same
// workload as prime.kara.
package main

import "fmt"

func isPrime(x int64) bool {
	if x < 2 {
		return false
	}
	for d := int64(2); d*d <= x; d++ {
		if x%d == 0 {
			return false
		}
	}
	return true
}

func diagonalPrime(nums [][]int64) int64 {
	n := len(nums)
	var best int64
	for i := 0; i < n; i++ {
		for _, x := range [2]int64{nums[i][i], nums[i][n-1-i]} {
			if x > best && isPrime(x) {
				best = x
			}
		}
	}
	return best
}

var seed int64 = 2614

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func main() {
	const n = 300
	nums := make([][]int64, n)
	for i := range nums {
		nums[i] = make([]int64, n)
		for j := range nums[i] {
			nums[i][j] = wide()%4000000 + 1
		}
	}
	var check int64
	for pass := int64(0); pass < 5000; pass++ {
		for r := 0; r < 10; r++ {
			i := nextRandom() % n
			j := i
			if nextRandom()%2 != 0 {
				j = n - 1 - i
			}
			nums[i][j] = wide()%4000000 + 1
		}
		check = (check*31 + diagonalPrime(nums) + pass) % 1000000007
	}
	fmt.Printf("5000 passes over a 300 by 300 grid: checksum %d\n", check)
}
