// LeetCode #3602 bench -- Go: the star
// arm (iterative div/mod with a digit
// table: square in base 16, cube in base
// 36, uppercase, concatenated) on 1000000
// random n in 1..=1000 from the LCG (seed
// 3602). Each case draws n, converts, and
// folds the answer into the checksum.
// Generation is inside the timed region.
// The checksum folds in each answer's
// length, then each character's byte
// value.
package main

import "fmt"

const table = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

func toBase(x int64, base int64) []byte {
	if x == 0 {
		return []byte{'0'}
	}
	var digits []byte
	for x > 0 {
		digits = append(digits, table[x%base])
		x /= base
	}
	out := make([]byte, 0, len(digits))
	for i := len(digits) - 1; i >= 0; i-- {
		out = append(out, digits[i])
	}
	return out
}

func concatHex36(n int64) []byte {
	if n <= 0 {
		return []byte("00")
	}
	out := toBase(n*n, 16)
	out = append(out, toBase(n*n*n, 36)...)
	return out
}

func foldCheck(check int64, got []byte) int64 {
	check = (check*131 + int64(len(got))) % 1000000007
	for _, b := range got {
		check = (check*131 + int64(b)) % 1000000007
	}
	return check
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3602
	var check int64
	for c := 0; c < 1000000; c++ {
		n := nextRandom(&seed)%1000 + 1
		check = foldCheck(check, concatHex36(n))
	}
	fmt.Printf("1000000 random cases: checksum %d\n", check)
}
