// LeetCode #1842 bench -- Go: the star arm (next permutation of the
// first half, mirrored) on 20000 rounds of a 1000-digit palindrome
// whose half is 500 digits drawn from the LCG, the first nonzero.
package main

import "fmt"

func nextPalindrome(num []byte) []byte {
	h := len(num) / 2
	half := make([]byte, h)
	copy(half, num[:h])
	i := h - 2
	for i >= 0 && half[i] >= half[i+1] {
		i--
	}
	if i < 0 {
		return nil
	}
	j := h - 1
	for half[j] <= half[i] {
		j--
	}
	half[i], half[j] = half[j], half[i]
	for a, b := i+1, h-1; a < b; a, b = a+1, b-1 {
		half[a], half[b] = half[b], half[a]
	}
	out := make([]byte, 0, len(num))
	out = append(out, half...)
	if len(num)%2 == 1 {
		out = append(out, num[h])
	}
	for k := h - 1; k >= 0; k-- {
		out = append(out, half[k])
	}
	return out
}

func main() {
	var seed int64 = 1842
	var check int64
	for round := 0; round < 20000; round++ {
		half := make([]byte, 500)
		seed = (seed*1103515245 + 12345) % 2147483648
		half[0] = byte('1' + (seed/65536)%9)
		for k := 1; k < 500; k++ {
			seed = (seed*1103515245 + 12345) % 2147483648
			half[k] = byte('0' + (seed/65536)%10)
		}
		num := make([]byte, 1000)
		copy(num, half)
		for k := 0; k < 500; k++ {
			num[500+k] = half[499-k]
		}
		got := nextPalindrome(num)
		check = (check*131 + int64(len(got))) % 1000000007
		for _, b := range got {
			check = (check*131 + int64(b)) % 1000000007
		}
	}
	fmt.Printf("20000 rounds of 1000 digits: checksum %d\n", check)
}
