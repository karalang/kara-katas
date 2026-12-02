// LeetCode #2654: Minimum Number of Operations to Make All Array Elements
// Equal to 1 -- the ★ arm in Go, benched: with no 1 present, the gcd of
// the stretch from each place carried forward until it reaches 1, and the
// same workload as ones.kara.
package main

import "fmt"

var seed int64 = 2654

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func multiple(d int64) int64 {
	a := nextRandom()
	b := nextRandom()
	return d * ((a*32768+b)%(1000000/d) + 1)
}

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func minOperations(nums []int64) int64 {
	n := int64(len(nums))
	var ones int64
	for _, v := range nums {
		if v == 1 {
			ones++
		}
	}
	if ones > 0 {
		return n - ones
	}
	best := n + 1
	for i := int64(0); i < n; i++ {
		g := nums[i]
		for j := i + 1; j < n; j++ {
			g = gcd(g, nums[j])
			if g == 1 {
				if j-i+1 < best {
					best = j - i + 1
				}
				break
			}
		}
	}
	if best > n {
		return -1
	}
	return best - 1 + n - 1
}

func main() {
	const n = 3000
	nums := make([]int64, n)
	for i := range nums {
		nums[i] = multiple(30)
	}
	divisors := []int64{6, 10, 15}
	var check int64
	for pass := int64(0); pass < 40; pass++ {
		for k := 0; k < 2; k++ {
			a := nextRandom()
			b := nextRandom()
			i := (a*32768 + b) % n
			nums[i] = multiple(divisors[nextRandom()%3])
		}
		for k := 0; k < 2; k++ {
			a := nextRandom()
			b := nextRandom()
			i := (a*32768 + b) % n
			nums[i] = multiple(30)
		}
		answer := minOperations(nums)
		check = (check*1009 + answer + 1 + pass) % 1000000007
	}
	fmt.Printf("40 passes over 3000 numbers: checksum %d\n", check)
}
