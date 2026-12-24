// LeetCode #3541 bench -- Go: the star
// arm (one pass into a 26-slot count array,
// then the two class maxima) on 100000
// strings of length 100 generated in the
// loop from the LCG (seed 3541): each
// character advances seed = (seed *
// 1103515245 + 12345) % 2147483648 and
// takes the letter (seed / 65536) % 26.
// Generation is inside the timed region.
// The checksum folds in every answer as
// check = (check * 131 + got) % 1000000007.
package main

import "fmt"

func maxFreqSum(s string) int64 {
	var counts [26]int64
	for i := 0; i < len(s); i++ {
		counts[s[i]-'a']++
	}
	var vowel int64
	var consonant int64
	for i := 0; i < 26; i++ {
		if i == 0 || i == 4 || i == 8 || i == 14 || i == 20 {
			if counts[i] > vowel {
				vowel = counts[i]
			}
		} else if counts[i] > consonant {
			consonant = counts[i]
		}
	}
	return vowel + consonant
}

func main() {
	var seed int64 = 3541
	var check int64
	buf := make([]byte, 100)
	for i := 0; i < 100000; i++ {
		for j := 0; j < 100; j++ {
			seed = (seed*1103515245 + 12345) % 2147483648
			buf[j] = byte('a' + (seed/65536)%26)
		}
		check = (check*131 + maxFreqSum(string(buf))) % 1000000007
	}
	fmt.Printf("100000 strings: checksum %d\n", check)
}
