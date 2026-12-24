// LeetCode #3522 bench -- Go: the star
// arm (direct simulation with a visited
// flag per instruction) on 50 programs of
// n = 100000 instructions each, generated
// from the LCG (seed 3522, one continuous
// stream across programs): per instruction
// one draw r, r % 10 == 0 is a "jump" of
// +1..+3 (1 + (r / 10) % 3), otherwise an
// "add" of (r % 21) - 10 -- so about 90%
// adds and the executed path runs to
// roughly 91000 of the 100000 instructions
// before leaving the array. Generation is
// inside the timed region for every
// implementation; each program's score is
// folded into the checksum.
package main

import "fmt"

func calculateScore(instructions []string,
	values []int64) int64 {
	n := int64(len(instructions))
	visited := make([]bool, len(instructions))
	var i int64 = 0
	var score int64 = 0
	for i >= 0 && i < n && !visited[i] {
		visited[i] = true
		if instructions[i] == "add" {
			score += values[i]
			i++
		} else {
			i += values[i]
		}
	}
	return score
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3522
	var check int64 = 0
	for program := 0; program < 50; program++ {
		instructions := make([]string, 0, 100000)
		values := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			r := nextRandom(&seed)
			if r%10 == 0 {
				instructions = append(
					instructions, "jump")
				values = append(values,
					1+(r/10)%3)
			} else {
				instructions = append(
					instructions, "add")
				values = append(values, r%21-10)
			}
		}
		got := calculateScore(instructions, values)
		check = (check*131 + got + 100000) % 1000000007
	}
	fmt.Printf("50 programs: checksum %d\n", check)
}
