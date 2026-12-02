// Mirror of value.kara's bench (the ★ arm).
package main

import "fmt"

const mod = 1000000007

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func valueAfterKSeconds(n, k int64) int64 {
	a := make([]int64, n)
	for i := range a {
		a[i] = 1
	}
	for s := int64(0); s < k; s++ {
		for i := int64(1); i < n; i++ {
			a[i] = (a[i] + a[i-1]) % mod
		}
	}
	return a[n-1]
}

func main() {
	seed := int64(3179)
	ns := make([]int64, 48)
	ks := make([]int64, 48)
	for t := 0; t < 48; t++ {
		ns[t] = 900 + nextRandom(&seed)%101
		ks[t] = 900 + nextRandom(&seed)%101
	}
	total := int64(0)
	check := int64(0)
	for t := 0; t < 48; t++ {
		value := valueAfterKSeconds(ns[t], ks[t])
		total = (total + value) % mod
		check = (check*31 + value) % mod
	}
	fmt.Printf("48 pairs of n and k from 900 to 1000: value sum %d, checksum %d\n", total, check)
}
