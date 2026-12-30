// Bench for LeetCode #3703: the star arm on
// 2000 cases generated in the loop. The LCG
// seeded 3703 -- state = (state * 1103515245
// + 12345) % 2147483648, draw = state /
// 65536 -- continues across cases, and each
// case draws 2000 characters one at a time
// (draw % 2 == 0 gives '(', else ')', so
// runs form naturally) with k = 3 fixed;
// generation is inside the timed region for
// every implementation. The sink folds each
// answer string with fold_str: first
// fold(check, len), then fold(acc, code)
// for each character code in order, where
// fold(check, v) = (check * 131 + v) %
// 1000000007, and prints "2000 cases:
// checksum N".
//


package main

import "fmt"

type run struct {
	c byte
	n int64
}

func removeSubstring(s []byte, k int64) []byte {
	if k <= 0 {
		out := make([]byte, len(s))
		copy(out, s)
		return out
	}
	var stack []run
	i := 0
	for i < len(s) {
		c := s[i]
		var count int64 = 1
		i++
		for i < len(s) && s[i] == c {
			count++
			i++
		}
		if len(stack) > 0 &&
				stack[len(stack)-1].c == c {
			stack[len(stack)-1].n += count
		} else {
			stack = append(stack, run{c, count})
		}
		reducing := true
		for reducing {
			reducing = false
			if len(stack) >= 2 {
				top := len(stack) - 1
				if stack[top].c ==
						stack[top-1].c {
					stack[top-1].n +=
						stack[top].n
					stack = stack[:top]
					reducing = true
				} else if stack[top-1].c == '(' &&
						stack[top].c == ')' &&
						stack[top-1].n >= k &&
						stack[top].n >= k {
					stack[top-1].n -= k
					stack[top].n -= k
					if stack[top-1].n == 0 {
						stack = append(
							stack[:top-1],
							stack[top:]...)
					}
					if len(stack) > 0 &&
							stack[len(stack)-1].n == 0 {
						stack = stack[:len(stack)-1]
					}
					reducing = true
				}
			}
		}
	}
	var out []byte
	for _, r := range stack {
		for t := int64(0); t < r.n; t++ {
			out = append(out, r.c)
		}
	}
	return out
}

func fold(check, val int64) int64 {
	return (check*131 + val) % 1000000007
}

func foldStr(check int64, s []byte) int64 {
	acc := fold(check, int64(len(s)))
	for _, c := range s {
		acc = fold(acc, int64(c))
	}
	return acc
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3703)
	var check int64
	for c := 0; c < 2000; c++ {
		s := make([]byte, 0, 2000)
		for t := 0; t < 2000; t++ {
			if nextRandom(&state)%2 == 0 {
				s = append(s, '(')
			} else {
				s = append(s, ')')
			}
		}
		check = foldStr(check,
			removeSubstring(s, 3))
	}
	fmt.Printf("2000 cases: checksum %d\n", check)
}
