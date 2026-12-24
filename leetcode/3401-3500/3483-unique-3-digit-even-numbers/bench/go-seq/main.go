// LeetCode #3483 bench -- Go: the star arm (a
// frequency table over digit values, borrowed from
// and restored as the hundreds 1..9, tens 0..9 and
// even units digits are chosen) on 80000 random digit
// arrays of length 10 from the LCG, each digit 0..9.
// The checksum folds in each answer.
package main

import "fmt"

func totalNumbers(digits []int64) int64 {
	freq := make([]int64, 10)
	for _, d := range digits {
		freq[d]++
	}
	var ans int64
	for h := 1; h < 10; h++ {
		if freq[h] > 0 {
			freq[h]--
			for t := 0; t < 10; t++ {
				if freq[t] > 0 {
					freq[t]--
					for u := 0; u < 10; u += 2 {
						if freq[u] > 0 {
							ans++
						}
					}
					freq[t]++
				}
			}
			freq[h]++
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3483
	var check int64
	for c := 0; c < 80000; c++ {
		digits := make([]int64, 0, 10)
		for i := 0; i < 10; i++ {
			digits = append(digits, nextRandom(&seed)%10)
		}
		check = (check*131 + totalNumbers(digits)) % 1000000007
	}
	fmt.Printf("80000 random cases: checksum %d\n", check)
}
