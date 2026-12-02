// LeetCode #2918: Minimum Equal Sum of Two Arrays After Replacing Zeros
// -- the bench's Go mirror (see ../sum.kara).
package main

import "fmt"

var seed int64 = 2918

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func minSum(nums1, nums2 []int64) int64 {
	var low1, zeros1, low2, zeros2 int64
	for _, x := range nums1 {
		low1 += x
		if x == 0 {
			low1++
			zeros1++
		}
	}
	for _, x := range nums2 {
		low2 += x
		if x == 0 {
			low2++
			zeros2++
		}
	}
	if low1 < low2 && zeros1 == 0 || low2 < low1 && zeros2 == 0 {
		return -1
	}
	return max(low1, low2)
}

func randomArray(n int, zeroOdds int64) []int64 {
	out := make([]int64, n)
	for i := range out {
		if zeroOdds > 0 && nextRandom()%zeroOdds == 0 {
			out[i] = 0
		} else {
			hi := nextRandom()
			out[i] = 1 + (hi*32768+nextRandom())%1000000
		}
	}
	return out
}

func main() {
	const count, rounds, n = 100, 10, 100000
	odds := []int64{2, 50, 0}
	cases := make([][2][]int64, count)
	for c := 0; c < count; c++ {
		cases[c][0] = randomArray(n, odds[c%3])
		cases[c][1] = randomArray(n, odds[c/3%3])
	}
	var none, check int64
	for r := 0; r < rounds; r++ {
		for _, p := range cases {
			answer := minSum(p[0], p[1])
			if answer < 0 {
				none++
			}
			check = (check*31 + answer + 1) % 1000000007
		}
	}
	fmt.Printf("%d pairs of %d, %d rounds: %d with no equal sum, checksum %d\n", count, n, rounds, none, check)
}
