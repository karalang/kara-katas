// LeetCode #3337 -- the bench in Go, the ★ arm, by matrix powers: one
// transformation is a 26 by 26 matrix whose row for a letter has a 1
// under each of the `nums` letters that come after it, round past `z`.
// Its power `t`, by squaring, has for each letter, summed along its row,
// the length one such letter grows to.
package main

import (
	"fmt"
	"strings"
)

const mod = 1000000007

func newMatrix() [][]int64 {
	m := make([][]int64, 26)
	for i := range m {
		m[i] = make([]int64, 26)
	}
	return m
}

func multiply(x, y [][]int64) [][]int64 {
	out := newMatrix()
	for i := 0; i < 26; i++ {
		for k := 0; k < 26; k++ {
			if x[i][k] != 0 {
				for j := 0; j < 26; j++ {
					out[i][j] = (out[i][j] + x[i][k]*y[k][j]) % mod
				}
			}
		}
	}
	return out
}

func lengthAfterTransformations(s string, t int64, nums []int64) int64 {
	step := newMatrix()
	for c := 0; c < 26; c++ {
		for j := int64(1); j <= nums[c]; j++ {
			step[c][(int64(c)+j)%26] = 1
		}
	}
	power := newMatrix()
	for i := 0; i < 26; i++ {
		power[i][i] = 1
	}
	left := t
	for left > 0 {
		if left%2 == 1 {
			power = multiply(power, step)
		}
		step = multiply(step, step)
		left /= 2
	}
	grown := make([]int64, 26)
	for i := 0; i < 26; i++ {
		for j := 0; j < 26; j++ {
			grown[i] = (grown[i] + power[i][j]) % mod
		}
	}
	var total int64
	for i := 0; i < len(s); i++ {
		total = (total + grown[s[i]-'a']) % mod
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func randomWord(seed *int64, n int) string {
	letters := "abcdefghijklmnopqrstuvwxyz"
	parts := []string{}
	for i := 0; i < n; i++ {
		at := nextRandom(seed) % 26
		parts = append(parts, letters[at:at+1])
	}
	return strings.Join(parts, "")
}

type tour struct {
	s    string
	t    int64
	nums []int64
}

func main() {
	// 56 words of 100000 letters, the constraints' most, each with `nums`
	// from 1 to 25 and 1 to a billion transformations, all drawn before
	// any is answered
	seed := int64(3337)
	cases := []tour{}
	for c := 0; c < 56; c++ {
		s := randomWord(&seed, 100000)
		nums := make([]int64, 26)
		for i := range nums {
			nums[i] = 1 + nextRandom(&seed)%25
		}
		hi := nextRandom(&seed)
		t := 1 + (hi*32768+nextRandom(&seed))%1000000000
		cases = append(cases, tour{s, t, nums})
	}
	var total, check int64
	for _, c := range cases {
		length := lengthAfterTransformations(c.s, c.t, c.nums)
		total += length
		check = (check*31 + length) % 1000000007
	}
	fmt.Printf("%d words of 100000 letters: sum %d, checksum %d\n", len(cases), total, check)
}
