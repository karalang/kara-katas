// LeetCode #3270 -- the bench, in Go, the same as key.kara: for each of
// the four places, the smallest of the three numbers' digits there.
package main

import "fmt"

func generateKey(num1, num2, num3 int64) int64 {
	var key int64
	place := int64(1)
	for i := 0; i < 4; i++ {
		digit := min(num1/place%10, num2/place%10, num3/place%10)
		key += digit * place
		place *= 10
	}
	return key
}

var seed int64 = 3270

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	// 2000000 random triples from 1 to 9999, the constraints' range, all
	// drawn before any is answered
	type triple struct{ a, b, c int64 }
	triples := make([]triple, 0)
	for i := 0; i < 2000000; i++ {
		a := 1 + nextRandom()%9999
		b := 1 + nextRandom()%9999
		c := 1 + nextRandom()%9999
		triples = append(triples, triple{a, b, c})
	}
	var total, check int64
	for _, t := range triples {
		key := generateKey(t.a, t.b, t.c)
		total += key
		check = (check*31 + key) % 1000000007
	}
	fmt.Printf("2000000 random triples: key sum %d, checksum %d\n", total, check)
}
