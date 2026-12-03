// LeetCode #3287 -- the bench, in Go, the same as sequence.kara:
// before[i][j][v], some j of the first i values OR to v; after[i][j][v],
// some j of the values from i on do; the answer is the largest v xor w
// over every split i.
package main

import "fmt"

func cloneLayer(src [][]bool) [][]bool {
	out := make([][]bool, len(src))
	for j := range src {
		out[j] = append([]bool(nil), src[j]...)
	}
	return out
}

func emptyLayer(k int) [][]bool {
	out := make([][]bool, k+1)
	for j := range out {
		out[j] = make([]bool, 128)
	}
	return out
}

func maxValue(nums []int64, k int) int64 {
	n := len(nums)
	before := make([][][]bool, n+1)
	after := make([][][]bool, n+1)
	before[0] = emptyLayer(k)
	before[0][0][0] = true
	for i := 0; i < n; i++ {
		before[i+1] = cloneLayer(before[i])
		for j := 0; j < k; j++ {
			for v := 0; v < 128; v++ {
				if before[i][j][v] {
					before[i+1][j+1][v|int(nums[i])] = true
				}
			}
		}
	}
	after[n] = emptyLayer(k)
	after[n][0][0] = true
	for i := n - 1; i >= 0; i-- {
		after[i] = cloneLayer(after[i+1])
		for j := 0; j < k; j++ {
			for v := 0; v < 128; v++ {
				if after[i+1][j][v] {
					after[i][j+1][v|int(nums[i])] = true
				}
			}
		}
	}
	var best int64
	for i := k; i <= n-k; i++ {
		for v := 0; v < 128; v++ {
			if before[i][k][v] {
				for w := 0; w < 128; w++ {
					if after[i][k][w] && int64(v^w) > best {
						best = int64(v ^ w)
					}
				}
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
	// 6 arrays of 400 values below 2^7, the constraints' most, all drawn
	// before any is answered; asked with k = 200, 175, 150, 125, 100 and
	// 75
	seed := int64(3287)
	arrays := make([][]int64, 6)
	for a := range arrays {
		arrays[a] = make([]int64, 400)
		for i := range arrays[a] {
			arrays[a][i] = nextRandom(&seed) % 128
		}
	}
	ks := []int{200, 175, 150, 125, 100, 75}
	var total, check int64
	for a := 0; a < 6; a++ {
		value := maxValue(arrays[a], ks[a])
		total += value
		check = (check*31 + value) % 1000000007
	}
	fmt.Printf("6 arrays of 400 values: value sum %d, checksum %d\n", total, check)
}
