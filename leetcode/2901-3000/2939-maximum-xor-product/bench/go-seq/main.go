// LeetCode #2939 bench -- mirror of xor.kara: shared low bits set in both
// factors, each differing bit, highest first, given to the factor
// smaller on the bits above.
package main

import "fmt"

const mod = 1000000007

func maximumXorProduct(a, b, n int64) int64 {
	var x int64
	for i := n - 1; i >= 0; i-- {
		bit := int64(1) << i
		aboveA := (a ^ x) >> (i + 1)
		aboveB := (b ^ x) >> (i + 1)
		if a&bit == b&bit {
			if a&bit == 0 {
				x |= bit
			}
		} else if aboveA <= aboveB {
			if a&bit == 0 {
				x |= bit
			}
		} else if b&bit == 0 {
			x |= bit
		}
	}
	return ((a ^ x) % mod) * ((b ^ x) % mod) % mod
}

var seed int64 = 2939

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomBelow(bits int64) int64 {
	var x int64
	for i := 0; i < 4; i++ {
		x = x*32768 + nextRandom()
	}
	return x % (int64(1) << bits)
}

func main() {
	count, rounds := 100000, 5
	cases := make([][3]int64, 0, count)
	for c := 0; c < count; c++ {
		a := randomBelow(50)
		b := randomBelow(50)
		n := 40 + nextRandom()%11
		cases = append(cases, [3]int64{a, b, n})
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for _, t := range cases {
			check = (check*31 + maximumXorProduct(t[0], t[1], t[2]) + int64(round)) % mod
		}
	}
	fmt.Printf("%d triples, %d rounds: checksum %d\n", count, rounds, check)
}
