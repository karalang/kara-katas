// LeetCode #3155 -- the ★ arm in Go: x upgrades fit exactly when
// x (upgrade + sell) <= money + count sell, so the most is that quotient,
// and never more than the servers there are.
package main

import "fmt"

func maxUpgrades(count, upgrade, sell, money []int64) []int64 {
	out := make([]int64, len(count))
	for i := range count {
		fits := (money[i] + count[i]*sell[i]) / (upgrade[i] + sell[i])
		if fits > count[i] {
			fits = count[i]
		}
		out[i] = fits
	}
	return out
}

var seed int64 = 3155

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw(n int, top int64) []int64 {
	v := make([]int64, n)
	for i := range v {
		a := nextRandom()
		b := nextRandom()
		v[i] = 1 + (a*32768+b)%top
	}
	return v
}

func main() {
	tops := []int64{100000, 10000, 1000, 100}
	cases := make([][][]int64, len(tops))
	for c, top := range tops {
		for k := 0; k < 4; k++ {
			cases[c] = append(cases[c], draw(100000, top))
		}
	}
	var total, check int64
	for r := 0; r < 30; r++ {
		for _, set := range cases {
			for _, a := range maxUpgrades(set[0], set[1], set[2], set[3]) {
				total += a
				check = (check*31 + a) % 1000000007
			}
		}
	}
	fmt.Printf("4 sets of 100000 centres, 30 rounds: %d upgrades, checksum %d\n", total, check)
}
