// LeetCode #3517 bench -- Go: the star
// arm (counting sort over the 26 letters:
// half of each count in 'a'..'z' order,
// then the odd-count letter, then the half
// reversed) on 20 random palindromes of
// length 100000 (the constraint maximum)
// from the LCG (seed 3517): a left half of
// 50000 letters in a..z, mirrored. Each
// case counts 100000 letters, builds the
// 100000-letter answer and folds it into
// the checksum. Generation is inside the
// timed region. The checksum folds in each
// answer's length, then each letter as
// letter - 'a' + 1.
package main

import "fmt"

func smallestPalindrome(s []byte) []byte {
	var counts [26]int64
	for _, b := range s {
		counts[b-'a']++
	}
	var half []byte
	var middle []byte
	for c := 0; c < 26; c++ {
		for i := int64(0); i < counts[c]/2; i++ {
			half = append(half, byte('a'+c))
		}
		if counts[c]%2 == 1 {
			middle = []byte{byte('a' + c)}
		}
	}
	out := append([]byte{}, half...)
	out = append(out, middle...)
	for i := len(half) - 1; i >= 0; i-- {
		out = append(out, half[i])
	}
	return out
}

func foldCheck(check int64, got []byte) int64 {
	check = (check*131 + int64(len(got))) % 1000000007
	for _, b := range got {
		check = (check*131 + int64(b-'a'+1)) % 1000000007
	}
	return check
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3517
	var check int64
	for c := 0; c < 20; c++ {
		left := make([]byte, 0, 50000)
		for i := 0; i < 50000; i++ {
			left = append(left, byte('a'+nextRandom(&seed)%26))
		}
		s := append([]byte{}, left...)
		for i := len(left) - 1; i >= 0; i-- {
			s = append(s, left[i])
		}
		check = foldCheck(check, smallestPalindrome(s))
	}
	fmt.Printf("20 random cases: checksum %d\n", check)
}
