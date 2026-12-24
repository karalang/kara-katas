// LeetCode #3406 bench -- Go: the star arm (the largest
// suffix by the two-pointer scan, cut to
// limit = n - num_friends + 1 letters) on 200 random words
// from the LCG: length 45000..50000 over the full alphabet,
// num_friends = n / 2, so the cut is about half the word.
// The checksum folds in the sum of each answer's bytes.
package main

import "fmt"

func answerString(word []byte, numFriends int64) []byte {
	n := int64(len(word))
	if numFriends == 1 {
		return word
	}
	limit := n - numFriends + 1
	var i, k int64
	j := int64(1)
	for j+k < n {
		if word[i+k] == word[j+k] {
			k++
		} else if word[i+k] < word[j+k] {
			if i+k+1 > j {
				i = i + k + 1
			} else {
				i = j
			}
			j = i + 1
			k = 0
		} else {
			j = j + k + 1
			k = 0
		}
	}
	end := i + limit
	if end > n {
		end = n
	}
	return word[i:end]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3406
	var check int64
	for c := 0; c < 200; c++ {
		n := 45000 + nextRandom(&seed)%5001
		word := make([]byte, 0, n)
		for t := int64(0); t < n; t++ {
			word = append(word, byte('a'+nextRandom(&seed)%26))
		}
		var got int64
		for _, b := range answerString(word, n/2) {
			got += int64(b)
		}
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200 random cases: checksum %d\n", check)
}
