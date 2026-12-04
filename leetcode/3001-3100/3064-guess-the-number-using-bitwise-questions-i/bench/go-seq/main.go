// LeetCode #3064 -- the bench, in Go, the same as number.kara: one
// question per bit, 2^i for i from 0 to 29; the answer is 1 exactly when
// n has bit i.
package main

import (
	"fmt"
	"math/bits"
)

// Problem is the judge's side: the hidden number, a count of the
// questions, and whether any asked outside [0, 2^30 - 1].
type Problem struct {
	n          int32
	calls      int64
	outOfRange bool
}

func (p *Problem) commonSetBits(num int32) int32 {
	p.calls++
	if num < 0 || num > (1<<30)-1 {
		p.outOfRange = true
	}
	return int32(bits.OnesCount32(uint32(p.n & num)))
}

func findNumber(problem *Problem) int32 {
	var n int32
	for i := 0; i < 30; i++ {
		if problem.commonSetBits(1<<i) == 1 {
			n |= 1 << i
		}
	}
	return n
}

var seed int64

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	// 700000 hidden numbers from 1 to 2^30 - 1, all drawn before any is
	// found, each with a judge of its own
	seed = 3064
	numbers := make([]int32, 700000)
	for i := range numbers {
		high := nextRandom()
		low := nextRandom()
		numbers[i] = int32(1 + (high*32768+low)%1073741823)
	}
	var total, check, asked int64
	for _, n := range numbers {
		problem := Problem{n: n}
		found := int64(findNumber(&problem))
		asked += problem.calls
		total += found
		check = (check*31 + found) % 1000000007
	}
	fmt.Printf("700000 numbers, %d questions: sum %d, checksum %d\n", asked, total, check)
}
