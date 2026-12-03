// Mirror of points.kara (the ★ arm) and its bench.
package main

import "fmt"

func maximumPoints(enemies []int64, currentEnergy int64) int64 {
	weakest := enemies[0]
	for _, e := range enemies[1:] {
		weakest = min(weakest, e)
	}
	if currentEnergy < weakest {
		return 0
	}
	var sum int64
	for _, e := range enemies {
		sum += e
	}
	return (currentEnergy + sum - weakest) / weakest
}

var seed int64 = 3207

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var enemies [][]int64
	var energies []int64
	for t := 0; t < 20; t++ {
		e := make([]int64, 100000)
		for i := range e {
			hi := nextRandom()
			lo := nextRandom()
			e[i] = 1 + (hi*32768+lo)%1000000000
		}
		hi := nextRandom()
		lo := nextRandom()
		enemies = append(enemies, e)
		energies = append(energies, (hi*32768+lo)%1000000001)
	}
	var total, check int64
	for round := 0; round < 100; round++ {
		for t := range enemies {
			points := maximumPoints(enemies[t], energies[t])
			total += points
			check = (check*31 + points) % 1000000007
		}
	}
	fmt.Printf("20 cases of 100000 enemies, 100 rounds: point sum %d, checksum %d\n", total, check)
}
