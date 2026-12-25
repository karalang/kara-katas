// Bench for LeetCode #3574: the star arm
// on 20 cases of n = 1500 with k = 750,
// generated in the loop from the LCG (seed
// 3574, continuing across cases): each
// value combines two draws as
// 1 + (hi * 32768 + lo) % 1000000000.
// Generation is inside the timed region
// for every implementation. The sink folds
// every answer as check = (check * 131 +
// got % 1000000007) % 1000000007 and prints
// "20 cases: checksum N".

package main

import "fmt"

func gcd2(a, b int64) int64 {
	for b != 0 {
		t := a % b
		a = b
		b = t
	}
	return a
}

func valuation(x int64) int64 {
	var v int64
	for x%2 == 0 {
		x /= 2
		v++
	}
	return v
}

func maxGcdScore(nums []int64, k int64) int64 {
	n := len(nums)
	vals := make([]int64, n)
	for i, x := range nums {
		vals[i] = valuation(x)
	}
	var best int64
	for i := 0; i < n; i++ {
		var g int64
		minv := int64(64)
		var cnt int64
		for j := i; j < n; j++ {
			g = gcd2(g, nums[j])
			if vals[j] < minv {
				minv = vals[j]
				cnt = 1
			} else if vals[j] == minv {
				cnt++
			}
			gg := g
			if cnt <= k {
				gg = g * 2
			}
			score := int64(j-i+1) * gg
			if score > best {
				best = score
			}
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(3574)
	var check int64
	for c := 0; c < 20; c++ {
		nums := make([]int64, 0, 1500)
		for i := 0; i < 1500; i++ {
			hi := nextRandom(&seed)
			lo := nextRandom(&seed)
			nums = append(nums,
				1+(hi*32768+lo)%1000000000)
		}
		got := maxGcdScore(nums, 750)
		check = (check*131 + got%1000000007) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
