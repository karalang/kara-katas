// LeetCode #2559 bench -- Go: the star arm (prefix
// sums of vowel-ended words, O(1) per query) on 20
// random cases from the LCG: 1..32768 words of 1..10
// letters each (every other letter drawn as a vowel)
// and as many queries as words, so building the words
// and the prefix array is the work.
package main

import "fmt"

func isVowel(c byte) bool {
	return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u'
}

func vowelStrings(words []string, queries [][2]int64) []int64 {
	prefix := []int64{0}
	for _, word := range words {
		var good int64
		if len(word) > 0 && isVowel(word[0]) && isVowel(word[len(word)-1]) {
			good = 1
		}
		prefix = append(prefix, prefix[len(prefix)-1]+good)
	}
	ans := make([]int64, 0, len(queries))
	for _, q := range queries {
		ans = append(ans, prefix[q[1]+1]-prefix[q[0]])
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func randomWord(length int64, seed *int64) string {
	vowels := "aeiou"
	letters := "abcdefghijklmnopqrstuvwxyz"
	word := make([]byte, 0, length)
	for i := int64(0); i < length; i++ {
		if nextRandom(seed)%2 == 0 {
			word = append(word, vowels[nextRandom(seed)%5])
		} else {
			word = append(word, letters[nextRandom(seed)%26])
		}
	}
	return string(word)
}

func main() {
	var seed int64 = 2559
	var check int64
	for c := 0; c < 20; c++ {
		n := 1 + nextRandom(&seed)%32768
		var words []string
		for i := int64(0); i < n; i++ {
			words = append(words, randomWord(1+nextRandom(&seed)%10, &seed))
		}
		var queries [][2]int64
		for i := int64(0); i < n; i++ {
			a := nextRandom(&seed) % n
			b := nextRandom(&seed) % n
			if a > b {
				a, b = b, a
			}
			queries = append(queries, [2]int64{a, b})
		}
		for _, v := range vowelStrings(words, queries) {
			check = (check*131 + v) % 1000000007
		}
	}
	fmt.Printf("20 random cases: checksum %d\n", check)
}
