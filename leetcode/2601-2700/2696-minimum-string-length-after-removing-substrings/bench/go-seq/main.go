// LeetCode #2696: Minimum String Length After Removing Substrings --
// benchmark. The ★ arm's stack of the letters kept. The same workload as
// lengths.kara, lengths.rs, lengths.c and lengths.py.
package main

import "fmt"

func minLength(s string) int64 {
	var stack []rune
	for _, c := range s {
		n := len(stack)
		if n > 0 && ((stack[n-1] == 'A' && c == 'B') || (stack[n-1] == 'C' && c == 'D')) {
			stack = stack[:n-1]
		} else {
			stack = append(stack, c)
		}
	}
	return int64(len(stack))
}

var seed int64 = 2696

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw() rune {
	if nextRandom()%20 < 19 {
		return []rune{'A', 'B', 'C', 'D'}[nextRandom()%4]
	}
	return 'E'
}

func main() {
	var n int64 = 1000000
	letters := make([]rune, n)
	for i := range letters {
		letters[i] = draw()
	}
	var check int64
	for pass := int64(0); pass < 50; pass++ {
		for i := 0; i < 1000; i++ {
			k := nextRandom() % n
			letters[k] = draw()
		}
		s := string(letters)
		check = (check*1009 + minLength(s) + pass) % 1000000007
	}
	fmt.Printf("50 passes over %d letters: checksum %d\n", n, check)
}
