// LeetCode #2953: Count Complete Substrings -- Go mirror of
// complete.kara (★): the word cut into runs of near neighbours, then a
// window of m * k letters slid along each run for every m, with a tally
// of the letters at exactly k.
package main

import "fmt"

func abs(x int64) int64 {
	if x < 0 {
		return -x
	}
	return x
}

func countCompleteSubstrings(s []byte, k int64) int64 {
	n := int64(len(s))
	var total, start int64
	for start < n {
		end := start + 1
		for end < n && abs(int64(s[end])-int64(s[end-1])) <= 2 {
			end++
		}
		for m := int64(1); m < 27; m++ {
			size := m * k
			if size > end-start {
				break
			}
			var counts [26]int64
			var exact int64
			for p := start; p < end; p++ {
				c := s[p] - 'a'
				counts[c]++
				if counts[c] == k {
					exact++
				} else if counts[c] == k+1 {
					exact--
				}
				if p-start >= size {
					d := s[p-size] - 'a'
					if counts[d] == k {
						exact--
					} else if counts[d] == k+1 {
						exact++
					}
					counts[d]--
				}
				if p-start+1 >= size && exact == m {
					total++
				}
			}
		}
		start = end
	}
	return total
}

var seed int64 = 2953

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 400, 3
	words := make([][]byte, count)
	ks := make([]int64, count)
	for c := range words {
		words[c] = make([]byte, 10000)
		for p := range words[c] {
			words[c][p] = "abcde"[nextRandom()%5]
		}
		ks[c] = 1 + nextRandom()%4
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := range words {
			check = (check*31 + countCompleteSubstrings(words[c], ks[c]) + round) % 1000000007
		}
	}
	fmt.Printf("%d words of 10000 letters, %d rounds: checksum %d\n", count, rounds, check)
}
