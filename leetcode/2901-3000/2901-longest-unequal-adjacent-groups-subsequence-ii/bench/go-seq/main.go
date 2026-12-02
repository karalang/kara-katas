// LeetCode #2901: Longest Unequal Adjacent Groups Subsequence II -- the
// bench's Go mirror (see ../chain.kara). Each chosen word is copied
// through a byte slice, as Go's strings would otherwise be shared.
package main

import "fmt"

var seed int64 = 2901

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func oneApart(a, b []byte) bool {
	if len(a) != len(b) {
		return false
	}
	diff := 0
	for k := range a {
		if a[k] != b[k] {
			diff++
		}
	}
	return diff == 1
}

func getWordsInLongestSubsequence(words []string, groups []int64) []string {
	n := len(words)
	bytes := make([][]byte, n)
	for i, w := range words {
		bytes[i] = []byte(w)
	}
	follows := func(i, j int) bool { return groups[i] != groups[j] && oneApart(bytes[i], bytes[j]) }
	longest := make([]int64, n)
	for i := range longest {
		longest[i] = 1
	}
	for i := n - 1; i >= 0; i-- {
		for j := i + 1; j < n; j++ {
			if longest[j]+1 > longest[i] && follows(i, j) {
				longest[i] = longest[j] + 1
			}
		}
	}
	at := 0
	for i := 1; i < n; i++ {
		if longest[i] > longest[at] {
			at = i
		}
	}
	chosen := []string{string([]byte(words[at]))}
	for longest[at] > 1 {
		next := at + 1
		for !(longest[next] == longest[at]-1 && follows(at, next)) {
			next++
		}
		at = next
		chosen = append(chosen, string([]byte(words[at])))
	}
	return chosen
}

func main() {
	const count, rounds, n = 10, 10, 1000
	letters := "abcd"
	type kase struct {
		words  []string
		groups []int64
	}
	cases := []kase{}
	for c := 0; c < count; c++ {
		seen := make([]bool, 3125)
		words := []string{}
		for len(words) < n {
			size := 4 + nextRandom()%2
			word := []byte{}
			code := 0
			for s := int64(0); s < size; s++ {
				k := int(nextRandom() % 4)
				word = append(word, letters[k])
				code = code*5 + k + 1
			}
			if !seen[code] {
				seen[code] = true
				words = append(words, string(word))
			}
		}
		groups := make([]int64, n)
		for i := range groups {
			groups[i] = nextRandom()%4 + 1
		}
		cases = append(cases, kase{words, groups})
	}
	var total, check int64
	for r := int64(0); r < rounds; r++ {
		for _, k := range cases {
			chosen := getWordsInLongestSubsequence(k.words, k.groups)
			total += int64(len(chosen))
			check = (check*31 + int64(len(chosen)) + r) % 1000000007
			for _, w := range chosen {
				check = (check*31 + int64(w[len(w)-1])) % 1000000007
			}
		}
	}
	fmt.Printf("%d cases of %d, %d rounds: %d words chosen, checksum %d\n", count, n, rounds, total, check)
}
