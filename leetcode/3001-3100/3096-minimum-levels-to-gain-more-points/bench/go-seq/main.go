// LeetCode #3096 bench -- the ★ arm's mirror: the run's total of +1 and
// -1, then Alice's running score against the total minus it.
package main

import "fmt"

func minimumLevels(possible []int64) int64 {
	var total int64
	for _, p := range possible {
		total += 2*p - 1
	}
	var alice int64
	for i := 0; i < len(possible)-1; i++ {
		alice += 2*possible[i] - 1
		if alice > total-alice {
			return int64(i) + 1
		}
	}
	return -1
}

var seed int64 = 3096

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	runs, n := 20, 1000000
	cases := make([][]int64, runs)
	for r := range cases {
		// possible with chance 40 to 78 in 100, rising with the run
		chance := int64(40 + 2*r)
		p := make([]int64, n)
		for j := range p {
			if nextRandom()%100 < chance {
				p[j] = 1
			}
		}
		cases[r] = p
	}
	var check int64
	for _, p := range cases {
		check = (check*31 + minimumLevels(p) + 1) % 1000000007
	}
	fmt.Printf("%d runs of %d levels: checksum %d\n", runs, n, check)
}
