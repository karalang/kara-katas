// LeetCode #2983: Palindrome Rearrangement Queries -- the bench twin of
// queries.kara: the string folded in half, prefix counts per letter, and
// each query's two pools checked against what the lone free sides ask.
package main

import "fmt"

type span struct{ lo, hi int64 }

func countIn(pre [][]int64, letter int, lo, hi int64) int64 {
	if lo > hi {
		return 0
	}
	return pre[letter][hi+1] - pre[letter][lo]
}

// the part of [lo, hi] outside [cutLo, cutHi], as up to two ranges
func outside(lo, hi, cutLo, cutHi int64) []span {
	if cutHi < lo || cutLo > hi {
		return []span{{lo, hi}}
	}
	parts := []span{}
	if lo < cutLo {
		parts = append(parts, span{lo, cutLo - 1})
	}
	if cutHi < hi {
		parts = append(parts, span{cutHi + 1, hi})
	}
	return parts
}

func canMakePalindromeQueries(s []byte, queries [][]int64) []bool {
	n := int64(len(s))
	m := n / 2
	left := make([]int, m)
	right := make([]int, m)
	for i := int64(0); i < m; i++ {
		left[i] = int(s[i] - 'a')
		right[i] = int(s[n-1-i] - 'a')
	}
	preLeft := make([][]int64, 26)
	preRight := make([][]int64, 26)
	for c := range preLeft {
		preLeft[c] = make([]int64, m+1)
		preRight[c] = make([]int64, m+1)
	}
	differ := make([]int64, m+1)
	for i := int64(0); i < m; i++ {
		for c := 0; c < 26; c++ {
			preLeft[c][i+1] = preLeft[c][i]
			preRight[c][i+1] = preRight[c][i]
		}
		preLeft[left[i]][i+1]++
		preRight[right[i]][i+1]++
		differ[i+1] = differ[i]
		if left[i] != right[i] {
			differ[i+1]++
		}
	}
	mismatched := func(lo, hi int64) int64 {
		if lo > hi {
			return 0
		}
		return differ[hi+1] - differ[lo]
	}
	answers := make([]bool, 0, len(queries))
	for _, q := range queries {
		a, bb := q[0], q[1]
		c, d := n-1-q[3], n-1-q[2]
		shared := mismatched(max(a, c), min(bb, d))
		ok := mismatched(a, bb)+mismatched(c, d)-shared == differ[m]
		onlyLeft := outside(a, bb, c, d)
		onlyRight := outside(c, d, a, bb)
		for letter := 0; letter < 26; letter++ {
			if !ok {
				break
			}
			poolLeft := countIn(preLeft, letter, a, bb)
			poolRight := countIn(preRight, letter, c, d)
			askLeft, askRight := int64(0), int64(0)
			for _, p := range onlyLeft {
				askLeft += countIn(preRight, letter, p.lo, p.hi)
			}
			for _, p := range onlyRight {
				askRight += countIn(preLeft, letter, p.lo, p.hi)
			}
			ok = askLeft <= poolLeft && askRight <= poolRight && poolLeft-askLeft == poolRight-askRight
		}
		answers = append(answers, ok)
	}
	return answers
}

var seed int64 = 2983

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func nearPalindrome(n, alphabet, flips int64) []byte {
	m := n / 2
	b := make([]byte, n)
	for i := range b {
		b[i] = 'a'
	}
	for i := int64(0); i < m; i++ {
		c := byte(97 + nextRandom()%alphabet)
		b[i] = c
		b[n-1-i] = c
	}
	for half := int64(0); half < 2; half++ {
		lo := half*m + nextRandom()%m
		hi := lo + nextRandom()%(half*m+m-lo)
		for i := hi; i > lo; i-- {
			j := lo + nextRandom()%(i-lo+1)
			b[i], b[j] = b[j], b[i]
		}
	}
	for f := int64(0); f < flips; f++ {
		at := nextRandom() % n
		b[at] = byte(97 + nextRandom()%alphabet)
	}
	return b
}

func someQueries(n, k int64) [][]int64 {
	m := n / 2
	queries := make([][]int64, 0, k)
	for t := int64(0); t < k; t++ {
		a := nextRandom() % m
		b := a + nextRandom()%(m-a)
		c := m + nextRandom()%m
		d := c + nextRandom()%(n-c)
		queries = append(queries, []int64{a, b, c, d})
	}
	return queries
}

func main() {
	count, rounds := 5, int64(2)
	type kase struct {
		s       []byte
		queries [][]int64
	}
	cases := []kase{}
	for i := 0; i < count; i++ {
		s := nearPalindrome(100000, 3, 0)
		queries := someQueries(100000, 100000)
		cases = append(cases, kase{s, queries})
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, k := range cases {
			for _, x := range canMakePalindromeQueries(k.s, k.queries) {
				v := int64(1)
				if x {
					v = 2
				}
				check = (check*31 + v + round) % 1000000007
			}
		}
	}
	fmt.Printf("%d strings of 100000 letters with 100000 queries, %d rounds: checksum %d\n", count, rounds, check)
}
