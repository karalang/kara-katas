// LeetCode #2961: Double Modular Exponentiation -- Go mirror of
// double.kara (★): ((a^b % 10)^c) % m by two square-and-multiply powers.
package main

import "fmt"

func powerMod(base, exp, modulus int64) int64 {
	result, b, e := 1%modulus, base%modulus, exp
	for e > 0 {
		if e%2 == 1 {
			result = result * b % modulus
		}
		b = b * b % modulus
		e /= 2
	}
	return result
}

func getGoodIndices(variables [][4]int64, target int64) []int64 {
	var good []int64
	for i, v := range variables {
		if powerMod(powerMod(v[0], v[1], 10), v[2], v[3]) == target {
			good = append(good, int64(i))
		}
	}
	return good
}

var seed int64 = 2961

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 10000, 3
	variables := make([][][4]int64, count)
	targets := make([]int64, count)
	for c := 0; c < count; c++ {
		variables[c] = make([][4]int64, 100)
		for i := range variables[c] {
			for p := 0; p < 4; p++ {
				variables[c][i][p] = 1 + nextRandom()%1000
			}
		}
		targets[c] = nextRandom() % 10
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			for _, i := range getGoodIndices(variables[c], targets[c]) {
				check = (check*31 + i + round) % 1000000007
			}
		}
	}
	fmt.Printf("%d lists of 100 variables, %d rounds: checksum %d\n", count, rounds, check)
}
