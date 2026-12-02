// LeetCode #2938 bench -- mirror of steps.kara: walking the row, each
// white ball adds the black balls seen so far.
package main

import "fmt"

func minimumSteps(s string) int64 {
	var black, steps int64
	for _, c := range s {
		if c == '1' {
			black++
		} else {
			steps += black
		}
	}
	return steps
}

var seed int64 = 2938

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 40, 30
	cases := make([]string, 0, count)
	for c := 0; c < count; c++ {
		chance := 1 + nextRandom()%99
		b := make([]byte, 100000)
		for i := range b {
			if nextRandom()%100 < chance {
				b[i] = '1'
			} else {
				b[i] = '0'
			}
		}
		cases = append(cases, string(b))
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for _, s := range cases {
			check = (check*31 + minimumSteps(s) + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d rows of 100000, %d rounds: checksum %d\n", count, rounds, check)
}
