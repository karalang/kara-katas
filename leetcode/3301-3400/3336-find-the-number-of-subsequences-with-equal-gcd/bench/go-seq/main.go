// LeetCode #3336 -- the bench in Go, the ★ arm: a table by the gcd of the
// first subsequence and the gcd of the second, 0 standing for one still
// empty: each number is left out, or joins the first, or joins the
// second, moving its count to the new pair of gcds. The answer is the
// pairs whose two gcds are the same and not 0.
package main

import "fmt"

const mod = 1000000007

func gcd(a, b int64) int64 {
	if b == 0 {
		return a
	}
	return gcd(b, a%b)
}

func subsequencePairCount(nums []int64) int64 {
	var m int64
	for _, x := range nums {
		m = max(m, x)
	}
	ways := make([][]int64, m+1)
	for i := range ways {
		ways[i] = make([]int64, m+1)
	}
	ways[0][0] = 1
	for _, x := range nums {
		next := make([][]int64, m+1)
		for i := range next {
			next[i] = append([]int64(nil), ways[i]...)
		}
		for g1 := int64(0); g1 <= m; g1++ {
			for g2 := int64(0); g2 <= m; g2++ {
				w := ways[g1][g2]
				if w != 0 {
					first := gcd(g1, x)
					next[first][g2] = (next[first][g2] + w) % mod
					second := gcd(g2, x)
					next[g1][second] = (next[g1][second] + w) % mod
				}
			}
		}
		ways = next
	}
	var count int64
	for g := int64(1); g <= m; g++ {
		count = (count + ways[g][g]) % mod
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 4 arrays of 200 numbers, the constraints' most, from 1 to 200, the
	// largest, all drawn before any is answered
	seed := int64(3336)
	arrays := [][]int64{}
	for a := 0; a < 4; a++ {
		nums := make([]int64, 200)
		for i := range nums {
			nums[i] = 1 + nextRandom(&seed)%200
		}
		arrays = append(arrays, nums)
	}
	var total, check int64
	for _, nums := range arrays {
		count := subsequencePairCount(nums)
		total += count
		check = (check*31 + count) % 1000000007
	}
	fmt.Printf("%d arrays of 200 numbers: sum %d, checksum %d\n", len(arrays), total, check)
}
