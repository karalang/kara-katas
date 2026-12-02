// LeetCode #2645: Minimum Additions to Make Valid String -- the ★ arm in
// Go, benched: a new copy of "abc" wherever a letter is not after the one
// before it, 3 per copy minus the length, and the same workload as
// additions.kara.
package main

import "fmt"

var seed int64 = 2645

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func addMinimum(letters []byte) int64 {
	copies := int64(1)
	for i := 1; i < len(letters); i++ {
		if letters[i] <= letters[i-1] {
			copies++
		}
	}
	return 3*copies - int64(len(letters))
}

func main() {
	const n = 1000000
	abc := []byte("abc")
	letters := make([]byte, n)
	for i := range letters {
		letters[i] = abc[nextRandom()%3]
	}
	var check int64
	for pass := int64(0); pass < 150; pass++ {
		for k := 0; k < 100; k++ {
			hi := nextRandom()
			i := (hi*32768 + nextRandom()) % n
			letters[i] = abc[nextRandom()%3]
		}
		check = (check*1009 + addMinimum(letters) + pass) % 1000000007
	}
	fmt.Printf("150 passes over 1000000 letters: checksum %d\n", check)
}
