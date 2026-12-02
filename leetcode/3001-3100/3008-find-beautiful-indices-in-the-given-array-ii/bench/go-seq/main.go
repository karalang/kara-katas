// LeetCode #3008: Find Beautiful Indices in the Given Array II -- the
// bench twin of indices.kara: the places where a and b start by
// Knuth-Morris-Pratt, then one pointer into b's places walked forward
// with the a places.
package main

import "fmt"

func kmpStarts(s, p []byte) []int64 {
	m := len(p)
	fail := make([]int, m)
	q := 0
	for i := 1; i < m; i++ {
		for q > 0 && p[i] != p[q] {
			q = fail[q-1]
		}
		if p[i] == p[q] {
			q++
		}
		fail[i] = q
	}
	found := []int64{}
	q = 0
	for i := 0; i < len(s); i++ {
		for q > 0 && s[i] != p[q] {
			q = fail[q-1]
		}
		if s[i] == p[q] {
			q++
		}
		if q == m {
			found = append(found, int64(i+1-m))
			q = fail[q-1]
		}
	}
	return found
}

func beautifulIndices(s, a, b string, k int64) []int64 {
	text := []byte(s)
	atA := kmpStarts(text, []byte(a))
	atB := kmpStarts(text, []byte(b))
	answer := []int64{}
	j := 0
	for _, i := range atA {
		for j < len(atB) && atB[j] < i-k {
			j++
		}
		if j < len(atB) && atB[j] <= i+k {
			answer = append(answer, i)
		}
	}
	return answer
}

var seed int64 = 3008

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, n, rounds := 10, int64(500000), int64(12)
	type kase struct {
		s, a, b string
		k       int64
	}
	cases := make([]kase, 0, count)
	for c := 0; c < count; c++ {
		letters := 2 + nextRandom()%2
		buf := make([]byte, n)
		for i := range buf {
			buf[i] = byte('a' + nextRandom()%letters)
		}
		s := string(buf)
		la := 1 + nextRandom()%20
		at := nextRandom() % (n - la)
		a := s[at : at+la]
		lb := 1 + nextRandom()%20
		bt := nextRandom() % (n - lb)
		b := s[bt : bt+lb]
		cases = append(cases, kase{s, a, b, 1 + nextRandom()%100000})
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, cs := range cases {
			found := beautifulIndices(cs.s, cs.a, cs.b, cs.k)
			last := int64(-1)
			if len(found) > 0 {
				last = found[len(found)-1]
			}
			check = (check*31 + int64(len(found)) + last + round) % 1000000007
		}
	}
	fmt.Printf("%d strings of %d letters, %d rounds: checksum %d\n", count, n, rounds, check)
}
