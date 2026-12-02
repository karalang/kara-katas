// LeetCode #3094 bench -- the ★ arm's mirror: the zeros counted with 0,
// each bit asked once and again to flip n back.
package main

import "fmt"

type api struct{ n int64 }

func (a *api) commonBits(num int64) int64 {
	var same int64
	for i := 0; i < 30; i++ {
		if (a.n>>i)&1 == (num>>i)&1 {
			same++
		}
	}
	a.n ^= num
	return same
}

func findNumber(a *api) int64 {
	zeros := a.commonBits(0)
	var n int64
	for i := 0; i < 30; i++ {
		if a.commonBits(1<<i) > zeros {
			n |= 1 << i
		}
		a.commonBits(1 << i)
	}
	return n
}

var seed int64 = 3094

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count := 30000
	hidden := make([]int64, count)
	for k := range hidden {
		hi := nextRandom()
		hidden[k] = (hi<<15 | nextRandom()) % (1 << 30)
	}
	var check int64
	for _, n := range hidden {
		check = (check*31 + findNumber(&api{n})) % 1000000007
	}
	fmt.Printf("%d hidden numbers: checksum %d\n", count, check)
}
