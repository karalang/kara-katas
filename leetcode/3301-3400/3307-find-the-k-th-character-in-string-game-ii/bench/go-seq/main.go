// LeetCode #3307 -- the bench, in Go, the same as character.kara: bit i of
// k - 1 set means the k-th character lies in the half added by operation
// i, which moved it on one letter if that operation was a 1.
package main

import "fmt"

func kthCharacter(k int64, operations []int64) byte {
	rest := k - 1
	var shifts int64
	i := 0
	for rest > 0 {
		if rest&1 == 1 && operations[i] == 1 {
			shifts++
		}
		rest >>= 1
		i++
	}
	return byte('a' + shifts%26)
}

var seed int64

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	// 3600 games of 100 operations, the constraints' most, each asked for
	// 200 values of k up to 10^14, all drawn before any is answered
	seed = 3307
	operations := make([][]int64, 3600)
	ks := make([][]int64, 3600)
	for g := 0; g < 3600; g++ {
		operations[g] = make([]int64, 100)
		for i := range operations[g] {
			operations[g][i] = nextRandom() % 2
		}
		ks[g] = make([]int64, 200)
		for q := range ks[g] {
			a := nextRandom()
			b := nextRandom()
			c := nextRandom()
			ks[g][q] = 1 + ((a*32768+b)*32768+c)*3%100000000000000
		}
	}
	var check int64
	for g := 0; g < 3600; g++ {
		for _, k := range ks[g] {
			check = (check*31 + int64(kthCharacter(k, operations[g]))) % 1000000007
		}
	}
	fmt.Printf("3600 games of 200 questions: checksum %d\n", check)
}
