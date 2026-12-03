// LeetCode #3274 -- the bench, in Go, the same as color.kara: a square's
// colour is the parity of its file plus its rank, and two squares match
// when the parities do.
package main

import "fmt"

func parity(square string) int64 {
	return int64((square[0]-'a')+(square[1]-'1')) % 2
}

func checkTwoChessboards(coordinate1, coordinate2 string) bool {
	return parity(coordinate1) == parity(coordinate2)
}

var seed int64 = 3274

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	// 4000000 random pairs of the 64 squares, all drawn before any is
	// answered
	squares := make([]string, 64)
	for i := 0; i < 64; i++ {
		squares[i] = string([]byte{byte('a' + i/8), byte('1' + i%8)})
	}
	type pair struct{ a, b int64 }
	pairs := make([]pair, 0)
	for i := 0; i < 4000000; i++ {
		a := nextRandom() % 64
		b := nextRandom() % 64
		pairs = append(pairs, pair{a, b})
	}
	var same, check int64
	for _, p := range pairs {
		var bit int64
		if checkTwoChessboards(squares[p.a], squares[p.b]) {
			bit = 1
		}
		same += bit
		check = (check*2 + bit) % 1000000007
	}
	fmt.Printf("4000000 random pairs: %d the same colour, checksum %d\n", same, check)
}
