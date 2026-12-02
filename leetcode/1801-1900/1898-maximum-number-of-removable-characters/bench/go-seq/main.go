// LeetCode #1898: Maximum Number of Removable Characters --
// the bench in Go: the ★ arm over 100 calls on 20 strings of 10^5 random
// letters, each with a removal order of all but one place, built once,
// each call's case drawn from the checksum so far.
package main

import "fmt"

func maximumRemovals(s, p string, removable []int64) int64 {
	m := int64(len(removable))
	turn := make([]int64, len(s))
	for i := range turn {
		turn[i] = m
	}
	for i, r := range removable {
		turn[r] = int64(i)
	}
	keeps := func(k int64) bool {
		j := 0
		for i := 0; i < len(s); i++ {
			if j < len(p) && turn[i] >= k && s[i] == p[j] {
				j++
			}
		}
		return j == len(p)
	}
	lo, hi := int64(0), m
	for lo < hi {
		mid := (lo + hi + 1) / 2
		if keeps(mid) {
			lo = mid
		} else {
			hi = mid - 1
		}
	}
	return lo
}

var seed int64 = 1898

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	strings := make([]string, 20)
	subs := make([]string, 20)
	orders := make([][]int64, 20)
	for c := 0; c < 20; c++ {
		b := make([]byte, 100000)
		for i := range b {
			b[i] = byte('a' + nextRandom()%26)
		}
		pb := make([]byte, 2000)
		for i := range pb {
			pb[i] = b[i*50]
		}
		order := make([]int64, 100000)
		for i := range order {
			order[i] = int64(i)
		}
		for i := 99999; i >= 1; i-- {
			j := nextRandom() % int64(i+1)
			order[i], order[j] = order[j], order[i]
		}
		strings[c] = string(b)
		subs[c] = string(pb)
		orders[c] = order[:99999]
	}
	var check int64
	for call := int64(0); call < 100; call++ {
		c := (check*7 + call) % 20
		check = (check*31 + maximumRemovals(strings[c], subs[c], orders[c])) % 1000000007
	}
	fmt.Printf("100 calls: checksum %d\n", check)
}
