// Mirror of inversions.kara (the ★ arm) and its bench.
package main

import "fmt"

const mod = 1000000007

func numberOfPermutations(n int64, requirements [][2]int64) int64 {
	need := make([]int64, n)
	for i := range need {
		need[i] = -1
	}
	var top int64
	for _, r := range requirements {
		need[r[0]] = r[1]
		top = max(top, r[1])
	}
	ways := make([]int64, top+1)
	if need[0] <= 0 {
		ways[0] = 1
	}
	for i := int64(1); i < n; i++ {
		prefix := make([]int64, top+2)
		for j := int64(0); j <= top; j++ {
			prefix[j+1] = (prefix[j] + ways[j]) % mod
		}
		for j := int64(0); j <= top; j++ {
			low := max(j-i, 0)
			ways[j] = (prefix[j+1] - prefix[low] + mod) % mod
		}
		if need[i] >= 0 {
			for j := int64(0); j <= top; j++ {
				if j != need[i] {
					ways[j] = 0
				}
			}
		}
	}
	return ways[need[n-1]]
}

var seed int64 = 3193

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

// requirements read off a permutation of 0 .. n - 1 made by `swaps`
// random swaps of neighbours
func draw(n, swaps int64, spoil bool) [][2]int64 {
	perm := make([]int64, n)
	for i := range perm {
		perm[i] = int64(i)
	}
	for s := int64(0); s < swaps; s++ {
		i := nextRandom() % (n - 1)
		perm[i], perm[i+1] = perm[i+1], perm[i]
	}
	var requirements [][2]int64
	var inversions int64
	for end := int64(0); end < n; end++ {
		for k := int64(0); k < end; k++ {
			if perm[k] > perm[end] {
				inversions++
			}
		}
		if end == n-1 || nextRandom()%3 == 0 {
			requirements = append(requirements, [2]int64{end, inversions})
		}
	}
	if spoil {
		requirements[nextRandom()%int64(len(requirements))][1]++
	}
	return requirements
}

func main() {
	var cases [][][2]int64
	for t := 0; t < 40; t++ {
		cases = append(cases, draw(300, 400, t%4 == 3))
	}
	var total, check int64
	for round := 0; round < 12; round++ {
		for _, requirements := range cases {
			ways := numberOfPermutations(300, requirements)
			total += ways
			check = (check*31 + ways) % 1000000007
		}
	}
	fmt.Printf("40 cases of n = 300, 12 rounds: ways sum %d, checksum %d\n", total, check)
}
