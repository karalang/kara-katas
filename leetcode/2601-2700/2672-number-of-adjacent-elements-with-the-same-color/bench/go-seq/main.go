// LeetCode #2672: Number of Adjacent Elements With the Same Color -- the ★
// arm in Go, benched: a count of equal coloured pairs, each paint taking
// away the place's old pairs and adding its new ones; the same workload as
// adjacent.kara.
package main

import "fmt"

type query struct{ i, c int64 }

func colorTheArray(n int64, queries []query) []int64 {
	colors := make([]int64, n)
	pairs := int64(0)
	answer := make([]int64, 0, len(queries))
	for _, q := range queries {
		i, c := q.i, q.c
		if colors[i] != 0 {
			if i > 0 && colors[i-1] == colors[i] {
				pairs--
			}
			if i+1 < n && colors[i+1] == colors[i] {
				pairs--
			}
		}
		colors[i] = c
		if i > 0 && colors[i-1] == c {
			pairs++
		}
		if i+1 < n && colors[i+1] == c {
			pairs++
		}
		answer = append(answer, pairs)
	}
	return answer
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func place(seed *int64, n int64) int64 {
	a := nextRandom(seed)
	b := nextRandom(seed)
	return (a*32768 + b) % n
}

func main() {
	n, q := int64(200000), int64(1000000)
	seed := int64(2672)
	queries := make([]query, 0, q)
	for k := int64(0); k < q; k++ {
		i := place(&seed, n)
		c := nextRandom(&seed)%4 + 1
		queries = append(queries, query{i, c})
	}
	check := int64(0)
	for pass := int64(0); pass < 20; pass++ {
		for r := 0; r < 1000; r++ {
			k := place(&seed, q)
			i := place(&seed, n)
			c := nextRandom(&seed)%4 + 1
			queries[k] = query{i, c}
		}
		answer := colorTheArray(n, queries)
		total := int64(0)
		for _, a := range answer {
			total += a
		}
		check = (check*1009 + total + pass) % 1000000007
		for j := int64(0); j < q; j += 1000 {
			check = (check*31 + answer[j]) % 1000000007
		}
	}
	fmt.Printf("20 passes over 1000000 queries on 200000 places: checksum %d\n", check)
}
