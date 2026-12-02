// LeetCode #3044 -- the bench twin of primes.kara in Go.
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

func mostFrequentPrime(mat [][]int64) int64 {
	m, n := int64(len(mat)), int64(len(mat[0]))
	counts := make(map[int64]int64)
	for i := int64(0); i < m; i++ {
		for j := int64(0); j < n; j++ {
			for di := int64(-1); di <= 1; di++ {
				for dj := int64(-1); dj <= 1; dj++ {
					if di == 0 && dj == 0 {
						continue
					}
					value := mat[i][j]
					r, c := i+di, j+dj
					for r >= 0 && r < m && c >= 0 && c < n {
						value = value*10 + mat[r][c]
						if value > 10 && isPrime(value) {
							counts[value]++
						}
						r += di
						c += dj
					}
				}
			}
		}
	}
	best, most := int64(-1), int64(0)
	for p, count := range counts {
		if count > most || (count == most && p > best) {
			best, most = p, count
		}
	}
	return best
}

var seed int64 = 3044

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size, rounds := 4000, 6, 5
	cases := make([][][]int64, 0, count)
	for k := 0; k < count; k++ {
		mat := make([][]int64, size)
		for i := range mat {
			mat[i] = make([]int64, size)
			for j := range mat[i] {
				mat[i][j] = 1 + nextRandom()%9
			}
		}
		cases = append(cases, mat)
	}
	check := int64(0)
	for round := 0; round < rounds; round++ {
		for _, mat := range cases {
			check = (check*31 + mostFrequentPrime(mat) + 1 + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d grids of %d by %d, %d rounds: checksum %d\n", count, size, size, rounds, check)
}
