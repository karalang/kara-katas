// LeetCode #3006: Find Beautiful Indices in the Given Array I -- the bench
// twin of beautiful.kara: every place where a starts and where b starts,
// found by comparing the slice there, then one pointer into b's places
// walked forward with the a places.
package main

import "fmt"

func starts(s, p string) []int64 {
	found := []int64{}
	if len(p) > len(s) {
		return found
	}
	for i := 0; i < len(s)-len(p)+1; i++ {
		if s[i:i+len(p)] == p {
			found = append(found, int64(i))
		}
	}
	return found
}

func beautifulIndices(s, a, b string, k int64) []int64 {
	atA := starts(s, a)
	atB := starts(s, b)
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

var seed int64 = 3006

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, n, rounds := 20, int64(100000), int64(50)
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
		la := 1 + nextRandom()%10
		at := nextRandom() % (n - la)
		a := s[at : at+la]
		lb := 1 + nextRandom()%10
		bt := nextRandom() % (n - lb)
		b := s[bt : bt+lb]
		cases = append(cases, kase{s, a, b, 1 + nextRandom()%1000})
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
