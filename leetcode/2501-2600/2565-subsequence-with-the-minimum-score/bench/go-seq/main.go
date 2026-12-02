// LeetCode #2565 bench, Go: the ★ arm (greedy matches of t from the front
// and the back of s, then one pointer following another) over 600 pairs
// of 3000 and 2000 letters, 10 passes.
package main

import "fmt"

var seed int64 = 2565

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func word(length int) []byte {
	w := make([]byte, length)
	for i := range w {
		w[i] = "abc"[nextRandom()%3]
	}
	return w
}

func nextLetter(c byte) byte {
	switch c {
	case 'a':
		return 'b'
	case 'b':
		return 'c'
	}
	return 'a'
}

func minimumScore(s, t string) int64 {
	n, m := len(s), len(t)
	left := make([]int, m+1)
	for i := range left {
		left[i] = n + 1
	}
	left[0] = 0
	p := 0
	for k := 0; k < m; k++ {
		for p < n && s[p] != t[k] {
			p++
		}
		if p == n {
			break
		}
		p++
		left[k+1] = p
	}
	right := make([]int, m+1)
	for i := range right {
		right[i] = -1
	}
	right[m] = n
	q := n
	for k := m - 1; k >= 0; k-- {
		for q > 0 && s[q-1] != t[k] {
			q--
		}
		if q == 0 {
			break
		}
		q--
		right[k] = q
	}
	best := m
	j := 0
	for i := 0; i <= m; i++ {
		if left[i] > n {
			break
		}
		j = max(j, i)
		for right[j] < left[i] {
			j++
		}
		best = min(best, j-i)
	}
	return int64(best)
}

func main() {
	type pair struct{ s, t []byte }
	pairs := make([]pair, 600)
	for k := range pairs {
		s := word(3000)
		pairs[k] = pair{s, word(2000)}
	}
	n := int64(len(pairs))
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		for k := range pairs {
			i := nextRandom() % 3000
			pairs[k].s[i] = nextLetter(pairs[k].s[i])
			j := nextRandom() % 2000
			pairs[k].t[j] = nextLetter(pairs[k].t[j])
		}
		start := check % n
		for i := int64(0); i < n; i++ {
			pr := pairs[(start+i)%n]
			v := minimumScore(string(pr.s), string(pr.t))
			check = (check*31 + v + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 600 pairs of 3000 and 2000 letters: checksum %d\n", check)
}
