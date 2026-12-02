// LeetCode #1896: Minimum Cost to Change the Final Value of Expression -- the
// bench in Go: the same ★ algorithm and workload as min_operations_to_flip.kara.
package main

import (
	"fmt"
	"strings"
)

func combine(v1, c1 int64, op byte, v2, c2 int64) (int64, int64) {
	if op == '&' {
		if v1 == 1 && v2 == 1 {
			return 1, min(c1, c2)
		} else if v1 == 0 && v2 == 0 {
			return 0, min(c1, c2) + 1
		}
		return 0, 1
	}
	if v1 == 0 && v2 == 0 {
		return 0, min(c1, c2)
	} else if v1 == 1 && v2 == 1 {
		return 1, min(c1, c2) + 1
	}
	return 1, 1
}

func minOperationsToFlip(expression string) int64 {
	vals := []int64{-1}
	costs := []int64{0}
	ops := []byte{' '}
	for i := 0; i < len(expression); i++ {
		b := expression[i]
		var v, c int64
		switch b {
		case '(':
			vals = append(vals, -1)
			costs = append(costs, 0)
			ops = append(ops, ' ')
			continue
		case '&', '|':
			ops[len(ops)-1] = b
			continue
		case ')':
			ops = ops[:len(ops)-1]
			v, c = vals[len(vals)-1], costs[len(costs)-1]
			vals = vals[:len(vals)-1]
			costs = costs[:len(costs)-1]
		default:
			v, c = int64(b-'0'), 1
		}
		top := len(vals) - 1
		if vals[top] < 0 {
			vals[top], costs[top] = v, c
		} else {
			vals[top], costs[top] = combine(vals[top], costs[top], ops[top], v, c)
		}
	}
	return costs[0]
}

var seed int64 = 1896

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	cases := make([]string, 20)
	for c := range cases {
		var e strings.Builder
		depth := 0
		for i := 0; i < 25000; i++ {
			if nextRandom()%3 == 0 {
				e.WriteByte('(')
				depth++
			}
			if nextRandom()%2 == 0 {
				e.WriteByte('0')
			} else {
				e.WriteByte('1')
			}
			for depth > 0 && nextRandom()%3 == 0 {
				e.WriteByte(')')
				depth--
			}
			if i < 24999 {
				if nextRandom()%2 == 0 {
					e.WriteByte('&')
				} else {
					e.WriteByte('|')
				}
			}
		}
		e.WriteString(strings.Repeat(")", depth))
		cases[c] = e.String()
	}
	var check int64
	for call := int64(0); call < 1000; call++ {
		check = (check*31 + minOperationsToFlip(cases[(check*7+call)%20])) % 1000000007
	}
	fmt.Printf("1000 calls: checksum %d\n", check)
}
