// LeetCode #2584: Split the Array to Make Coprime Products -- the ★ arm in
// Go, benched: the same trial division and sweep and the same workload as
// split.kara.
package main

import "fmt"

func findValidSplit(nums []int64) int64 {
	n := len(nums)
	factors := make([][]int64, 0, n)
	last := make(map[int64]int)
	for i := 0; i < n; i++ {
		x := nums[i]
		var primes []int64
		for p := int64(2); p*p <= x; p++ {
			if x%p == 0 {
				primes = append(primes, p)
				for x%p == 0 {
					x /= p
				}
			}
		}
		if x > 1 {
			primes = append(primes, x)
		}
		for _, q := range primes {
			last[q] = i
		}
		factors = append(factors, primes)
	}
	reach := 0
	for i := 0; i < n-1; i++ {
		for _, q := range factors[i] {
			if last[q] > reach {
				reach = last[q]
			}
		}
		if reach == i {
			return int64(i)
		}
	}
	return -1
}

var seed int64 = 2584

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func main() {
	arrays := make([][]int64, 4)
	for a := range arrays {
		arrays[a] = make([]int64, 10000)
		for i := range arrays[a] {
			arrays[a][i] = wide()%1000000 + 1
		}
	}
	count := int64(len(arrays))
	var check int64
	for pass := int64(0); pass < 20; pass++ {
		for a := range arrays {
			at := wide() % 10000
			arrays[a][at] = wide()%1000000 + 1
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			check = (check*31 + findValidSplit(arrays[(start+i)%count]) + 1 + pass) % 1000000007
		}
	}
	fmt.Printf("20 passes over 4 arrays of 10000 values to 10^6: checksum %d\n", check)
}
