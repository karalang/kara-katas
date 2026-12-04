// LeetCode #3360 -- the bench in Go, the ★ arm: the game played out, 10
// stones first and one fewer each turn, Alice winning when Bob is the
// one left unable to move.
package main

import "fmt"

func canAliceWin(n int64) bool {
	left := n
	take := int64(10)
	alice := true
	for left >= take {
		left -= take
		take--
		alice = !alice
	}
	return !alice
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 100000 random n from 1 to 50, the constraints' range, drawn once;
	// then 150 passes over all of them
	seed := int64(3360)
	ns := make([]int64, 100000)
	for i := range ns {
		ns[i] = 1 + nextRandom(&seed)%50
	}
	var trues, check int64
	for p := 0; p < 150; p++ {
		for _, n := range ns {
			var got int64
			if canAliceWin(n) {
				got = 1
			}
			trues += got
			check = (check*31 + got + n) % 1000000007
		}
	}
	fmt.Printf("150 passes over 100000 n: %d true, checksum %d\n", trues, check)
}
