// LeetCode #2999: Count the Number of Powerful Integers -- the bench
// twin of powerful.kara: the count up to n, walking n's prefix digit by
// digit, taken at finish and at start - 1.
package main

import (
	"fmt"
	"strconv"
)

func ipow(b int64, e int) int64 {
	r := int64(1)
	for ; e > 0; e-- {
		r *= b
	}
	return r
}

func upTo(n, limit int64, s string) int64 {
	t := strconv.FormatInt(n, 10)
	if len(t) < len(s) {
		return 0
	}
	free := len(t) - len(s)
	count := int64(0)
	for i := 0; i < free; i++ {
		d := int64(t[i] - '0')
		rest := free - i - 1
		if d > limit {
			return count + ipow(limit+1, rest+1)
		}
		count += d * ipow(limit+1, rest)
	}
	if t[free:] >= s {
		count++
	}
	return count
}

func numberOfPowerfulInt(start, finish, limit int64, s string) int64 {
	return upTo(finish, limit, s) - upTo(start-1, limit, s)
}

var seed int64 = 2999

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func someNumber(most int64) int64 {
	length := 1 + nextRandom()%most
	x := 1 + nextRandom()%9
	for i := int64(1); i < length; i++ {
		x = x*10 + nextRandom()%10
	}
	return x
}

type kase struct {
	start, finish, limit int64
	s                    string
}

func main() {
	count, rounds := 500000, int64(10)
	cases := make([]kase, 0, count)
	for c := 0; c < count; c++ {
		finish := someNumber(15)
		start := 1 + someNumber(15)%finish
		limit := 1 + nextRandom()%9
		length := 1 + nextRandom()%int64(len(strconv.FormatInt(finish, 10)))
		s := strconv.FormatInt(1+nextRandom()%limit, 10)
		for i := int64(1); i < length; i++ {
			s += strconv.FormatInt(nextRandom()%(limit+1), 10)
		}
		cases = append(cases, kase{start, finish, limit, s})
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, k := range cases {
			check = (check*31 + numberOfPowerfulInt(k.start, k.finish, k.limit, k.s)%1000000007 + round) % 1000000007
		}
	}
	fmt.Printf("%d cases, %d rounds: checksum %d\n", count, rounds, check)
}
