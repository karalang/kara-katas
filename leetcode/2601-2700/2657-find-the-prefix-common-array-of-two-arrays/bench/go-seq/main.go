// LeetCode #2657: Find the Prefix Common Array of Two Arrays -- the ★ arm
// in Go, benched: each number counted as it appears in either array, the
// common count grown the second time a number is seen, and the same
// workload as common.kara.
package main

import "fmt"

var seed int64 = 2657

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func place(n int64) int64 {
	a := nextRandom()
	b := nextRandom()
	return (a*32768 + b) % n
}

func findThePrefixCommonArray(a, b []int64) []int64 {
	n := len(a)
	seen := make([]int64, n+1)
	var common int64
	out := []int64{}
	for i := 0; i < n; i++ {
		for _, x := range [2]int64{a[i], b[i]} {
			seen[x]++
			if seen[x] == 2 {
				common++
			}
		}
		out = append(out, common)
	}
	return out
}

func main() {
	const n = 500000
	a := make([]int64, n)
	b := make([]int64, n)
	for i := range a {
		a[i] = int64(i + 1)
		b[i] = int64(i + 1)
	}
	for i := int64(n - 1); i >= 1; i-- {
		j := place(i + 1)
		a[i], a[j] = a[j], a[i]
		k := place(i + 1)
		b[i], b[k] = b[k], b[i]
	}
	var check int64
	for pass := int64(0); pass < 40; pass++ {
		for t := 0; t < 1000; t++ {
			i := place(n)
			j := place(n)
			a[i], a[j] = a[j], a[i]
			k := place(n)
			l := place(n)
			b[k], b[l] = b[l], b[k]
		}
		var total int64
		for _, c := range findThePrefixCommonArray(a, b) {
			total += c
		}
		check = (check*1009 + total + pass) % 1000000007
	}
	fmt.Printf("40 passes over two permutations of 500000: checksum %d\n", check)
}
