// Mirror of triplets.kara (the ★ arm) and its bench.
package main

import (
	"fmt"
	"math/bits"
)

func split(values []int64) (int64, int64) {
	var odd int64
	for _, v := range values {
		if bits.OnesCount64(uint64(v))%2 == 1 {
			odd++
		}
	}
	return int64(len(values)) - odd, odd
}

func tripletCount(a, b, c []int64) int64 {
	aEven, aOdd := split(a)
	bEven, bOdd := split(b)
	cEven, cOdd := split(c)
	return aEven*bEven*cEven + aEven*bOdd*cOdd + aOdd*bEven*cOdd + aOdd*bOdd*cEven
}

var seed int64 = 3199

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw() []int64 {
	v := make([]int64, 100)
	for i := range v {
		v[i] = nextRandom() % 101
	}
	return v
}

func main() {
	var triples [][3][]int64
	for t := 0; t < 2000; t++ {
		a := draw()
		b := draw()
		c := draw()
		triples = append(triples, [3][]int64{a, b, c})
	}
	var total, check int64
	for round := 0; round < 60; round++ {
		for _, tr := range triples {
			count := tripletCount(tr[0], tr[1], tr[2])
			total += count
			check = (check*31 + count) % 1000000007
		}
	}
	fmt.Printf("2000 triples of 100 values, 60 rounds: count sum %d, checksum %d\n", total, check)
}
