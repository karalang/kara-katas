// LeetCode #3343 -- the bench in Go, the ★ arm: the digits counted, then
// a table over them from 0 to 9 of the ways to fill `e` even positions
// with digits summing to `s`, each digit's copies split between the
// even and odd positions still free by two binomials from Pascal's
// triangle.
package main

import (
	"fmt"
	"strings"
)

const mod = 1000000007

func table(rows, cols int64) [][]int64 {
	t := make([][]int64, rows)
	for i := range t {
		t[i] = make([]int64, cols)
	}
	return t
}

func countBalancedPermutations(num string) int64 {
	n := int64(len(num))
	count := make([]int64, 10)
	var total int64
	for i := 0; i < len(num); i++ {
		d := int64(num[i] - '0')
		count[d]++
		total += d
	}
	if total%2 == 1 {
		return 0
	}
	half, evens, odds := total/2, (n+1)/2, n/2
	choose := table(n+1, n+1)
	for i := int64(0); i <= n; i++ {
		choose[i][0] = 1
		for j := int64(1); j <= i; j++ {
			choose[i][j] = (choose[i-1][j-1] + choose[i-1][j]) % mod
		}
	}
	ways := table(evens+1, half+1)
	ways[0][0] = 1
	var placed int64
	for d := int64(0); d < 10; d++ {
		c := count[d]
		next := table(evens+1, half+1)
		for e := int64(0); e <= evens; e++ {
			o := placed - e
			if o < 0 || o > odds {
				continue
			}
			for s := int64(0); s <= half; s++ {
				if ways[e][s] == 0 {
					continue
				}
				for k := int64(0); k <= c; k++ {
					ne, no, ns := e+k, o+c-k, s+d*k
					if ne > evens || no > odds || ns > half {
						continue
					}
					spread := choose[evens-e][k] * choose[odds-o][c-k] % mod
					next[ne][ns] = (next[ne][ns] + ways[e][s]*spread) % mod
				}
			}
		}
		ways = next
		placed += c
	}
	return ways[evens][half]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 320 strings of 80 digits, the constraints' most, all drawn before
	// any is answered: 79 random digits and a last one that makes the
	// sum even
	seed := int64(3343)
	nums := []string{}
	for g := 0; g < 320; g++ {
		var b strings.Builder
		var sum int64
		for i := 0; i < 79; i++ {
			d := nextRandom(&seed) % 10
			sum += d
			b.WriteByte(byte('0' + d))
		}
		last := 2*(nextRandom(&seed)%5) + sum%2
		b.WriteByte(byte('0' + last))
		nums = append(nums, b.String())
	}
	var total, check int64
	for _, num := range nums {
		ways := countBalancedPermutations(num)
		total += ways
		check = (check*31 + ways) % 1000000007
	}
	fmt.Printf("%d strings of 80 digits: sum %d, checksum %d\n", len(nums), total, check)
}
