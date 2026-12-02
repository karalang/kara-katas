// LeetCode #2912: Number of Ways to Reach Destination in the Grid -- the
// bench's Go mirror (see ../ways.kara).
package main

import "fmt"

const mod = 1000000007

var seed int64 = 2912

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func b2i(b bool) int64 {
	if b {
		return 1
	}
	return 0
}

func numberOfWays(n, m, k int64, source, dest [2]int64) int64 {
	sameRow, sameCol := source[0] == dest[0], source[1] == dest[1]
	at, row, col, other := b2i(sameRow && sameCol), b2i(sameRow && !sameCol), b2i(sameCol && !sameRow), b2i(!sameRow && !sameCol)
	for step := int64(0); step < k; step++ {
		nextAt := (row + col) % mod
		nextRow := (at*(m-1) + row*(m-2) + other) % mod
		nextCol := (at*(n-1) + col*(n-2) + other) % mod
		nextOther := (row*(n-1) + col*(m-1) + other*(n+m-4)) % mod
		at, row, col, other = nextAt, nextRow, nextCol, nextOther
	}
	return at
}

func main() {
	const count, k = 200, 100000
	type kase struct {
		n, m         int64
		source, dest [2]int64
	}
	cases := make([]kase, 0, count)
	for c := 0; c < count; c++ {
		a := nextRandom()
		n := 2 + (a*32768+nextRandom())%999999999
		a = nextRandom()
		m := 2 + (a*32768+nextRandom())%999999999
		source := [2]int64{1 + nextRandom()%n, 1 + nextRandom()%m}
		var dest [2]int64
		if nextRandom()%3 == 0 {
			dest[0] = source[0]
		} else {
			dest[0] = 1 + nextRandom()%n
		}
		if nextRandom()%3 == 0 {
			dest[1] = source[1]
		} else {
			dest[1] = 1 + nextRandom()%m
		}
		cases = append(cases, kase{n, m, source, dest})
	}
	var total, check int64
	for _, c := range cases {
		ways := numberOfWays(c.n, c.m, k, c.source, c.dest)
		total = (total + ways) % mod
		check = (check*31 + ways) % mod
	}
	fmt.Printf("%d cases of %d moves: ways total %d, checksum %d\n", count, k, total, check)
}
