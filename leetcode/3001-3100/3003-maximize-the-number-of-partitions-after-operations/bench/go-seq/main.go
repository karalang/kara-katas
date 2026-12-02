// LeetCode #3003: Maximize the Number of Partitions After Operations --
// the bench twin of parts.kara: the greedy cut scanned from each end,
// and each place's two open pieces joined through it.
package main

import (
	"fmt"
	"math/bits"
)

type state struct{ closed, mask, size int64 }

func scan(letters []int64, k int64) []state {
	states := make([]state, 0, len(letters))
	var closed, mask, size int64
	for _, x := range letters {
		states = append(states, state{closed, mask, size})
		bit := int64(1) << x
		if mask&bit == 0 {
			if size == k {
				closed++
				mask = 0
				size = 0
			}
			mask |= bit
			size++
		}
	}
	return states
}

func maxPartitionsAfterOperations(s string, k int64) int64 {
	n := len(s)
	letters := make([]int64, n)
	for i := 0; i < n; i++ {
		letters[i] = int64(s[i] - 'a')
	}
	reversed := make([]int64, n)
	for i := 0; i < n; i++ {
		reversed[i] = letters[n-1-i]
	}
	left := scan(letters, k)
	right := scan(reversed, k)
	best := int64(0)
	for i := 0; i < n; i++ {
		l, r := left[i], right[n-1-i]
		joined := int64(bits.OnesCount64(uint64(l.mask | r.mask)))
		pieces := l.closed + r.closed + 2
		if l.size == k && r.size == k && joined < 26 {
			pieces++
		} else if min(joined+1, 26) <= k {
			pieces--
		}
		best = max(best, pieces)
	}
	return best
}

var seed int64 = 3003

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 200, int64(20)
	type kase struct {
		s string
		k int64
	}
	cases := make([]kase, 0, count)
	alphabets := []int64{3, 6, 26}
	for c := 0; c < count; c++ {
		alphabet := alphabets[nextRandom()%3]
		b := make([]byte, 10000)
		for i := range b {
			b[i] = byte('a' + nextRandom()%alphabet)
		}
		k := 1 + nextRandom()%26
		cases = append(cases, kase{string(b), k})
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, cs := range cases {
			check = (check*31 + maxPartitionsAfterOperations(cs.s, cs.k) + round) % 1000000007
		}
	}
	fmt.Printf("%d strings of 10000 letters, %d rounds: checksum %d\n", count, rounds, check)
}
