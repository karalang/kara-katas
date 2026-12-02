// LeetCode #2612: Minimum Reverse Operations -- in Go, benched with the
// jump pointer arm, the same algorithm as reverse.kara, and the same
// workload.
package main

import "fmt"

func find(next []int64, i int64) int64 {
	root := i
	for next[root] != root {
		root = next[root]
	}
	for next[i] != root {
		after := next[i]
		next[i] = root
		i = after
	}
	return root
}

func minReverseOperations(n, p int64, banned []int64, k int64) []int64 {
	steps := make([]int64, n)
	next := make([]int64, n+2)
	for i := range next {
		next[i] = int64(i)
	}
	for _, b := range banned {
		next[b] = b + 2
	}
	next[p] = p + 2
	for i := range steps {
		steps[i] = -1
	}
	steps[p] = 0
	queue := make([]int64, 0, n)
	queue = append(queue, p)
	for head := 0; head < len(queue); head++ {
		pos := queue[head]
		low := 2*max(pos-k+1, 0) + k - 1 - pos
		high := 2*min(pos, n-k) + k - 1 - pos
		j := find(next, low)
		for j <= high {
			steps[j] = steps[pos] + 1
			queue = append(queue, j)
			next[j] = j + 2
			j = find(next, j)
		}
	}
	return steps
}

var seed int64 = 2612

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func main() {
	const n = 100000
	isBanned := make([]bool, n)
	for i := range isBanned {
		isBanned[i] = nextRandom()%8 == 0
	}
	var check int64
	for pass := int64(0); pass < 40; pass++ {
		for r := 0; r < 10; r++ {
			i := wide() % n
			isBanned[i] = !isBanned[i]
		}
		p := wide() % n
		isBanned[p] = false
		k := wide()%n + 1
		var banned []int64
		for i := int64(0); i < n; i++ {
			if isBanned[i] {
				banned = append(banned, i)
			}
		}
		var total int64
		for _, s := range minReverseOperations(n, p, banned, k) {
			total += s + 1
		}
		check = (check*31 + total%1000000007 + pass) % 1000000007
	}
	fmt.Printf("40 passes over 100000 places: checksum %d\n", check)
}
