// LeetCode #2595: Number of Even and Odd Bits -- the ★ arm in Go, benched:
// the same bit walk and the same workload as bits.kara.
package main

import "fmt"

func evenOddBit(n int64) []int64 {
	counts := []int64{0, 0}
	rest := n
	index := 0
	for rest > 0 {
		counts[index] += rest & 1
		rest >>= 1
		index ^= 1
	}
	return counts
}

func main() {
	var check int64
	for sweep := int64(0); sweep < 20000; sweep++ {
		for n := int64(1); n <= 1000; n++ {
			answer := evenOddBit(n)
			check = (check*31 + answer[0]*11 + answer[1] + sweep) % 1000000007
		}
	}
	fmt.Printf("20000 sweeps over 1000 n: checksum %d\n", check)
}
