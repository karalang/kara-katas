// LeetCode #1881: Maximum Value after Insertion -- the bench in Go: the same
// ★ algorithm and workload as max_value.kara.
package main

import "fmt"

var seed int64 = 1881

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func maxValue(n string, x int64) string {
	b := []byte(n)
	digit := byte('0' + x)
	negative := b[0] == '-'
	at := 0
	if negative {
		at = 1
	}
	for at < len(b) {
		if (negative && b[at] > digit) || (!negative && b[at] < digit) {
			break
		}
		at++
	}
	out := []rune(n)
	out = append(out, 0)
	copy(out[at+1:], out[at:])
	out[at] = rune(digit)
	return string(out)
}

func main() {
	numbers := make([]string, 0, 200)
	for k := 0; k < 200; k++ {
		s := make([]byte, 0, 10001)
		if nextRandom()%2 == 0 {
			s = append(s, '-')
		}
		s = append(s, byte('1'+nextRandom()%9))
		for i := 1; i < 10000; i++ {
			s = append(s, byte('0'+nextRandom()%10))
		}
		numbers = append(numbers, string(s))
	}
	var check int64
	for call := int64(0); call < 10000; call++ {
		n := numbers[(check*7+call)%200]
		out := maxValue(n, 1+check%9)
		l := int64(len(out))
		check = (check*31 + l + int64(out[check%l])) % 1000000007
	}
	fmt.Printf("10000 calls: checksum %d\n", check)
}
