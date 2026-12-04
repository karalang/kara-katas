// LeetCode #3377 -- the bench in Go, the ★ arm: every number of n's width
// is a node, joined to the numbers one digit step away; entering a node
// costs its value, and primes are walls. The cheapest walk from n to m by
// Dijkstra over container/heap, the primes from a sieve.
package main

import (
	"container/heap"
	"fmt"
	"math"
)

type entry struct{ cost, node int64 }

type queue []entry

func (q queue) Len() int { return len(q) }
func (q queue) Less(i, j int) bool {
	return q[i].cost < q[j].cost || (q[i].cost == q[j].cost && q[i].node < q[j].node)
}
func (q queue) Swap(i, j int) { q[i], q[j] = q[j], q[i] }
func (q *queue) Push(x any)   { *q = append(*q, x.(entry)) }
func (q *queue) Pop() any {
	old := *q
	e := old[len(old)-1]
	*q = old[:len(old)-1]
	return e
}

func sieve(limit int64) []bool {
	prime := make([]bool, limit)
	for i := range prime {
		prime[i] = true
	}
	prime[0] = false
	prime[1] = false
	for p := int64(2); p*p < limit; p++ {
		if prime[p] {
			for q := p * p; q < limit; q += p {
				prime[q] = false
			}
		}
	}
	return prime
}

func minOperations(n, m int64) int64 {
	limit := int64(10)
	for limit <= n {
		limit *= 10
	}
	prime := sieve(limit)
	if prime[n] || prime[m] {
		return -1
	}
	cost := make([]int64, limit)
	for i := range cost {
		cost[i] = math.MaxInt64
	}
	cost[n] = n
	q := &queue{{n, n}}
	for q.Len() > 0 {
		e := heap.Pop(q).(entry)
		c, u := e.cost, e.node
		if u == m {
			return c
		}
		if c > cost[u] {
			continue
		}
		for place := int64(1); place < limit; place *= 10 {
			digit := u / place % 10
			for _, step := range []int64{-1, 1} {
				if (step < 0 && digit == 0) || (step > 0 && digit == 9) {
					continue
				}
				v := u + step*place
				if !prime[v] && c+v < cost[v] {
					cost[v] = c + v
					heap.Push(q, entry{c + v, v})
				}
			}
		}
	}
	return -1
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// four digits, the constraints' most: 600 rounds, the r-th walking
	// between two numbers from 1000 to 9999 drawn for it
	seed := int64(3377)
	var total, check int64
	for r := 0; r < 600; r++ {
		n := 1000 + nextRandom(&seed)%9000
		m := 1000 + nextRandom(&seed)%9000
		got := minOperations(n, m)
		total += got
		check = (check*31 + got + 1) % 1000000007
	}
	fmt.Printf("600 rounds over four digits: sum %d, checksum %d\n", total, check)
}
